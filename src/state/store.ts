import { create } from 'zustand';
import { jobById, specIndex, vehicle } from '../spec';
import type { FastenerGroup } from '../spec/types';
import { type Circuit, circuitOfWire, circuitsOf } from '../sim/circuits';
import { isAssembly, label, looseningOrder, memberId, nodeIds, resolve, tighteningOrder } from '../sim/model';
import { applyInstall, applyRemove, installReasons, isGone, isOn, type Reason, removalReasons, type World } from '../sim/shop';
import { useGarage } from './garage';
import { type Direction, firstOpen, guideSteps, type GuideStep, inText, isReversible, shortLabel } from '../sim/walkthrough';

export type RuleMode = 'shop' | 'freeform' | 'exam';
/** What the side panel shows. */
export type Panel = 'jobs' | 'trace' | 'diagnose' | 'garage';
export type Workspace = { kind: 'truck' } | { kind: 'bench'; root: string };
/** What a tap on a part does in Freeform. */
export type Tool = 'inspect' | 'remove';

export interface Run {
  jobId: string;
  direction: Direction;
  /** Equal to the number of steps once the job is done. */
  step: number;
  /** Steps ticked off by hand: notes, tours and fasteners the model does not draw. */
  acked: ReadonlySet<string>;
}

export interface Notice {
  text: string;
  tone: 'info' | 'blocked';
  serial: number;
}

interface SimState {
  workspace: Workspace;
  ruleMode: RuleMode;
  tool: Tool;
  xray: boolean;
  /** 0 to 1: how far the exploded assembly is spread. */
  explode: number;
  explodeRoot: string | null;
  panel: Panel;
  /** The circuit tracer is on: everything but the chosen circuits is ghosted. */
  wiring: boolean;
  circuits: ReadonlySet<Circuit>;
  /** Node ids that are off: parts, instances of counted parts, single fasteners. */
  removed: ReadonlySet<string>;
  carriedBy: ReadonlyMap<string, string>;
  selectedId: string | null;
  run: Run | null;
  notice: Notice | null;
  /** Bumped to ask the camera to frame these node ids; an empty list frames the whole view. */
  /** What to frame: some nodes, everything (none named), or everything from the opening angle (null). */
  focus: { ids: string[] | null; serial: number } | null;

  setWorkspace: (workspace: Workspace) => void;
  setRuleMode: (mode: RuleMode) => void;
  setTool: (tool: Tool) => void;
  setXray: (on: boolean) => void;
  setExplode: (amount: number, root?: string | null) => void;
  setPanel: (panel: Panel) => void;
  setWiring: (on: boolean) => void;
  trace: (circuits: Iterable<Circuit>) => void;
  select: (id: string | null) => void;
  focusOn: (ids: string[] | null) => void;
  /** A tap in the 3D view on a node, or on nothing. */
  pick: (id: string | null) => void;
  /** Takes ids off in order under the current rules; stops at the first refusal and says why. In a job, what a part carries comes off with it even in Freeform. */
  tryRemove: (ids: string[], inJob?: boolean) => boolean;
  tryInstall: (ids: string[]) => boolean;
  restoreAll: () => void;
  startJob: (jobId: string, direction?: Direction) => void;
  setDirection: (direction: Direction) => void;
  gotoStep: (step: number) => void;
  /** Does the step in hand (takes its parts off, or puts them back) and moves on to the next one. */
  nextStep: () => void;
  endJob: () => void;
  notify: (text: string, tone?: Notice['tone']) => void;
}

let serial = 0;
const nextSerial = () => ++serial;

export function worldOf(state: Pick<SimState, 'removed' | 'workspace'>): World {
  return {
    removed: state.removed,
    bench: state.workspace.kind === 'bench' ? state.workspace.root : null,
    absent: useGarage.getState().absent,
  };
}

/** A node id and every node above it, nearest first (`eng.head.casting.bolt.01`, `eng.head.casting.bolt`, `eng.head.casting`, ...). */
function upFrom(id: string): string[] {
  const out: string[] = [];
  const parts = id.split('.');
  for (let n = parts.length; n > 0; n -= 1) {
    const each = parts.slice(0, n).join('.');
    if (resolve(specIndex, each)) out.push(each);
  }
  return out;
}

export function runSteps(run: Run | null): GuideStep[] {
  const job = jobById(run?.jobId);
  return job && run ? guideSteps(specIndex, job, run.direction, useGarage.getState().absent) : [];
}

/** Where a fastener comes in its group's loosening or tightening order, from 1: the number shown on it in the 3D view. */
export function orderNumber(group: FastenerGroup, seq: number, tighten: boolean): number {
  return (tighten ? tighteningOrder(specIndex, group) : looseningOrder(specIndex, group)).indexOf(seq) + 1;
}

/** One sentence for a reason, as the notice and the panel show it. */
export function reasonText(id: string, reason: Reason): string {
  const name = shortLabel(label(specIndex, id));
  switch (reason.kind) {
    case 'fasteners':
      return `${name} is still held by ${reason.ids.length} of its ${inText(shortLabel(reason.group.label))}.`;
    case 'first':
      return `${shortLabel(label(specIndex, reason.id))} has to come off first.`;
    case 'sequence':
      return `${reason.tighten ? 'Tighten' : 'Loosen'} in order: number ${orderNumber(reason.group, reason.seq, reason.tighten)} is next.`;
    case 'assembly':
      return `${name} has no procedure for coming off in one piece: take it apart, or use Freeform.`;
    case 'back-first':
      return `${shortLabel(label(specIndex, reason.id))} goes back on first.`;
    case 'carried':
      return `${name} goes back on with ${inText(shortLabel(label(specIndex, reason.id)))}.`;
    case 'parent-off':
      return `${shortLabel(label(specIndex, reason.id))} is off: it goes back on first.`;
  }
}

function blockedNotice(id: string, reasons: Reason[]): Notice {
  const [first] = reasons;
  const more = reasons.length > 1 ? ` ${reasons.length - 1} more listed in the panel.` : '';
  return { text: `Blocked: ${first ? reasonText(id, first) : ''}${more}`, tone: 'blocked', serial: nextSerial() };
}

/** A group one fastener at a time in loosening (or tightening) order; anything else as itself. */
function oneByOne(id: string, tighten: boolean): string[] {
  const ref = resolve(specIndex, id);
  if (ref?.kind !== 'group') return [id];
  const order = tighten ? tighteningOrder(specIndex, ref.group) : looseningOrder(specIndex, ref.group);
  return order.map((seq) => memberId(ref.group.id, seq));
}

function describe(ids: string[]): string {
  const names = [...new Set(ids.map((id) => {
    const ref = resolve(specIndex, id);
    return ref?.kind === 'member' ? ref.group.label : label(specIndex, id);
  }))];
  return names.length > 3 ? `${names.slice(0, 2).join(', ')} and ${names.length - 2} more` : names.join(', ');
}

function freshRun(jobId: string, direction: Direction, removed: ReadonlySet<string>, workspace: Workspace, acked = new Set<string>()): Run | null {
  const job = jobById(jobId);
  if (!job) return null;
  const list = guideSteps(specIndex, job, direction, useGarage.getState().absent);
  // A tour (look-only job) has no reassembly: keep it as it is.
  if (list.length === 0) return direction === 'on' ? freshRun(jobId, 'off', removed, workspace, acked) : null;
  return { jobId, direction, acked, step: firstOpen(specIndex, worldOf({ removed, workspace }), list, acked) };
}

export const useSim = create<SimState>((set, get) => ({
  workspace: { kind: 'truck' },
  ruleMode: 'shop',
  tool: 'remove',
  xray: false,
  explode: 0,
  explodeRoot: null,
  panel: 'jobs',
  wiring: false,
  circuits: new Set<Circuit>(vehicle.circuits.slice(0, 1).map((circuit) => circuit.id)),
  removed: new Set<string>(),
  carriedBy: new Map<string, string>(),
  selectedId: null,
  run: null,
  notice: null,
  focus: null,

  setWorkspace: (workspace) => {
    const { run } = get();
    const job = jobById(run?.jobId);
    // A job belongs to its place: leaving it for another ends the walkthrough.
    const keep = job && (job.bench ? workspace.kind === 'bench' && workspace.root === job.bench : workspace.kind === 'truck');
    set({ workspace, selectedId: null, explodeRoot: null, explode: 0, run: keep ? run : null, focus: null });
  },
  setRuleMode: (ruleMode) =>
    set({
      ruleMode,
      notice: {
        text: {
          shop: 'Shop Manual rules: parts come off in the order the procedures give.',
          freeform: 'Freeform: tap any part to take it off. Set taps to Inspect to look without removing.',
          exam: 'Shop Exam: pick a job and do it from memory.',
        }[ruleMode],
        tone: 'info',
        serial: nextSerial(),
      },
    }),
  setTool: (tool) => set({ tool }),
  setXray: (xray) => set({ xray }),
  setExplode: (explode, root) => set((state) => ({ explode, explodeRoot: root === undefined ? state.explodeRoot : root })),
  setPanel: (panel) => set({ panel, wiring: panel === 'trace', selectedId: null }),
  setWiring: (wiring) => set({ wiring }),
  trace: (circuits) => set({ circuits: new Set(circuits), wiring: true }),
  select: (selectedId) => set({ selectedId }),
  focusOn: (ids) => set({ focus: { ids, serial: nextSerial() } }),

  pick: (id) => {
    const state = get();
    if (!id) {
      set({ selectedId: null });
      return;
    }
    // The tap lands on the deepest drawn piece; what it means may be a node above it.
    const chain = upFrom(id);
    // Reassembly: a ghosted part goes back on when tapped (any piece of it).
    const ghost = chain.find((each) => state.removed.has(each));
    if (ghost) {
      set({ selectedId: ghost });
      state.tryInstall([ghost]);
      return;
    }
    // Tracing: a tap on anything electrical (or on a vacuum line) isolates its circuit.
    const job = jobById(state.run?.jobId);
    if (state.wiring && (!job || !isReversible(job))) {
      const of = circuitsOf(vehicle.circuits, specIndex, id);
      set({ selectedId: id, ...(of[0] && !of.some((each) => state.circuits.has(each)) ? { circuits: new Set([of[0]]) } : {}) });
      return;
    }
    const step = state.run && state.ruleMode !== 'exam' ? runSteps(state.run)[state.run.step] : undefined;
    const targets = step?.action === 'remove' ? new Set(step.ids.flatMap((each) => nodeIds(specIndex, each))) : new Set<string>();
    const target = chain.find((each) => targets.has(each));
    const chosen = target ?? id;
    set({ selectedId: chosen });
    const freeRemove = state.ruleMode === 'freeform' && state.tool === 'remove';
    // A tap on a bolt takes it out and shows its size and torque; parts are inspected first.
    if (resolve(specIndex, chosen)?.kind === 'member' || target || freeRemove) state.tryRemove([chosen]);
  },

  tryRemove: (ids, inJob = false) => {
    const state = get();
    const bench = state.workspace.kind === 'bench' ? state.workspace.root : null;
    let { removed, carriedBy } = state;
    const done: string[] = [];
    const finish = (extra: Partial<SimState>) =>
      set({
        removed,
        carriedBy,
        ...(done.length > 0 ? { notice: { text: `Removed: ${describe(done)}.`, tone: 'info', serial: nextSerial() } } : {}),
        ...extra,
      });
    for (const id of ids) {
      for (const each of oneByOne(id, false)) {
        const world = { removed, bench, absent: useGarage.getState().absent };
        if (isGone(specIndex, world, each)) continue;
        if (each === bench) {
          finish({ notice: { text: `That is the part on the workbench. Go back to the ${vehicle.noun} to take it out.`, tone: 'info', serial: nextSerial() } });
          return false;
        }
        if (state.ruleMode !== 'freeform') {
          const reasons = removalReasons(specIndex, world, each);
          if (reasons.length > 0) {
            finish({ notice: blockedNotice(each, reasons), selectedId: nodeIds(specIndex, each)[0] ?? each });
            return false;
          }
        }
        ({ removed, carriedBy } = applyRemove(specIndex, world, carriedBy, each, inJob || state.ruleMode !== 'freeform'));
        done.push(each);
      }
    }
    finish({});
    return true;
  },

  tryInstall: (ids) => {
    const state = get();
    const bench = state.workspace.kind === 'bench' ? state.workspace.root : null;
    let { removed, carriedBy } = state;
    const done: string[] = [];
    const finish = (extra: Partial<SimState>) =>
      set({
        removed,
        carriedBy,
        ...(done.length > 0 ? { notice: { text: `Installed: ${describe(done)}.`, tone: 'info', serial: nextSerial() } } : {}),
        ...extra,
      });
    for (const id of ids) {
      for (const each of oneByOne(id, true)) {
        const world = { removed, bench, absent: useGarage.getState().absent };
        if (isOn(specIndex, world, each)) continue;
        if (state.ruleMode !== 'freeform') {
          const reasons = installReasons(specIndex, world, carriedBy, each);
          if (reasons.length > 0) {
            finish({ notice: blockedNotice(each, reasons) });
            return false;
          }
        }
        ({ removed, carriedBy } = applyInstall(specIndex, world, carriedBy, each));
        done.push(each);
      }
    }
    finish({});
    return true;
  },

  restoreAll: () =>
    set((state) => ({
      removed: new Set<string>(),
      carriedBy: new Map<string, string>(),
      run: state.run ? freshRun(state.run.jobId, state.run.direction, new Set(), state.workspace) : null,
      notice: { text: 'Everything is back on.', tone: 'info', serial: nextSerial() },
    })),

  startJob: (jobId, direction = 'off') => {
    const job = jobById(jobId);
    if (!job) return;
    const state = get();
    const workspace: Workspace = job.bench ? { kind: 'bench', root: job.bench } : { kind: 'truck' };
    const moved = JSON.stringify(workspace) !== JSON.stringify(state.workspace);
    const tour = !isReversible(job);
    const circuits = new Set(
      job.steps.flatMap((step) => step.ids.map((id) => specIndex.parts.get(id)?.wire).map((wire) => wire && circuitOfWire(vehicle.circuits, wire))),
    );
    set({
      workspace,
      run: freshRun(jobId, direction, state.removed, workspace),
      selectedId: null,
      ...(moved ? { explodeRoot: null, explode: 0 } : {}),
      wiring: tour,
      ...(tour ? { circuits: new Set([...circuits].filter((each) => !!each) as Circuit[]) } : {}),
      notice: null,
    });
  },
  setDirection: (direction) => {
    const { run, removed, workspace } = get();
    if (!run) return;
    const fresh = freshRun(run.jobId, direction, removed, workspace, new Set(run.acked));
    if (fresh) set({ run: fresh });
  },
  gotoStep: (step) =>
    set((state) => {
      if (!state.run) return {};
      const count = runSteps(state.run).length;
      return { run: { ...state.run, step: Math.max(0, Math.min(step, count)) } };
    }),
  nextStep: () => {
    const { run, tryRemove, tryInstall } = get();
    const steps = runSteps(run);
    const step = run ? steps[run.step] : undefined;
    if (!run || !step) return;
    const done = step.action === 'remove' ? tryRemove(step.ids, true) : step.action === 'install' ? tryInstall(step.ids) : true;
    // Refused by the Shop Manual rules: the notice says why, and the step stays.
    if (!done) return;
    const acked = new Set(run.acked).add(step.key);
    const { removed, workspace } = get();
    set({
      run: { ...run, acked, step: firstOpen(specIndex, worldOf({ removed, workspace }), steps, acked, run.step + 1) },
      // The card already says what comes next.
      notice: null,
      selectedId: null,
    });
  },
  endJob: () =>
    set((state) => {
      const job = jobById(state.run?.jobId);
      // A tour turned the wiring overlay on.
      return { run: null, focus: { ids: null, serial: nextSerial() }, ...(job && !isReversible(job) ? { wiring: false } : {}) };
    }),
  notify: (text, tone = 'info') => set({ notice: { text, tone, serial: nextSerial() } }),
}));

/** True for an assembly the rules will lift as one piece. */
export function liftsAsUnit(id: string): boolean {
  const part = specIndex.parts.get(id);
  return !!part && isAssembly(part) && specIndex.blockers.has(id);
}
