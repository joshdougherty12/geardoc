// The Shop Manual rules: what has to come off before a part or a fastener can,
// and, for reassembly, what has to go back on first. The same rules as
// `simulateJob` in scripts/lib/service-jobs.mjs, which checks every job at build
// time, extended to single fasteners, counted parts and reinstalling.
//
// State is a set of removed node ids (parts, instances and fasteners: never a
// whole group or a counted part, which `nodeIds` expands). On the workbench, the
// part on the bench and everything above it in the tree count as present even if
// they came out of the truck, and blockers outside the bench are ignored.

import type { FastenerGroup } from '../spec/types.ts';
import {
  ancestors,
  groupParent,
  instanceIds,
  isAssembly,
  looseningOrder,
  memberId,
  memberIds,
  nodeIds,
  partOf,
  resolve,
  ruleKey,
  type SpecIndex,
  tighteningOrder,
  within,
} from './model.ts';

export interface World {
  removed: ReadonlySet<string>;
  /** The part id on the workbench, or null in the truck. */
  bench: string | null;
  /** Part and fastener group ids this vehicle does not have: never in the way, never to be put back. */
  absent?: ReadonlySet<string>;
}

export type Reason =
  /** Fasteners of the part's own groups that are still in. */
  | { kind: 'fasteners'; group: FastenerGroup; ids: string[] }
  /** A row of "Parts in the way": `id` has to come off first. */
  | { kind: 'first'; id: string; why: string }
  /** An order-dependent group: `next` is the one to do now. */
  | { kind: 'sequence'; group: FastenerGroup; next: string; seq: number; tighten: boolean }
  /** An assembly with no row comes apart a part at a time. */
  | { kind: 'assembly'; id: string }
  /** Reassembly: this part was in the way of `id`, so `id` goes back on first. */
  | { kind: 'back-first'; id: string; why: string }
  /** Reassembly: the part came off with `id` and goes back on with it. */
  | { kind: 'carried'; id: string }
  /** Reassembly: the part this one sits on or in is off. */
  | { kind: 'parent-off'; id: string };

function shielded(index: SpecIndex, world: World, partId: string): boolean {
  return world.bench !== null && (partId === world.bench || ancestors(index, world.bench).includes(partId));
}

/** A part is off when it, or a part above it in the tree, has been removed. */
export function partGone(index: SpecIndex, world: World, partId: string): boolean {
  if (world.removed.has(partId) && !shielded(index, world, partId)) return true;
  return ancestors(index, partId).some((up) => world.removed.has(up) && !shielded(index, world, up));
}

/** Not on this vehicle: the id, the part it belongs to or holds, or a part above that. */
export function isAbsent(index: SpecIndex, world: Pick<World, 'absent'>, id: string): boolean {
  const { absent } = world;
  if (!absent || absent.size === 0) return false;
  const ref = resolve(index, id);
  if (!ref) return false;
  if (absent.has(id) || absent.has(ruleKey(ref))) return true;
  const part = partOf(ref);
  return absent.has(part) || ancestors(index, part).some((up) => absent.has(up));
}

/**
 * Off, for removal. A whole group is off when every fastener is out or the part it
 * holds is off; a group with no verified count is not modelled and never holds
 * anything. A counted part is off when every instance is.
 */
export function isGone(index: SpecIndex, world: World, id: string): boolean {
  const ref = resolve(index, id);
  if (!ref) return false;
  if (isAbsent(index, world, id)) return true;
  switch (ref.kind) {
    case 'group':
      return (
        ref.group.qty === null ||
        partGone(index, world, groupParent(ref.id)) ||
        memberIds(ref.group).every((member) => world.removed.has(member))
      );
    case 'member':
      return world.removed.has(id) || partGone(index, world, groupParent(ref.group.id));
    case 'instance':
      return world.removed.has(id) || partGone(index, world, ref.base.id);
    case 'part':
      return partGone(index, world, id) || (!!ref.part.count && instanceIds(ref.part).every((each) => world.removed.has(each)));
  }
}

/** On, for reassembly: every fastener of a group is in; every instance of a counted part is in. */
export function isOn(index: SpecIndex, world: World, id: string): boolean {
  const ref = resolve(index, id);
  if (!ref || isAbsent(index, world, id)) return true;
  switch (ref.kind) {
    case 'group':
      return (
        ref.group.qty === null ||
        (!partGone(index, world, groupParent(ref.id)) && memberIds(ref.group).every((member) => !world.removed.has(member)))
      );
    case 'member':
    case 'instance':
      return !isGone(index, world, id);
    case 'part':
      return !partGone(index, world, id) && (!ref.part.count || instanceIds(ref.part).every((each) => !world.removed.has(each)));
  }
}

const counts = (index: SpecIndex, world: World, id: string) => world.bench === null || within(index, id, world.bench);

/** The fastener of an order-dependent group that comes out next. */
export function nextOff(index: SpecIndex, world: World, group: FastenerGroup): string | undefined {
  return looseningOrder(index, group)
    .map((seq) => memberId(group.id, seq))
    .find((id) => !world.removed.has(id));
}

/** The fastener of an order-dependent group that goes in next. */
export function nextOn(index: SpecIndex, world: World, group: FastenerGroup): string | undefined {
  return tighteningOrder(index, group)
    .map((seq) => memberId(group.id, seq))
    .find((id) => world.removed.has(id));
}

/** Why the Shop Manual rules refuse to take `id` off now. Empty when it may come off. */
export function removalReasons(index: SpecIndex, world: World, id: string): Reason[] {
  const ref = resolve(index, id);
  if (!ref || isGone(index, world, id)) return [];
  const reasons: Reason[] = [];
  const key = ruleKey(ref);
  if (ref.kind === 'part' && isAssembly(ref.part) && !index.blockers.has(id)) reasons.push({ kind: 'assembly', id });
  if (ref.kind === 'part' || ref.kind === 'instance') {
    for (const group of index.retaining.get(key) ?? []) {
      if (group.qty === null) continue;
      const ids = memberIds(group).filter((member) => !isGone(index, world, member));
      if (ids.length > 0) reasons.push({ kind: 'fasteners', group, ids });
    }
  }
  const row = index.blockers.get(key);
  if (row) {
    for (const first of [...row.first, ...(world.bench ? [] : row.truck)]) {
      if (counts(index, world, first) && !isGone(index, world, first)) reasons.push({ kind: 'first', id: first, why: row.why });
    }
  }
  if (ref.kind === 'member' && ref.group.order === 'sequence') {
    const next = nextOff(index, world, ref.group);
    const nextRef = next ? resolve(index, next) : undefined;
    if (next && next !== id && nextRef?.kind === 'member') {
      reasons.push({ kind: 'sequence', group: ref.group, next, seq: nextRef.seq, tighten: false });
    }
  }
  return reasons;
}

/** Why the Shop Manual rules refuse to put `id` back now. Empty when it may go on. */
export function installReasons(index: SpecIndex, world: World, carriedBy: ReadonlyMap<string, string>, id: string): Reason[] {
  const ref = resolve(index, id);
  if (!ref || isOn(index, world, id)) return [];
  const reasons: Reason[] = [];
  const home = partOf(ref);
  if (ref.kind === 'group' || ref.kind === 'member') {
    if (partGone(index, world, home)) reasons.push({ kind: 'parent-off', id: home });
    if (ref.kind === 'member' && ref.group.order === 'sequence') {
      const next = nextOn(index, world, ref.group);
      const nextRef = next ? resolve(index, next) : undefined;
      if (next && next !== id && nextRef?.kind === 'member') {
        reasons.push({ kind: 'sequence', group: ref.group, next, seq: nextRef.seq, tighten: true });
      }
    }
  } else {
    const off = ancestors(index, home).find((up) => world.removed.has(up) && !shielded(index, world, up));
    if (off) reasons.push({ kind: 'parent-off', id: off });
    const carrier = carriedBy.get(home);
    if (carrier && isGone(index, world, carrier)) reasons.push({ kind: 'carried', id: carrier });
  }
  for (const { id: other, truckOnly } of index.blocks.get(ruleKey(ref)) ?? []) {
    if (truckOnly && world.bench) continue;
    if (!counts(index, world, other)) continue;
    // What came away with a part goes back with it, as does everything on that.
    const otherRef = resolve(index, other);
    const otherHome = otherRef && partOf(otherRef);
    if (otherHome && [otherHome, ...ancestors(index, otherHome)].some((up) => carriedBy.get(up) === home)) continue;
    if (!isOn(index, world, other)) reasons.push({ kind: 'back-first', id: other, why: index.blockers.get(other)?.why ?? '' });
  }
  return reasons;
}

export interface Removal {
  removed: Set<string>;
  /** For each part that came away with another, the part it came with. */
  carriedBy: Map<string, string>;
}

/**
 * Takes `id` off: a group comes out in loosening order, a counted part instance by
 * instance. With `carries`, the parts its row says come away with it go too.
 */
export function applyRemove(
  index: SpecIndex,
  world: World,
  carriedBy: ReadonlyMap<string, string>,
  id: string,
  carries: boolean,
): Removal {
  const removed = new Set(world.removed);
  const carried = new Map(carriedBy);
  const ref = resolve(index, id);
  if (!ref) return { removed, carriedBy: carried };
  const ids = ref.kind === 'group' ? looseningOrder(index, ref.group).map((seq) => memberId(ref.group.id, seq)) : nodeIds(index, id);
  for (const each of ids) removed.add(each);
  if (carries && (ref.kind === 'part' || ref.kind === 'instance')) {
    const home = partOf(ref);
    for (const other of index.blockers.get(home)?.carries ?? []) {
      if (isGone(index, { ...world, removed }, other)) continue;
      for (const each of nodeIds(index, other)) removed.add(each);
      carried.set(other, home);
    }
  }
  return { removed, carriedBy: carried };
}

/** Puts `id` back, with whatever came off with it. */
export function applyInstall(index: SpecIndex, world: World, carriedBy: ReadonlyMap<string, string>, id: string): Removal {
  const removed = new Set(world.removed);
  const carried = new Map(carriedBy);
  const ref = resolve(index, id);
  if (!ref) return { removed, carriedBy: carried };
  for (const each of nodeIds(index, id)) removed.delete(each);
  if (ref.kind === 'part' || ref.kind === 'instance') {
    const home = partOf(ref);
    if (ref.kind === 'part') carried.delete(home);
    for (const [other, carrier] of carriedBy) {
      if (carrier !== home) continue;
      for (const each of nodeIds(index, other)) removed.delete(each);
      carried.delete(other);
    }
  }
  return { removed, carriedBy: carried };
}
