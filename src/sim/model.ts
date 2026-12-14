// Lookups over the generated spec that the Shop Manual rules, the walkthroughs and
// the 3D scene share. Pure functions of the spec data: no three.js, no React, no
// JSON imports, so `scripts/app-logic.test.mjs` can run them under plain Node.
//
// Ids name three kinds of thing in the models (see docs/ARCHITECTURE.md):
//   * a part:      `eng.head.casting`
//   * an instance: `eng.top.pushrod.3`        (parts counted `x12` have no node of their own)
//   * a fastener:  `eng.head.casting.bolt.07` (member 7 of the group `eng.head.casting.bolt`)
// The spec also names whole fastener groups (`eng.head.casting.bolt`) and counted
// parts (`eng.top.pushrod`); `nodeIds` turns those into the nodes that draw them.

import type { Blocker, FastenerGroup, Job, PartNode, ThreadedPart, TighteningSequence, VehicleSpec } from '../spec/types.ts';

export type SpecData = Pick<VehicleSpec, 'partTree' | 'fasteners' | 'sequences' | 'threadedParts' | 'jobs' | 'blockers'>;

export interface SpecIndex {
  roots: readonly PartNode[];
  parts: ReadonlyMap<string, PartNode>;
  parent: ReadonlyMap<string, string>;
  groups: ReadonlyMap<string, FastenerGroup>;
  /** The fastener groups that hold a part on, by part id. */
  retaining: ReadonlyMap<string, readonly FastenerGroup[]>;
  blockers: ReadonlyMap<string, Blocker>;
  /** The reverse of "Comes off first": for an id, the rows that name it. */
  blocks: ReadonlyMap<string, readonly { id: string; truckOnly: boolean }[]>;
  sequences: Readonly<Record<string, TighteningSequence>>;
  threaded: ReadonlyMap<string, ThreadedPart>;
  jobs: ReadonlyMap<string, Job>;
}

export function groupParent(id: string): string {
  return id.slice(0, id.lastIndexOf('.'));
}

export function memberId(groupId: string, seq: number): string {
  return `${groupId}.${String(seq).padStart(2, '0')}`;
}

export function buildIndex(spec: SpecData): SpecIndex {
  const parts = new Map<string, PartNode>();
  const parent = new Map<string, string>();
  const walk = (node: PartNode, up: string | null) => {
    parts.set(node.id, node);
    if (up) parent.set(node.id, up);
    for (const child of node.children) walk(child, node.id);
  };
  for (const root of spec.partTree) walk(root, null);

  const groups = new Map(spec.fasteners.map((group) => [group.id, group]));
  const retaining = new Map<string, FastenerGroup[]>();
  for (const group of spec.fasteners) {
    const owner = groupParent(group.id);
    const list = retaining.get(owner) ?? [];
    list.push(group);
    retaining.set(owner, list);
  }

  const blockers = new Map(Object.entries(spec.blockers ?? {}));
  const blocks = new Map<string, { id: string; truckOnly: boolean }[]>();
  for (const [id, row] of blockers) {
    const add = (first: string, truckOnly: boolean) => {
      const list = blocks.get(first) ?? [];
      list.push({ id, truckOnly });
      blocks.set(first, list);
    };
    for (const first of row.first) add(first, false);
    for (const first of row.truck) add(first, true);
  }

  return {
    roots: spec.partTree,
    parts,
    parent,
    groups,
    retaining,
    blockers,
    blocks,
    sequences: spec.sequences,
    threaded: new Map((spec.threadedParts ?? []).map((part) => [part.id, part])),
    jobs: new Map((spec.jobs ?? []).map((job) => [job.id, job])),
  };
}

export type NodeRef =
  | { kind: 'part'; id: string; part: PartNode }
  | { kind: 'instance'; id: string; base: PartNode; n: number }
  | { kind: 'group'; id: string; group: FastenerGroup }
  | { kind: 'member'; id: string; group: FastenerGroup; seq: number };

export function resolve(index: SpecIndex, id: string): NodeRef | undefined {
  const part = index.parts.get(id);
  if (part) return { kind: 'part', id, part };
  const group = index.groups.get(id);
  if (group) return { kind: 'group', id, group };
  const cut = id.lastIndexOf('.');
  if (cut < 0) return undefined;
  const head = id.slice(0, cut);
  const tail = id.slice(cut + 1);
  if (!/^\d+$/.test(tail)) return undefined;
  const n = Number(tail);
  const owner = index.groups.get(head);
  if (owner && owner.qty !== null && tail.length === 2 && n >= 1 && n <= owner.qty) {
    return { kind: 'member', id, group: owner, seq: n };
  }
  const base = index.parts.get(head);
  if (base?.count && String(n) === tail && n >= 1 && n <= base.count) return { kind: 'instance', id, base, n };
  return undefined;
}

/** The part-tree line a node id belongs to: a fastener belongs to the part it holds. */
export function partOf(ref: NodeRef): string {
  switch (ref.kind) {
    case 'part':
      return ref.id;
    case 'instance':
      return ref.base.id;
    case 'group':
    case 'member':
      return groupParent(ref.group.id);
  }
}

/** The id a "Parts in the way" row would be keyed by. */
export function ruleKey(ref: NodeRef): string {
  if (ref.kind === 'instance') return ref.base.id;
  if (ref.kind === 'member') return ref.group.id;
  return ref.id;
}

export function memberIds(group: FastenerGroup): string[] {
  return Array.from({ length: group.qty ?? 0 }, (_, i) => memberId(group.id, i + 1));
}

export function instanceIds(part: PartNode): string[] {
  return Array.from({ length: part.count ?? 0 }, (_, i) => `${part.id}.${i + 1}`);
}

/** The nodes that draw an id in a model: a group's fasteners, a counted part's instances, or the node itself. */
export function nodeIds(index: SpecIndex, id: string): string[] {
  const ref = resolve(index, id);
  if (!ref) return [];
  if (ref.kind === 'group') return memberIds(ref.group);
  if (ref.kind === 'part' && ref.part.count) return instanceIds(ref.part);
  return [id];
}

export function ancestors(index: SpecIndex, partId: string): string[] {
  const out: string[] = [];
  for (let up = index.parent.get(partId); up; up = index.parent.get(up)) out.push(up);
  return out;
}

/** True when an id is `root` or sits under it in the part tree. */
export function within(index: SpecIndex, id: string, root: string): boolean {
  const ref = resolve(index, id);
  if (!ref) return false;
  const part = partOf(ref);
  return part === root || ancestors(index, part).includes(root);
}

/** False only for a fastener group whose count is unverified: such groups are not drawn. */
export function isModelled(index: SpecIndex, id: string): boolean {
  const ref = resolve(index, id);
  return ref?.kind !== 'group' || ref.group.qty !== null;
}

export function label(index: SpecIndex, id: string): string {
  const ref = resolve(index, id);
  if (!ref) return id;
  switch (ref.kind) {
    case 'part':
      return ref.part.label;
    case 'instance':
      return `${ref.base.label} ${ref.n}`;
    case 'group':
      return ref.group.label;
    case 'member':
      return ref.group.label;
  }
}

/** Position numbers in the order a group comes off: the sequence's own, or the tightening order reversed. */
export function looseningOrder(index: SpecIndex, group: FastenerGroup): number[] {
  const all = Array.from({ length: group.qty ?? 0 }, (_, i) => i + 1);
  if (group.order !== 'sequence') return all;
  const sequence = index.sequences[group.id];
  if (!sequence) return all;
  return sequence.loosen ?? [...sequence.tighten].reverse();
}

export function tighteningOrder(index: SpecIndex, group: FastenerGroup): number[] {
  const all = Array.from({ length: group.qty ?? 0 }, (_, i) => i + 1);
  if (group.order !== 'sequence') return all;
  return index.sequences[group.id]?.tighten ?? all;
}

/** A counted part's instances, or a part with children and no count: an assembly. */
export function isAssembly(part: PartNode): boolean {
  return part.children.length > 0 && !part.count;
}
