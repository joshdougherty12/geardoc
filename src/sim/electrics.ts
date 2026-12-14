// A vehicle's wiring as a small DC circuit, and what a meter reads on it. Each
// element (a wire, a load, a switch, a source) joins two nets; the solver finds
// every net's voltage by nodal analysis. An element whose part is off the vehicle,
// or that a fault has opened, is simply not there. Pure.

export type Key = 'OFF' | 'ACC' | 'RUN' | 'START';
export const KEYS: readonly Key[] = ['OFF', 'ACC', 'RUN', 'START'];

/** What the circuit depends on besides its parts. */
export interface ElectricState {
  key: Key;
  /** The engine runs on its own. */
  running: boolean;
  /** Crank angle in radians, for what switches as the engine turns. */
  crank: number;
  /** The engine is turning, by its own power or the starter's. */
  turning: boolean;
  /** Where a circuit's own switch stands (`CircuitDef.choices`): the fuel tank, the air conditioning. */
  choice: (circuit: string) => string | undefined;
  /** True when none of the parts an element needs is off the vehicle. */
  fitted: (ids: readonly string[]) => boolean;
  /** Element ids a fault has opened, and element ids it has given another resistance. */
  opened: ReadonlySet<string>;
  ohms: ReadonlyMap<string, number>;
}

/** Net voltages of the pass before, for what switches on voltage (a relay, a module). */
export type Volts = (net: string) => number;

export interface NetElement {
  id: string;
  a: string;
  b: string;
  ohms: number;
  /** A source: its voltage, `a` above `b`. Zero or undefined: none. */
  emf?: (state: ElectricState, volts: Volts) => number;
  /** Closed only when true. */
  when?: (state: ElectricState, volts: Volts) => boolean;
  /** Part ids that all have to be on the vehicle. */
  parts?: readonly string[];
}

export interface TestPoint {
  id: string;
  label: string;
  /** The net a meter lead touches, or the vacuum source a gauge taps. */
  net: string;
  kind: 'electric' | 'vacuum';
  /** The part it is on, and where in the part's box (0 to 1 along left, up, forward). */
  part: string;
  at: readonly [number, number, number];
  circuits: readonly string[];
}

/** Leak across every net so that one joined to nothing reads zero: about what a meter's own ten megohms does. */
const LEAK = 1e-7;

/** Solves `matrix · x = rhs` in place. */
function solveLinear(matrix: number[][], rhs: number[]): number[] {
  const n = rhs.length;
  for (let col = 0; col < n; col += 1) {
    let pivot = col;
    for (let row = col + 1; row < n; row += 1) if (Math.abs(matrix[row]![col]!) > Math.abs(matrix[pivot]![col]!)) pivot = row;
    [matrix[col], matrix[pivot]] = [matrix[pivot]!, matrix[col]!];
    [rhs[col], rhs[pivot]] = [rhs[pivot]!, rhs[col]!];
    const lead = matrix[col]![col]!;
    for (let row = col + 1; row < n; row += 1) {
      const factor = matrix[row]![col]! / lead;
      if (factor === 0) continue;
      for (let k = col; k < n; k += 1) matrix[row]![k]! -= factor * matrix[col]![k]!;
      rhs[row]! -= factor * rhs[col]!;
    }
  }
  const x = new Array<number>(n).fill(0);
  for (let row = n - 1; row >= 0; row -= 1) {
    let sum = rhs[row]!;
    for (let k = row + 1; k < n; k += 1) sum -= matrix[row]![k]! * x[k]!;
    x[row] = sum / matrix[row]![row]!;
  }
  return x;
}

interface Branch {
  a: string;
  b: string;
  siemens: number;
  emf: number;
}

function nodal(branches: readonly Branch[], ground: string, injected?: { into: string; out: string }): Map<string, number> {
  const nets = [...new Set([...branches.flatMap(({ a, b }) => [a, b]), ...(injected ? [injected.into, injected.out] : [])])].filter((net) => net !== ground);
  const row = new Map(nets.map((net, i) => [net, i]));
  const matrix = nets.map((_, i) => nets.map((__, j) => (i === j ? LEAK : 0)));
  const rhs = nets.map(() => 0);
  for (const { a, b, siemens, emf } of branches) {
    const i = row.get(a);
    const j = row.get(b);
    if (i !== undefined) {
      matrix[i]![i]! += siemens;
      rhs[i]! += siemens * emf;
      if (j !== undefined) matrix[i]![j]! -= siemens;
    }
    if (j !== undefined) {
      matrix[j]![j]! += siemens;
      rhs[j]! -= siemens * emf;
      if (i !== undefined) matrix[j]![i]! -= siemens;
    }
  }
  if (injected) {
    const into = row.get(injected.into);
    const out = row.get(injected.out);
    if (into !== undefined) rhs[into]! += 1;
    if (out !== undefined) rhs[out]! -= 1;
  }
  const x = solveLinear(matrix, rhs);
  const volts = new Map(nets.map((net, i) => [net, x[i]!]));
  volts.set(ground, 0);
  return volts;
}

const present = (element: NetElement, state: ElectricState) => !state.opened.has(element.id) && state.fitted(element.parts ?? []);

function branchesOf(elements: readonly NetElement[], state: ElectricState, volts: Volts, sources: boolean): Branch[] {
  const out: Branch[] = [];
  for (const element of elements) {
    if (!present(element, state)) continue;
    if (element.when && !element.when(state, volts)) continue;
    const emf = element.emf?.(state, volts) ?? 0;
    // Without sources: the battery is unhooked, not shorted out.
    if (element.emf && (!sources || emf === 0)) continue;
    out.push({ a: element.a, b: element.b, siemens: 1 / (state.ohms.get(element.id) ?? element.ohms), emf });
  }
  return out;
}

/** Every net's voltage above `ground` (the battery's negative post). */
export function netVolts(elements: readonly NetElement[], state: ElectricState, ground: string): Map<string, number> {
  let volts = new Map<string, number>();
  let last = '';
  // Relays and modules switch on what the circuit gives them: settle in a few passes.
  for (let pass = 0; pass < 6; pass += 1) {
    const before = volts;
    const branches = branchesOf(elements, state, (net) => before.get(net) ?? 0, true);
    const shape = branches.map(({ a, b, emf }) => `${a}>${b}${emf}`).join();
    if (shape === last) break;
    last = shape;
    volts = nodal(branches, ground);
  }
  return volts;
}

/** Resistance between two nets with the power off, in ohms; Infinity when nothing joins them. */
export function netOhms(elements: readonly NetElement[], state: ElectricState, ground: string, from: string, to: string): number {
  if (from === to) return 0;
  const dead: ElectricState = { ...state, key: 'OFF', running: false, turning: false };
  const branches = branchesOf(elements, dead, () => 0, false);
  const volts = nodal(branches, ground, { into: from, out: to });
  const ohms = (volts.get(from) ?? 0) - (volts.get(to) ?? 0);
  return ohms > 1e6 ? Infinity : ohms;
}

export type Reading =
  | { kind: 'volts'; value: number }
  | { kind: 'ohms'; value: number }
  | { kind: 'open' }
  /** Ohms on a circuit with power in it. */
  | { kind: 'live' };

/** Resistance of the meter's own leads: what a dead short reads. */
export const LEAD_OHMS = 0.2;

export function readVolts(elements: readonly NetElement[], state: ElectricState, ground: string, red: string, black: string): Reading {
  const volts = netVolts(elements, state, ground);
  return { kind: 'volts', value: (volts.get(red) ?? 0) - (volts.get(black) ?? 0) };
}

export function readOhms(elements: readonly NetElement[], state: ElectricState, ground: string, red: string, black: string): Reading {
  const volts = netVolts(elements, state, ground);
  if (Math.abs((volts.get(red) ?? 0) - (volts.get(black) ?? 0)) > 0.05) return { kind: 'live' };
  const ohms = netOhms(elements, state, ground, red, black);
  return ohms === Infinity ? { kind: 'open' } : { kind: 'ohms', value: ohms + LEAD_OHMS };
}

/** A reading the way a meter shows it. */
export function readingText(reading: Reading): { figure: string; unit: string } {
  switch (reading.kind) {
    case 'volts': {
      const value = Math.abs(reading.value) < 0.005 ? 0 : reading.value;
      return Math.abs(value) < 0.5 && value !== 0 ? { figure: (value * 1000).toFixed(0), unit: 'mV' } : { figure: value.toFixed(1), unit: 'V' };
    }
    case 'ohms':
      return reading.value >= 1000 ? { figure: (reading.value / 1000).toFixed(1), unit: 'kΩ' } : { figure: reading.value.toFixed(reading.value < 100 ? 1 : 0), unit: 'Ω' };
    case 'open':
      return { figure: 'OL', unit: 'Ω' };
    case 'live':
      return { figure: 'LIVE', unit: '' };
  }
}

// ---------------------------------------------------------------------------- vacuum

export interface VacuumState {
  running: boolean;
  turning: boolean;
  /** Accelerator, 0 to 1. */
  throttle: number;
  crank: number;
  /** In-Hg lost to a leak, as a fault gives it. */
  leak: number;
  fitted: (ids: readonly string[]) => boolean;
  opened: ReadonlySet<string>;
}

export interface VacuumSource {
  net: string;
  /** Manifold vacuum, or ported: none until the throttle opens past the port. */
  kind: 'manifold' | 'ported';
  /** Hoses and fittings between it and the engine. */
  parts: readonly string[];
  /** Held by a check valve: still there for a while with the engine off. */
  holds?: boolean;
}

/** Warm idle vacuum of a sound engine, in-Hg: inside Ford's 18 to 21. */
export const IDLE_VACUUM = 19;

/** In the intake manifold, in-Hg. The needle quivers with the intake strokes. */
export function manifoldVacuum(state: VacuumState): number {
  if (!state.turning) return 0;
  if (!state.running) return 3;
  const steady = IDLE_VACUUM - 15 * state.throttle - state.leak;
  const strokes = Math.sin(state.crank * 3) * (state.leak > 0 ? 0.9 : 0.2);
  return Math.max(steady + strokes, 0);
}

export function vacuumAt(source: VacuumSource, state: VacuumState): number {
  if (!state.fitted(source.parts) || source.parts.some((id) => state.opened.has(id))) return 0;
  const manifold = manifoldVacuum(state);
  if (source.kind === 'manifold') return manifold;
  // Ported: the plate uncovers the port as it opens.
  return manifold * Math.min(state.throttle * 6, 1);
}
