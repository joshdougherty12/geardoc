// A template of the bolts on a part, full size: the part's outline seen down the
// bolts, with a numbered hole for each. Pure: points and triangles in, millimetres out.

import { resolve, type SpecIndex } from './model.ts';

export type P3 = readonly [number, number, number];
export type P2 = [number, number];

export interface Bolt {
  id: string;
  /** Under the head, and the way out, in one frame, metres. */
  at: P3;
  out: P3;
}

export interface BoltHole {
  id: string;
  /** Millimetres from the template's top left. */
  x: number;
  y: number;
}

export interface BoltMap {
  /** Millimetres. */
  width: number;
  height: number;
  holes: BoltHole[];
  /** Closed outlines of the part (and its openings), millimetres. */
  outline: P2[][];
}

const dot = (a: P3, b: P3) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a: P3, b: P3): P3 => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const unit = (a: P3): P3 => {
  const length = Math.hypot(...a) || 1;
  return [a[0] / length, a[1] / length, a[2] / length];
};

/** Bolts facing the same way (within about 25 degrees), the largest lot first. */
export function facing(bolts: readonly Bolt[]): Bolt[][] {
  const lots: { out: P3; bolts: Bolt[] }[] = [];
  for (const bolt of bolts) {
    const out = unit(bolt.out);
    const lot = lots.find((each) => dot(each.out, out) > 0.9);
    if (lot) lot.bolts.push(bolt);
    else lots.push({ out, bolts: [bolt] });
  }
  return lots.map((lot) => lot.bolts).sort((a, b) => b.length - a.length);
}

/** Right and up on the template for bolts coming out along `out`: up stays up, and looking straight down, the front is up. */
function frame(out: P3): { right: P3; up: P3 } {
  const guide: P3 = Math.abs(out[1]) > 0.75 ? [0, 0, 1] : [0, 1, 0];
  const right = unit(cross(guide, out));
  return { right, up: cross(out, right) };
}

const MARGIN = 8;

/**
 * The template for bolts that face one way. `triangles` are the part's, nine numbers each in
 * the bolts' frame (metres); `step` is the raster's, in millimetres.
 */
export function boltMap(bolts: readonly Bolt[], triangles: ArrayLike<number>, step?: number): BoltMap {
  const sum = bolts.reduce<P3>((each, { out }) => [each[0] + out[0], each[1] + out[1], each[2] + out[2]], [0, 0, 0]);
  const { right, up } = frame(unit(sum));
  const flat = (p: P3): P2 => [dot(p, right) * 1000, -dot(p, up) * 1000];
  const holes = bolts.map(({ id, at }) => ({ id, at: flat(at) }));
  const corners: P2[] = [];
  for (let i = 0; i + 2 < triangles.length; i += 3) corners.push(flat([triangles[i] ?? 0, triangles[i + 1] ?? 0, triangles[i + 2] ?? 0]));
  let [x0, y0, x1, y1] = [Infinity, Infinity, -Infinity, -Infinity];
  for (const [x, y] of [...holes.map((hole) => hole.at), ...corners]) {
    x0 = Math.min(x0, x);
    y0 = Math.min(y0, y);
    x1 = Math.max(x1, x);
    y1 = Math.max(y1, y);
  }
  x0 -= MARGIN;
  y0 -= MARGIN;
  x1 += MARGIN;
  // Room for the scale bar.
  y1 += MARGIN + 8;
  // Half a millimetre, or coarser on a part over 750 mm long.
  const cell = step ?? Math.max(0.5, Math.max(x1 - x0, y1 - y0) / 1500);
  const cols = Math.ceil((x1 - x0) / cell) + 1;
  const rows = Math.ceil((y1 - y0) / cell) + 1;
  const mask = new Uint8Array(cols * rows);
  for (let i = 0; i + 2 < corners.length; i += 3) {
    fill(mask, cols, rows, [corners[i], corners[i + 1], corners[i + 2]].map((p) => [((p?.[0] ?? 0) - x0) / cell, ((p?.[1] ?? 0) - y0) / cell] as P2));
  }
  const outline = trace(mask, cols, rows)
    .map((loop) => simplify(loop, 1.2).map(([x, y]): P2 => [round(x * cell), round(y * cell)]))
    .filter((loop) => loop.length > 3 && Math.abs(area(loop)) > 30);
  return {
    width: round(x1 - x0),
    height: round(y1 - y0),
    holes: holes.map(({ id, at }) => ({ id, x: round(at[0] - x0), y: round(at[1] - y0) })),
    outline,
  };
}

const round = (value: number) => Math.round(value * 10) / 10;

function area(loop: readonly P2[]): number {
  let sum = 0;
  loop.forEach(([x, y], i) => {
    const [x2, y2] = loop[(i + 1) % loop.length] ?? [x, y];
    sum += x * y2 - x2 * y;
  });
  return sum / 2;
}

/** Marks every cell whose middle a triangle covers; slivers mark the cells their corners are in. */
function fill(mask: Uint8Array, cols: number, rows: number, [a, b, c]: P2[]) {
  if (!a || !b || !c) return;
  const top = Math.max(Math.floor(Math.min(a[1], b[1], c[1])), 0);
  const bottom = Math.min(Math.ceil(Math.max(a[1], b[1], c[1])), rows - 1);
  for (let y = top; y <= bottom; y += 1) {
    let from = Infinity;
    let to = -Infinity;
    for (const [p, q] of [[a, b], [b, c], [c, a]] as const) {
      const [lo, hi] = p[1] < q[1] ? [p, q] : [q, p];
      if (y < lo[1] - 0.5 || y > hi[1] + 0.5) continue;
      const t = hi[1] - lo[1] < 1e-9 ? 0 : Math.min(Math.max((y - lo[1]) / (hi[1] - lo[1]), 0), 1);
      const x = lo[0] + (hi[0] - lo[0]) * t;
      from = Math.min(from, x, hi[1] - lo[1] < 1e-9 ? hi[0] : x);
      to = Math.max(to, x, hi[1] - lo[1] < 1e-9 ? hi[0] : x);
    }
    for (let x = Math.max(Math.round(from), 0); x <= Math.min(Math.round(to), cols - 1); x += 1) mask[y * cols + x] = 1;
  }
}

/** Closed loops round the marked cells, along the cells' edges (marked cells on the right hand). */
export function trace(mask: Uint8Array, cols: number, rows: number): P2[][] {
  const at = (x: number, y: number) => x >= 0 && y >= 0 && x < cols && y < rows && mask[y * cols + x] === 1;
  const key = (x: number, y: number) => y * (cols + 1) + x;
  // Each corner's edges out, as steps of one cell.
  const edges = new Map<number, P2[]>();
  const edge = (x: number, y: number, dx: number, dy: number) => {
    const held = edges.get(key(x, y));
    if (held) held.push([dx, dy]);
    else edges.set(key(x, y), [[dx, dy]]);
  };
  for (let y = 0; y < rows; y += 1) {
    for (let x = 0; x < cols; x += 1) {
      if (!at(x, y)) continue;
      if (!at(x, y - 1)) edge(x, y, 1, 0);
      if (!at(x + 1, y)) edge(x + 1, y, 0, 1);
      if (!at(x, y + 1)) edge(x + 1, y + 1, -1, 0);
      if (!at(x - 1, y)) edge(x, y + 1, 0, -1);
    }
  }
  const loops: P2[][] = [];
  for (const [start, out] of edges) {
    while (out.length > 0) {
      const loop: P2[] = [];
      let x = start % (cols + 1);
      let y = Math.floor(start / (cols + 1));
      let turn: P2 | undefined = out.pop();
      while (turn) {
        loop.push([x, y]);
        const [dx, dy]: P2 = turn;
        x += dx;
        y += dy;
        const next = edges.get(key(x, y)) ?? [];
        // Where two loops touch at a corner, keep to the right.
        const right = next.findIndex(([ex, ey]) => ex === -dy && ey === dx);
        turn = right >= 0 ? next.splice(right, 1)[0] : next.pop();
      }
      loops.push(loop);
    }
  }
  return loops.map(([...points]) => points.map(([x, y]): P2 => [x - 0.5, y - 0.5]));
}

/** Fewer points, none of them moved, and no line further than `tolerance` from the ones left out. */
export function simplify(loop: readonly P2[], tolerance: number): P2[] {
  if (loop.length < 4) return [...loop];
  const keep = new Uint8Array(loop.length);
  const first = loop[0] as P2;
  let far = 0;
  loop.forEach((p, i) => {
    if (Math.hypot(p[0] - first[0], p[1] - first[1]) > Math.hypot((loop[far]?.[0] ?? 0) - first[0], (loop[far]?.[1] ?? 0) - first[1])) far = i;
  });
  const stack: P2[] = [[0, far], [far, loop.length]];
  while (stack.length > 0) {
    const [from, to] = stack.pop() as P2;
    const a = loop[from] as P2;
    const b = loop[to % loop.length] as P2;
    const length = Math.hypot(b[0] - a[0], b[1] - a[1]);
    let worst = 0;
    let index = -1;
    for (let i = from + 1; i < to; i += 1) {
      const p = loop[i] as P2;
      const away = length < 1e-9 ? Math.hypot(p[0] - a[0], p[1] - a[1]) : Math.abs((b[0] - a[0]) * (a[1] - p[1]) - (a[0] - p[0]) * (b[1] - a[1])) / length;
      if (away > worst) {
        worst = away;
        index = i;
      }
    }
    if (worst > tolerance && index > 0) {
      keep[index] = 1;
      stack.push([from, index], [index, to]);
    }
  }
  keep[0] = 1;
  keep[far] = 1;
  return loop.filter((_, i) => keep[i] === 1);
}

/** What a hole's label says of the bolt's thread and length; left blank, to be written in, where the reference does not say. */
export function boltSize(size: string): { thread: string; length: string } {
  const thread = size.match(/M\d+(?:(?:-| × )\d\.\d+)?|\d+\/\d+-\d+|\b\d+-\d+\b(?!\/)/)?.[0] ?? '';
  const rest = thread ? size.slice(size.indexOf(thread) + thread.length) : '';
  const lengths = [...rest.matchAll(/×\s*(\d+(?:-\d+\/\d+|\/\d+|\.\d+)?)/g)].map((each) => each[1]);
  if (lengths.length > 1) return { thread, length: 'mixed lengths' };
  return { thread, length: lengths[0] ? `${lengths[0]} ${thread.startsWith('M') ? 'mm' : 'in'}` : '' };
}

/** Printable area of a letter sheet, millimetres. */
export const PAGE: P2 = [190, 236];

/** How a map is cut up to print full size on letter sheets: each tile's corner. Turned on its side when that takes fewer. */
export function tiles(map: Pick<BoltMap, 'width' | 'height'>): { x: number; y: number }[] {
  const out: { x: number; y: number }[] = [];
  for (let y = 0; y < map.height; y += PAGE[1]) for (let x = 0; x < map.width; x += PAGE[0]) out.push({ x, y });
  return out;
}

/** A quarter turn, to fit a wide part on upright sheets. */
export function turned(map: BoltMap): BoltMap {
  const turn = (x: number, y: number): P2 => [round(map.height - y), x];
  return {
    width: map.height,
    height: map.width,
    holes: map.holes.map(({ id, x, y }) => {
      const [tx, ty] = turn(x, y);
      return { id, x: tx, y: ty };
    }),
    outline: map.outline.map((loop) => loop.map(([x, y]) => turn(x, y))),
  };
}

/** The counted bolts among some ids (groups, or the groups that hold a part): what a map can be made of. */
export function mappable(index: SpecIndex, ids: readonly string[]): string[] {
  const out = new Set<string>();
  for (const id of ids) {
    const ref = resolve(index, id);
    const groups = ref?.kind === 'group' || ref?.kind === 'member' ? [ref.group] : ref?.kind === 'part' ? (index.retaining.get(ref.id) ?? []) : [];
    for (const group of groups) if ((group.qty ?? 0) > 1) out.add(group.id);
  }
  return [...out];
}
