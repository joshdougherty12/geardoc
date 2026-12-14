// Walkthroughs: a job's steps for taking the part off, and the same steps
// reversed for putting it back. `after` steps pull in another job's removal
// steps; reassembly reverses the whole list, so that job's parts go back on last.

import type { FastenerGroup, Job, JobStep } from '../spec/types.ts';
import { isModelled, nodeIds, resolve, type SpecIndex } from './model.ts';
import { isAbsent, isGone, isOn, type World } from './shop.ts';

export type Direction = 'off' | 'on';

export interface GuideStep {
  /** Stable within a job and direction; used to tick steps off. */
  key: string;
  action: 'remove' | 'install' | 'note' | 'show';
  /** Part and fastener group ids, in the order they come off (or go on). */
  ids: string[];
  /** The step in a few words: "Remove air cleaner". */
  text: string;
  /** Reassembly: an order or a setting that matters. */
  note?: string;
}

/** A job's steps with its `after` jobs written out. A job or a step met twice is done once, the first time. */
function flatten(index: SpecIndex, job: Job, jobs = new Set<string>(), steps = new Set<string>()): JobStep[] {
  if (jobs.has(job.id)) return [];
  jobs.add(job.id);
  return job.steps.flatMap((step): JobStep[] => {
    if (step.action === 'after') {
      const before = index.jobs.get(step.ids[0] ?? '');
      return before ? flatten(index, before, jobs, steps) : [];
    }
    const same = `${step.action} ${step.ids.join(' ')} ${step.ids.length ? '' : step.text}`;
    if (steps.has(same)) return [];
    steps.add(same);
    return [step];
  });
}

export function guideSteps(index: SpecIndex, job: Job, direction: Direction, absent?: ReadonlySet<string>): GuideStep[] {
  // A step keeps only what this vehicle has; one with nothing left is dropped.
  const flat = flatten(index, job)
    .map((step) => ({ ...step, ids: step.ids.filter((id) => !isAbsent(index, { absent }, id)), bare: step.ids.length === 0 }))
    .filter((step) => step.bare || step.ids.length > 0);
  const steps: Omit<GuideStep, 'key'>[] = [];
  if (direction === 'off') {
    for (const { action, ids, text } of flat) {
      if (action === 'note' && text === '-') continue;
      steps.push({ action: action as GuideStep['action'], ids, text: action === 'remove' ? `Remove ${text}` : text });
    }
  } else {
    for (const step of flat.reverse()) {
      if (step.action === 'note' && step.install) steps.push({ action: 'note', ids: [], text: step.install });
      if (step.action !== 'remove') continue;
      steps.push({
        action: 'install',
        ids: [...step.ids].reverse(),
        text: `Install ${step.text}`,
        ...(step.install ? { note: step.install } : {}),
      });
    }
  }
  return steps.map((step, i) => ({ ...step, key: `${direction}:${i}` }));
}

/** True for a job that takes something off, false for a tour. */
export function isReversible(job: Job): boolean {
  return job.steps.some((step) => step.action !== 'show');
}

/**
 * A step is done when everything it names is off (or back on). Notes, tours and
 * fasteners the model does not draw are ticked off by hand: `acked` holds their keys.
 */
export function stepDone(index: SpecIndex, world: World, step: GuideStep, acked: ReadonlySet<string>): boolean {
  if (step.action === 'note' || step.action === 'show') return acked.has(step.key);
  const test = step.action === 'remove' ? (id: string) => isGone(index, world, id) : (id: string) => isOn(index, world, id);
  const modelled = step.ids.filter((id) => isModelled(index, id));
  return modelled.every(test) && (modelled.length > 0 || acked.has(step.key));
}

/** Ids the step names that the model does not draw (fastener groups with no verified count). */
export function unmodelled(index: SpecIndex, step: GuideStep): string[] {
  return step.ids.filter((id) => !isModelled(index, id));
}

/** The nodes a step still has to act on: still installed for removal, still off for reassembly. */
export function stepTargets(index: SpecIndex, world: World, step: GuideStep): string[] {
  if (step.action === 'note') return [];
  const nodes = step.ids.flatMap((id) => nodeIds(index, id));
  if (step.action === 'show') return nodes;
  if (step.action === 'remove') return nodes.filter((id) => !isGone(index, world, id));
  return nodes.filter((id) => world.removed.has(id));
}

/** The first step from `start` on that is not yet done; the number of steps when all are. */
export function firstOpen(index: SpecIndex, world: World, steps: GuideStep[], acked: ReadonlySet<string>, start = 0): number {
  const open = steps.findIndex((step, i) => i >= start && !stepDone(index, world, step, acked));
  return open === -1 ? steps.length : open;
}

export interface TorqueLine {
  label: string;
  torque: string;
  /** No published figure: the standard one for the bolt's size applies. */
  standard: boolean;
}

/** A fastener's name without its small print: "Damper bolt and washer" is the damper bolt. */
/** A label in the middle of a sentence: its first letter small, unless it opens with initials (TFI, PCV). */
export const inText = (label: string): string => label.replace(/^[A-Z](?![A-Z0-9])/, (first) => first.toLowerCase());

export function shortLabel(label: string): string {
  return label
    .replace(/\s*\([^)]*\)/g, '')
    .replace(/,? (and|with) (lock ?)?(washers?|lockwashers?|lock washers?|grommets|shims)\b/g, '')
    .replace(/^(.*?), (into clip nuts.*|along the top.*|from inside.*|manual transmission|on studs)$/, '$1')
    .trim();
}

/** A spec row's torque cell in as few words as it can be said in. */
export function shortTorque(torque: string): string {
  const disputed = torque.match(/^Disputed, (?:both|all) in (\S+): (.*)$/);
  if (disputed) return `${disputed[2]?.replace(/\s*\([^)]*\)/g, '')} ${disputed[1]} (manuals differ)`;
  const byThread = torque.match(/^By thread, both in (\S+): (.*)$/);
  if (byThread) return `${byThread[2]} ${byThread[1]}`;
  return torque.replace(/ (?:ft|in)-lb(?=, then \d)/g, '');
}

/** The torque of everything a reassembly step tightens, one line per figure. */
export function torqueLines(index: SpecIndex, step: GuideStep): TorqueLine[] {
  if (step.action !== 'install') return [];
  const out: TorqueLine[] = [];
  const seen = new Set<string>();
  for (const id of step.ids) {
    const ref = resolve(index, id);
    const group = ref?.kind === 'group' ? ref.group : undefined;
    const thread = group ? undefined : index.threaded.get(id);
    const row = group ?? thread;
    if (!row || /^no /i.test(row.torque)) continue;
    const name = group ? group.label : (index.parts.get(id)?.label ?? id);
    // "No. 3 rod nuts", "Rocker arm 7 bolt", "Left spindle nuts": one line stands for all of them.
    const label = shortLabel(name)
      .replace(/^(No\. \d+|Left|Right) /, '')
      .replace(/ \d+\b(?=.*\b(bolt|nut|screw)s?)/, '')
      .replace(/^./, (first) => first.toUpperCase());
    const line = { label, torque: row.torqueStandard ? '' : shortTorque(row.torque), standard: row.torqueStandard };
    const key = `${line.label} ${line.torque}`;
    if (seen.has(key)) continue;
    seen.add(key);
    out.push(line);
  }
  return out;
}

/** The group in the step that has a tightening (or loosening) order, if any. */
export function orderedGroup(index: SpecIndex, step: GuideStep): FastenerGroup | undefined {
  for (const id of step.ids) {
    const ref = resolve(index, id);
    if (ref?.kind === 'group' && ref.group.order === 'sequence' && (ref.group.qty ?? 0) > 1) return ref.group;
  }
  return undefined;
}
