// What to have on the bench before starting: tools worked out from the fasteners a job
// turns, fluids and sealants from the reference, gaskets and parts from what comes off.

import type { FastenerGroup, Job, SupplyKind, VehicleSpec } from '../spec/types.ts';
import { ancestors, partOf, resolve, type SpecIndex } from './model.ts';
import { guideSteps, shortTorque } from './walkthrough.ts';

export interface PrepItem {
  text: string;
  /** Titles of the jobs that need it, when there is more than one job. */
  jobs: string[];
  /** An optional line: needed only if the old part fails inspection. */
  optional?: boolean;
}

export interface PrepSection {
  kind: SupplyKind;
  title: string;
  items: PrepItem[];
}

/** Wrench across a hex head, for the thread: the standard sizes (heads, then nuts where they differ). */
const HEX: Record<string, string> = {
  '1/4': '7/16 in',
  '5/16': '1/2 in',
  '3/8': '9/16 in',
  '7/16': '5/8 in (nuts 11/16 in)',
  '1/2': '3/4 in',
  '9/16': '13/16 in (nuts 7/8 in)',
  '5/8': '15/16 in',
  '3/4': '1-1/8 in',
  M6: '10 mm',
  M8: '13 mm',
  M10: '15 mm',
  M12: '18 mm',
  M14: '21 mm',
};

/** The tool for a fastener, by the size the reference prints; undefined when it prints none. */
export function toolFor(group: Pick<FastenerGroup, 'size' | 'label'>): string | undefined {
  const { size } = group;
  const torx = size.match(/\bT(\d\d)\b/);
  if (torx) return `Torx T${torx[1]}`;
  if (/cross recess|phillips/i.test(size)) return 'Phillips screwdriver';
  if (/tube nut/i.test(size) || /\btube nuts?\b/i.test(group.label)) return 'Flare-nut wrenches';
  if (/hose clamp|worm-drive/i.test(size) || /\bclamps?\b/i.test(group.label)) return 'Screwdriver for hose clamps';
  if (/four-slot spanner/i.test(size)) return 'Four-slot spanner socket';
  if (/driven pin/i.test(size)) return 'Pin punch and hammer';
  if (/socket head/i.test(size)) return 'Hex keys';
  if (/^(no\. )?\d+-\d+\b/i.test(size)) return /^(no\. )?(3|8|10|12)-/i.test(size) ? 'Screwdrivers' : undefined;
  const printed = size.match(/(\d+(?:-\d+)?\/\d+) in hex\b/);
  if (printed) return `Socket ${printed[1]} in`;
  const thread = size.match(/^(?:Ten bolts )?(\d+\/\d+|M\d+)(?=[-\s×])/);
  const hex = thread && HEX[thread[1] ?? ''];
  return hex ? `Socket ${hex}` : undefined;
}

/** The largest figure in a torque, and whether it is in inch-pounds. */
function torqueTop(torque: string): { unit: 'ft-lb' | 'in-lb'; top: number } | undefined {
  const unit = torque.match(/(ft|in)-lb/)?.[0] as 'ft-lb' | 'in-lb' | undefined;
  if (!unit) return undefined;
  const figures = [...torque.replace(/\([^)]*\)/g, '').matchAll(/\d+(?:\.\d+)?/g)].map((each) => Number(each[0]));
  return figures.length > 0 ? { unit, top: Math.max(...figures) } : undefined;
}

const GASKET = /\b(gaskets?|o-rings?|seals?|cotter)\b/i;

export function prepList(index: SpecIndex, spec: Pick<VehicleSpec, 'supplies'>, jobs: readonly Job[], absent?: ReadonlySet<string>): PrepSection[] {
  const lists: Record<SupplyKind, Map<string, PrepItem>> = { tool: new Map(), fluid: new Map(), sealant: new Map(), part: new Map() };
  const add = (kind: SupplyKind, text: string, job: Job, optional = false) => {
    const held = lists[kind].get(text);
    if (!held) lists[kind].set(text, { text, jobs: [job.title], ...(optional ? { optional } : {}) });
    else if (!held.jobs.includes(job.title)) held.jobs.push(job.title);
  };
  const wrench = { 'ft-lb': 0, 'in-lb': 0 };
  const wrenchJobs: Record<'ft-lb' | 'in-lb', Set<Job>> = { 'ft-lb': new Set(), 'in-lb': new Set() };

  for (const job of jobs) {
    const steps = guideSteps(index, job, 'off', absent).filter((step) => step.action === 'remove');
    const ids = new Set(steps.flatMap((step) => step.ids));
    for (const id of ids) {
      const ref = resolve(index, id);
      const row = ref?.kind === 'group' ? ref.group : index.threaded.get(id);
      if (!row) continue;
      const tool = toolFor({ size: row.size, label: ref?.kind === 'group' ? ref.group.label : (index.parts.get(id)?.label ?? '') });
      if (tool) add('tool', tool, job);
      const top = row.torqueStandard ? undefined : torqueTop(shortTorque(row.torque));
      if (top) {
        wrench[top.unit] = Math.max(wrench[top.unit], top.top);
        wrenchJobs[top.unit].add(job);
      }
    }
    // Gaskets and seals the job takes off, with or as part of something else.
    for (const part of index.parts.values()) {
      if (!GASKET.test(part.label)) continue;
      if (ids.has(part.id) || ancestors(index, part.id).some((up) => ids.has(up))) add('part', part.label, job);
    }
    // What the job is for: the last part it takes off, if that gets replaced.
    for (const id of steps.at(-1)?.ids ?? []) {
      const part = index.parts.get(id);
      if (part && !GASKET.test(part.label) && part.children.length === 0) add('part', `${part.label}, if replacing`, job, true);
    }
    for (const supply of spec.supplies) {
      const wanted = supply.when.some((id) => {
        if (ids.has(id)) return true;
        const ref = resolve(index, id);
        // A part that comes off inside a whole assembly does not need its own supplies.
        return ref?.kind === 'group' && ids.has(partOf(ref)) && ids.has(ref.group.id);
      });
      if (wanted) add(supply.kind, supply.item, job);
    }
  }
  for (const unit of ['ft-lb', 'in-lb'] as const) {
    if (wrench[unit] === 0) continue;
    lists.tool.set(unit, { text: `Torque wrench, ${unit}, to ${wrench[unit]}`, jobs: [...wrenchJobs[unit]].map((job) => job.title) });
  }
  const many = jobs.length > 1;
  const section = (kind: SupplyKind, title: string): PrepSection => ({
    kind,
    title,
    items: [...lists[kind].values()]
      .map((item) => ({ ...item, jobs: many ? item.jobs : [] }))
      .sort((a, b) => Number(!!a.optional) - Number(!!b.optional) || a.text.localeCompare(b.text, 'en', { numeric: true })),
  });
  return [section('tool', 'Tools'), section('fluid', 'Fluids'), section('sealant', 'Sealants and grease'), section('part', 'Gaskets and parts')].filter(
    (each) => each.items.length > 0,
  );
}

export function prepMarkdown(title: string, sections: readonly PrepSection[]): string {
  return [
    `# ${title}`,
    ...sections.flatMap((section) => ['', `## ${section.title}`, ...section.items.map((item) => `- [ ] ${item.text}${item.jobs.length ? ` (${item.jobs.join('; ')})` : ''}`)]),
    '',
  ].join('\n');
}

const cell = (text: string) => (/[",\n]/.test(text) ? `"${text.replace(/"/g, '""')}"` : text);

export function prepCsv(sections: readonly PrepSection[]): string {
  return ['Type,Item,Job', ...sections.flatMap((section) => section.items.map((item) => [section.title, item.text, item.jobs.join('; ')].map(cell).join(',')))].join('\r\n') + '\r\n';
}
