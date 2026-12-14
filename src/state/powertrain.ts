import { create } from 'zustand';
import { isFitted } from '../registry/build';
import { vehicle, vehicleSpec } from '../spec';
import {
  advance,
  type Controls,
  DEFAULT_CONTROLS,
  DEG,
  type DriveState,
  moving,
  restState,
  run,
  type Telemetry,
  telemetry,
} from '../sim/powertrain';
import { useGarage } from './garage';

/** A published (or layout) dimension from the spec, as a number. */
export function dim(id: string): number {
  const row = vehicleSpec.dimensions.find((each) => each.id === id);
  if (typeof row?.value !== 'number') throw new Error(`Live simulation: no numeric dimension ${id} in the spec`);
  return row.value;
}

/** The mods fitted, by id. */
function fittedMods(): ReadonlySet<string> {
  const { build } = useGarage.getState();
  return new Set(vehicle.mods.filter((mod) => isFitted(vehicle, build, mod.id)).map((mod) => mod.id));
}

export const drivetrain = vehicle.drivetrain(dim);

const START: Controls = { ...DEFAULT_CONTROLS, mods: fittedMods() };

interface PowertrainState {
  controls: Controls;
  /** The driving controls are showing. */
  open: boolean;
  /** Housings drawn as ghosts so the moving parts inside show. */
  cutaway: boolean;
  telemetry: Telemetry;
  set: (patch: Partial<Controls>) => void;
  setOpen: (open: boolean) => void;
  setCutaway: (on: boolean) => void;
  /** Turns the crank by hand: 15° unless told otherwise. */
  step: (degrees?: number) => void;
  /** Back to No. 1 at top dead centre on its firing stroke, the pose the models are drawn in. */
  toTdc: () => void;
}

// The moving state lives outside React: the 3D view reads it every frame, the read-out a few times a second.
let state: DriveState = restState(drivetrain, START);
let lastTime: number | null = null;
let lastPublish = 0;
let wake: () => void = () => {};
const watchers = new Set<(state: DriveState) => void>();

/** Called with the moving state each time it changes: for dials that follow it every frame without a React render. */
export function watch(fn: (state: DriveState) => void): () => void {
  watchers.add(fn);
  fn(state);
  return () => {
    watchers.delete(fn);
  };
}

function changed() {
  for (const fn of watchers) fn(state);
}

/** The 3D view registers how to ask for a frame (its canvas only draws on demand). */
export function setWake(fn: () => void) {
  wake = fn;
}

function publish(now = performance.now(), force = false) {
  if (!force && now - lastPublish < 125) return;
  lastPublish = now;
  usePowertrain.setState({ telemetry: telemetry(drivetrain, state, usePowertrain.getState().controls) });
}

/** Something is moving: the engine is turning, or a part has not reached where the controls put it. */
export function isActive(): boolean {
  return moving(drivetrain, state, usePowertrain.getState().controls);
}

/**
 * The state for the frame drawn at `time` seconds (the canvas clock). Every model calls this each
 * frame; the first call in a frame moves things on, so all of them draw the same instant.
 */
export function sample(time: number): DriveState {
  if (time === lastTime) return state;
  const dt = lastTime === null ? 0 : Math.min(Math.max(time - lastTime, 0), 0.1);
  lastTime = time;
  if (dt === 0) return state;
  const { controls } = usePowertrain.getState();
  if (moving(drivetrain, state, controls)) {
    state = run(drivetrain, state, controls, dt);
    changed();
    // The last step of a movement is always published, so the read-out never stops short of it.
    publish(undefined, !moving(drivetrain, state, controls));
  } else {
    // Idle: the next frame starts the clock afresh rather than catching up on the time spent idle.
    lastTime = null;
  }
  return state;
}

export function current(): DriveState {
  return state;
}

export const usePowertrain = create<PowertrainState>()((setStore, getStore) => ({
  controls: START,
  // On a phone the controls start folded away, so the vehicle is what is seen first.
  open: typeof window !== 'undefined' && window.matchMedia('(min-width: 56rem)').matches,
  cutaway: false,
  telemetry: telemetry(drivetrain, state, START),
  set: (patch) => {
    const controls = { ...getStore().controls, ...patch };
    if (patch.power === 'off') controls.paused = false;
    // The brake and clutch pedals let the speed control go, as does the key.
    if (patch.power === 'off' || patch.brake || patch.clutchPressed) controls.cruise = false;
    setStore({ controls });
    publish(undefined, true);
    wake();
  },
  setOpen: (open) => setStore({ open }),
  setCutaway: (cutaway) => setStore({ cutaway }),
  step: (degrees = 15) => {
    state = advance(drivetrain, state, getStore().controls, degrees * DEG, 0);
    changed();
    publish(undefined, true);
    wake();
  },
  toTdc: () => {
    state = { ...state, crank: 0, angles: restState(drivetrain, getStore().controls).angles };
    changed();
    publish(undefined, true);
    wake();
  },
}));

useGarage.subscribe((now, before) => {
  if (now.build !== before.build) usePowertrain.getState().set({ mods: fittedMods() });
});
