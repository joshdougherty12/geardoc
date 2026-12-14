import { create } from 'zustand';
import { specIndex, vehicle } from '../spec';
import { resolve } from '../sim/model';
import { type ElectricState, IDLE_VACUUM, type Key, netVolts, readOhms, readVolts, readingText, vacuumAt, type VacuumState } from '../sim/electrics';
import { type DriveState, engineFiring, keyHasReturned } from '../sim/powertrain';
import { isGone } from '../sim/shop';
import { current, usePowertrain } from './powertrain';
import { useSim, worldOf } from './store';

export type MeterMode = 'V' | 'Ω' | 'vac';
export type Lead = 'red' | 'black' | 'vac';

interface MeterState {
  mode: MeterMode;
  /** Test point each lead is on. */
  red: string | null;
  black: string | null;
  vac: string | null;
  /** The lead the next tapped test point takes. */
  armed: 'red' | 'black';
  /** Where the key is left with the engine off. */
  key: Key;
  /** START is held for a test, engine running or not. */
  held: boolean;
  /** Where circuits' own switches stand, where they have been moved: circuit id to choice id. */
  choices: Readonly<Record<string, string>>;
  /** The fault being looked for. */
  symptom: string | null;

  setMode: (mode: MeterMode) => void;
  arm: (lead: 'red' | 'black') => void;
  /** Puts a lead (the armed one unless named) on a test point. */
  touch: (point: string, lead?: Lead) => void;
  setKey: (key: Key, held?: boolean) => void;
  choose: (circuit: string, choice: string) => void;
}

const pointById = new Map(vehicle.testPoints.map((point) => [point.id, point]));
export const testPoint = (id: string | null) => (id ? pointById.get(id) : undefined);

export const useMeter = create<MeterState>()((set, get) => ({
  mode: 'V',
  red: null,
  black: 'bat-',
  vac: null,
  armed: 'red',
  key: 'OFF',
  held: false,
  choices: {},
  symptom: null,

  setMode: (mode) => set({ mode }),
  arm: (armed) => set({ armed }),
  touch: (id, lead) => {
    const point = pointById.get(id);
    if (!point) return;
    if (point.kind === 'vacuum') set({ vac: id, mode: 'vac' });
    else {
      const to = lead === 'black' || lead === 'red' ? lead : get().armed;
      set({ [to]: id, mode: get().mode === 'vac' ? 'V' : get().mode });
    }
  },
  setKey: (key, held = false) => {
    const { controls, set: drive } = usePowertrain.getState();
    const runs = controls.power === 'run' && engineFiring(current(), controls);
    if (key === 'START') drive({ power: 'run' });
    // Back to RUN with the engine running: it goes on running.
    else if (key !== 'RUN' || !runs) drive({ power: 'off' });
    set({ key: key === 'START' ? 'RUN' : key, held: key === 'START' && held });
  },
  choose: (circuit, choice) => set({ choices: { ...get().choices, [circuit]: choice } }),
}));

// The gauge for hoses, the meter for wires: whichever the traced circuit is.
useSim.subscribe((state, before) => {
  if (state.circuits === before.circuits) return;
  const hoses = state.circuits.has('vacuum');
  const { mode } = useMeter.getState();
  if (hoses !== (mode === 'vac')) useMeter.setState({ mode: hoses ? 'vac' : 'V' });
});

// The dash's own Stop turns the key off.
usePowertrain.subscribe((state, before) => {
  if (before.controls.power === 'run' && state.controls.power === 'off') useMeter.setState({ key: 'OFF', held: false });
});

/** Where a circuit's own switch stands. */
export function choiceOf(circuit: string): string | undefined {
  return useMeter.getState().choices[circuit] ?? vehicle.circuits.find((each) => each.id === circuit)?.choices?.[0]?.id;
}

/** Where the key is. */
export function keyNow(drive: DriveState = current()): Key {
  const { controls } = usePowertrain.getState();
  const { key, held } = useMeter.getState();
  if (controls.power === 'off') return key;
  if (held) return 'START';
  return engineFiring(drive, controls) || keyHasReturned(drive, controls) ? 'RUN' : 'START';
}

const symptomNow = () => vehicle.symptoms.find((each) => each.id === useMeter.getState().symptom);

/** A part is on the truck: not off, not left out of this build. */
function fitted(ids: readonly string[]): boolean {
  const world = worldOf(useSim.getState());
  return ids.every((id) => !!resolve(specIndex, id) && !isGone(specIndex, world, id));
}

const NONE: ReadonlySet<string> = new Set();

export function electricState(drive: DriveState = current()): ElectricState {
  const fault = symptomNow()?.fault;
  return {
    key: keyNow(drive),
    running: engineFiring(drive, usePowertrain.getState().controls) && drive.rpm > 0,
    turning: drive.rpm > 0 && !usePowertrain.getState().controls.paused,
    crank: drive.crank,
    choice: choiceOf,
    fitted,
    opened: fault?.opened ? new Set(fault.opened) : NONE,
    ohms: new Map(Object.entries(fault?.ohms ?? {})),
  };
}

export function vacuumState(drive: DriveState = current()): VacuumState {
  const fault = symptomNow()?.fault;
  // A hose that is off the engine leaks as a split one does.
  const loose = vehicle.vacuum.filter((source) => source.kind === 'manifold' && !fitted(source.parts)).length;
  return {
    running: engineFiring(drive, usePowertrain.getState().controls) && drive.rpm > 0,
    turning: drive.rpm > 0,
    throttle: drive.shift.throttle,
    crank: drive.crank,
    leak: Math.min((fault?.leak ?? 0) + loose * 4, IDLE_VACUUM - 4),
    fitted,
    opened: fault?.opened ? new Set(fault.opened) : NONE,
  };
}

export interface MeterFace {
  figure: string;
  unit: string;
}

/** What the meter shows now; null until its leads are placed. */
export function meterFace(): MeterFace | null {
  const { mode, red, black, vac } = useMeter.getState();
  if (mode === 'vac') {
    const source = vehicle.vacuum.find((each) => each.net === vac);
    return source ? { figure: vacuumAt(source, vacuumState()).toFixed(1), unit: 'in-Hg' } : null;
  }
  const [from, to] = [testPoint(red), testPoint(black)];
  if (!from || !to) return null;
  const { elements, ground } = vehicle.electrics;
  return readingText((mode === 'V' ? readVolts : readOhms)(elements, electricState(), ground, from.net, to.net));
}

/** Parts of a circuit with power in them now (or vacuum): drawn lit. */
export function livePartIds(): Set<string> {
  const live = new Set<string>();
  const state = { ...electricState(), crank: 0 };
  const volts = netVolts(vehicle.electrics.elements, state, vehicle.electrics.ground);
  for (const element of vehicle.electrics.elements) {
    const hot = Math.max(volts.get(element.a) ?? 0, volts.get(element.b) ?? 0) > 1;
    if (!hot || element.emf || state.opened.has(element.id) || !fitted(element.parts ?? [])) continue;
    for (const id of element.parts ?? []) if (specIndex.parts.get(id)?.wire) live.add(id);
  }
  const vacuum = vacuumState();
  if (vacuum.running) for (const source of vehicle.vacuum) if (vacuumAt({ ...source, kind: 'manifold' }, vacuum) > 1) for (const id of source.parts) live.add(id);
  return live;
}
