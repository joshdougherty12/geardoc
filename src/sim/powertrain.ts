/**
 * Live powertrain kinematics ("slow-motion cutaway"): everything that turns or slides, driven from
 * one crank angle so that every part stays in mechanical step. Pure and deterministic: no three.js,
 * no React, no clock. The same inputs always give the same pose.
 *
 * Conventions
 * - `crank` is the crankshaft angle in radians since No. 1 was at top dead centre on its firing
 *   stroke, which is how the engine model is drawn. It grows in the engine's direction of
 *   rotation: clockwise seen from the front.
 * - Every other shaft keeps its own accumulated angle, positive in the direction that shaft turns
 *   when the vehicle drives forward (a reverse gear makes it negative). Speeds are factors of crank
 *   speed, so a running engine (crank advanced by rpm × time) and a 15° step share one code path.
 * - Sliding parts are in inches from where the models draw them, positive toward the front.
 * - Engine and road speeds run from the real idle to the red line; road speed is exact through the
 *   gears and the tire, and how fast they change is a guess (src/sim/road.ts). Slow motion slows the clock
 *   for them so that the engine is seen to turn at SLOW_RPM at idle; the pedals, levers and the
 *   shifting go at the driver's own pace either way.
 */

import { drive as roadStep, type EngineDemand, launchSpeed, type Link, RAD, type RoadSpec, roadMph, tireRadius } from './road.ts';

export type Cylinder = number;
export type Gear = 'R' | 'N' | '1' | '2' | '3' | '4';
export type Range = '2H' | '4H' | 'N' | '4L';
export type Hubs = 'FREE' | 'LOCK';
export type Stroke = 'Power' | 'Exhaust' | 'Intake' | 'Compression';
export type ValveKind = 'exhaust' | 'intake';

export const GEARS: readonly Gear[] = ['R', 'N', '1', '2', '3', '4'];
export const RANGES: readonly Range[] = ['2H', '4H', 'N', '4L'];
export const TAU = Math.PI * 2;
export const DEG = Math.PI / 180;
/** The starter turns the engine this long before it catches. */
export const CRANKING_SECONDS = 0.8;

/** What one vehicle's engine, gearbox and axles do: see src/sim/drivetrains. */
export interface Drivetrain {
  engine: EngineGeometry;
  /** The engine and the vehicle on the road. */
  road: RoadSpec;
  /** Seconds for the gas pedal to reach the floor in slow motion, so the linkage can be followed; at full speed it goes down at a foot's pace. */
  pedalSeconds: number;
  /** Has a speed control. */
  speedControl?: boolean;
  /** Has a transfer case and front hubs. */
  fourWheelDrive: boolean;
  /** Has air conditioning. */
  airConditioning: boolean;
  /** Steering wheel from straight ahead to lock, radians, and turns of it to one of the Pitman arm. */
  steering: { lock: number; ratio: number };
  travel: ShiftTravel;
  /** Speed of every shaft as a factor of crank speed. */
  speeds(shift: Shift, controls: Pick<Controls, 'faults' | 'mods'>): Speeds;
  /** The gearbox's ratios as printed in the manuals. */
  printed: Readonly<Record<Gear, number>>;
  /** The shift pattern seen from above, left to right: the gear forward and the gear back in each gate. */
  pattern: readonly (readonly [Gear | null, Gear | null])[];
  /** Shows the full read-out of what is turning. */
  readout?: boolean;
}

/** Shift travel, inches: the sliders out of neutral (positive to the front), and where the lever's lower end stands for each gate. */
export interface ShiftTravel {
  first: number;
  second: number;
  third: number;
  fourth: number;
  reverse: number;
  gate: Readonly<Record<'12' | '34' | 'R', number>> & { /** Where it rests in neutral, if not in the 3-4 gate. */ readonly N?: number };
}

// ---------------------------------------------------------------------------- controls and shift state

/** What the controls ask for. */
export interface Controls {
  /** The ignition key. */
  power: 'off' | 'run';
  /** The crank is held still (the pedals, levers and wheel still move). */
  paused: boolean;
  gas: number; // accelerator pedal: 0 up .. 1 on the floor
  brake: boolean;
  clutchPressed: boolean;
  gear: Gear;
  range: Range;
  hubs: Hubs;
  steer: number; // steering wheel, radians from straight ahead, positive to the right
  /** Slow motion: the engine is seen at SLOW_RPM at idle, and everything that turns goes as much slower. */
  slow: boolean;
  /** Air conditioning on: the compressor clutch is in. */
  ac: boolean;
  /** Speed control set: its servo holds the throttle. */
  cruise: boolean;
  /** What is broken, while a fault is being looked for. */
  faults: ReadonlySet<DriveFault>;
  /** The mods fitted, by id. */
  mods: ReadonlySet<string>;
}

/** Faults that change how the vehicle runs. */
export type DriveFault =
  | 'no_crank'
  | 'slow_crank'
  | 'no_fire'
  /** Runs on the start circuit only: dies as the key comes back. */
  | 'no_fire_run'
  | 'rough'
  | 'stumble'
  | 'hard_pedal'
  /** Second's synchronizer never lets the sleeve through. */
  | 'sync_2'
  | 'clutch_drag'
  | 'hub_lh';

const NO_FAULTS: ReadonlySet<DriveFault> = new Set();

/** The models are drawn in this state: neutral, two-wheel drive, hubs free, clutch engaged, throttle closed. */
export const DEFAULT_CONTROLS: Controls = {
  power: 'off',
  paused: false,
  gas: 0,
  brake: false,
  clutchPressed: false,
  gear: 'N',
  range: '2H',
  hubs: 'FREE',
  steer: 0,
  slow: false,
  ac: false,
  cruise: false,
  faults: NO_FAULTS,
  mods: new Set(),
};

/** Where every sliding or swinging part is (inches, 0..1 for the pedals and hubs, radians for the steering wheel). */
export interface Shift {
  s12: number; // first and second's slider: back for first, forward for second
  s34: number; // third and fourth's synchronizer: back for third, forward for fourth
  rev: number; // reverse idler: into mesh
  gate: number; // the shift lever's lower end across the gates
  tc: number; // transfer case selector: 0 2H, 1 4H, 2 N, 3 4L
  hubs: number; // 0 free .. 1 locked
  clutch: number; // 0 engaged .. 1 pedal down
  throttle: number; // 0 .. 1 accelerator pedal down
  brake: number; // 0 .. 1 pedal down
  steer: number; // steering wheel, radians, positive to the right
  ac: number; // compressor clutch: 0 free .. 1 in
  cruise: number; // speed control servo: 0 at rest .. 1 holding the throttle
}

const GEAR_KEYS = ['s12', 's34', 'rev'] as const;

/** Where the controls ask every sliding part to be, with the clutch pedal up unless it is held down. The speed control's servo works the throttle too, once it has a speed to hold. */
export function shiftTarget(drive: Drivetrain, controls: Controls, state?: DriveState): Shift {
  const g = controls.gear;
  const { travel } = drive;
  const servoOn = controls.cruise && controls.power === 'run' && drive.speedControl === true;
  const servo = servoOn && state ? servoOpening(drive, state) : 0;
  return {
    s12: g === '1' ? travel.first : g === '2' ? travel.second * (controls.faults.has('sync_2') ? BALK : 1) : 0,
    s34: g === '3' ? travel.third : g === '4' ? travel.fourth : 0,
    rev: g === 'R' ? travel.reverse : 0,
    gate: g === 'N' ? (travel.gate.N ?? travel.gate['34']) : travel.gate[g === '1' || g === '2' ? '12' : g === 'R' ? 'R' : '34'],
    tc: RANGES.indexOf(controls.range),
    hubs: controls.hubs === 'LOCK' ? 1 : 0,
    clutch: controls.clutchPressed ? 1 : 0,
    throttle: Math.max(controls.gas, servo),
    brake: controls.brake ? (controls.faults.has('hard_pedal') ? 0.35 : 1) : 0,
    steer: Math.min(Math.max(controls.steer, -drive.steering.lock), drive.steering.lock),
    ac: controls.ac && drive.airConditioning ? 1 : 0,
    cruise: servoOn ? 1 : 0,
  };
}

/** How far into second a worn synchronizer lets the sleeve go. */
const BALK = 0.55;

const EPS = 1e-6;
export const near = (value: number, target: number) => Math.abs(value - target) < EPS;
const approach = (value: number, target: number, step: number) =>
  value < target ? Math.min(value + step, target) : Math.max(value - step, target);

/** Rates: inches (or selector positions, fractions, or radians for the steering) per second. */
const RATE = { slide: 4, gate: 8, tc: 4, hubs: 2, clutch: 1 / 0.25, brake: 6, steer: 14, ac: 6, cruise: 1.5 };
/** Seconds for a foot to put the gas pedal on the floor at full speed. */
const FOOT_SECONDS = 0.2;

/** A gear, or the transfer case through neutral, still has to be shifted. */
function shifting(shift: Shift, target: Shift): boolean {
  return (
    GEAR_KEYS.some((key) => !near(shift[key], target[key])) ||
    !near(shift.gate, target.gate) ||
    (!near(shift.tc, target.tc) && Math.max(shift.tc, target.tc) > 1)
  );
}

/**
 * The driver's left foot: the clutch goes down for every shift, and while the brake is held or the
 * starter turns with a gear engaged, without the pedal having to be held.
 */
function leftFoot(state: DriveState, controls: Controls, target: Shift): number {
  if (controls.clutchPressed || shifting(state.shift, target)) return 1;
  const inGear = controls.gear !== 'N' && controls.range !== 'N';
  return controls.power === 'run' && inGear && (controls.brake || !engineFiring(state, controls)) ? 1 : 0;
}

/**
 * Moves the sliding parts toward what the controls ask for, the way a shift is made: the clutch goes
 * down, whatever is in mesh comes out to neutral, the lever crosses to the new gate, the new gear
 * goes in, and the clutch comes up.
 */
export function moveShift(drive: Drivetrain, state: DriveState, controls: Controls, dt: number): Shift {
  const { shift } = state;
  const target = shiftTarget(drive, controls, state);
  const next = { ...shift };
  next.clutch = approach(shift.clutch, leftFoot(state, controls, target), RATE.clutch * dt);
  // A clutch that will not release keeps the gears turning, and nothing will go in.
  const drags = controls.faults.has('clutch_drag') && state.rpm > 0;
  const wait = shifting(shift, target) && (drags || !near(shift.clutch, 1));
  if (!wait) {
    const leaving = GEAR_KEYS.filter((key) => near(target[key], 0) && !near(shift[key], 0));
    if (leaving.length) {
      for (const key of leaving) next[key] = approach(shift[key], 0, RATE.slide * dt);
    } else if (!near(shift.gate, target.gate)) {
      next.gate = approach(shift.gate, target.gate, RATE.gate * dt);
    } else {
      // From one gear to another on the same slider: to neutral first, so it stops there on the way.
      for (const key of GEAR_KEYS) {
        const through = shift[key] * target[key] < 0 ? 0 : target[key];
        next[key] = approach(shift[key], through, RATE.slide * dt);
      }
    }
    next.tc = approach(shift.tc, target.tc, RATE.tc * dt);
  }
  next.hubs = approach(shift.hubs, target.hubs, RATE.hubs * dt);
  next.throttle = approach(shift.throttle, target.throttle, dt / (controls.slow ? drive.pedalSeconds : FOOT_SECONDS));
  next.brake = approach(shift.brake, target.brake, RATE.brake * dt);
  next.steer = approach(shift.steer, target.steer, RATE.steer * dt);
  next.ac = approach(shift.ac, target.ac, RATE.ac * dt);
  next.cruise = approach(shift.cruise, target.cruise, RATE.cruise * dt);
  return next;
}

/** Every sliding part is where the controls ask for it, the clutch pedal included. */
export function settled(drive: Drivetrain, state: DriveState, controls: Controls): boolean {
  const target = shiftTarget(drive, controls, state);
  target.clutch = leftFoot(state, controls, target);
  return (Object.keys(target) as (keyof Shift)[]).every((key) => near(state.shift[key], target[key]));
}

/** The engine has caught: the key is on and the starter has done its turn. */
export function engineFiring(state: DriveState, controls: Controls): boolean {
  const { faults } = controls;
  if (faults.has('no_crank') || faults.has('slow_crank') || faults.has('no_fire')) return false;
  if (keyHasReturned(state, controls)) return false;
  return controls.power === 'run' && state.cranked >= CRANKING_SECONDS;
}

/** The key has come back to RUN on an engine that then died. */
export function keyHasReturned(state: DriveState, controls: Controls): boolean {
  return controls.faults.has('no_fire_run') && state.cranked >= CRANKING_SECONDS + 1;
}

/** How the speed control's servo hunts round the speed it was set at. */
const SERVO = { gain: 0.05, reset: 0.02 }; // throttle per mph, and per mph-second

/** The gearbox drives the wheels and the clutch is in: the speed control only works then. */
function pulling(drive: Drivetrain, shift: Shift): boolean {
  return engagedGear(drive.travel, shift) !== 'N' && engagedRange(shift) !== 'N' && shift.clutch < 0.5;
}

/** The throttle the speed control's servo holds, 0..1. */
export function servoOpening(drive: Drivetrain, state: DriveState): number {
  if (state.held === null || !pulling(drive, state.shift)) return 0;
  const error = state.held - Math.abs(roadMph(drive.road, state.wheel));
  return Math.min(Math.max(state.servo + SERVO.gain * error, 0), 1);
}

/** What the key, the pedal and any fault have the engine do: burn (and how much), or be turned by the starter, or neither. */
export function engineDemand(drive: Drivetrain, state: DriveState, controls: Controls, shift: Shift = state.shift): EngineDemand {
  const { faults } = controls;
  const spec = drive.road;
  if (controls.power === 'off' || keyHasReturned(state, controls)) return { fire: null, starter: null };
  if (!engineFiring(state, controls)) {
    if (faults.has('no_crank')) return { fire: null, starter: null };
    return { fire: null, starter: faults.has('slow_crank') ? spec.cranking / 3 : spec.cranking };
  }
  // A rough engine will not hold its idle, nor take the throttle.
  if (faults.has('rough')) {
    const target = (spec.idle / 60) * (58 + 16 * Math.sin(state.clock * 1.3) + 9 * Math.sin(state.clock * 3.5));
    return { fire: { throttle: 0, idle: target }, starter: null };
  }
  // A stumble: for a second after the pedal goes down it nearly dies.
  if (faults.has('stumble') && controls.gas > 0 && state.gasHeld < 1) return { fire: { throttle: 0, idle: spec.idle / 2 }, starter: null };
  return { fire: { throttle: shift.throttle, idle: spec.idle }, starter: null };
}

/** The gear actually in mesh: one counts only once its sleeve or sliding gear has arrived. */
export function engagedGear(travel: ShiftTravel, shift: Shift): Gear {
  if (near(shift.s12, travel.first)) return '1';
  if (near(shift.s12, travel.second)) return '2';
  if (near(shift.s34, travel.third)) return '3';
  if (near(shift.s34, travel.fourth)) return '4';
  if (near(shift.rev, travel.reverse)) return 'R';
  return 'N';
}

/** The range actually engaged; between positions the transfer case is in neutral. */
export function engagedRange(shift: Shift): Range {
  const position = Math.round(shift.tc);
  return near(shift.tc, position) ? (RANGES[position] ?? 'N') : 'N';
}

// ---------------------------------------------------------------------------- speeds and state

/** Speed of each shaft as a factor of crank speed, positive the way it turns driving forward. */
export interface Speeds {
  input: number;
  counter: number;
  first: number;
  third: number;
  second: number;
  idler: number;
  output: number;
  tcCarrier: number; // transfer case planet carrier (all the tc- speeds but the rear one are zero without one)
  tcSleeve: number; // reduction sleeve: with the input in high and N, with the carrier in low
  tcRear: number; // the rear driveshaft
  tcFront: number;
  rearCarrier: number;
  frontCarrier: number;
  frontWheel: number;
  /** The left front wheel: with the right one, unless its hub will not lock. */
  frontWheelLeft: number;
  /** The air conditioning compressor's shaft. */
  compressor: number;
}

/** Shafts that turn with the gearbox input whether or not a gear is in; and those the engine itself drives. */
const INPUT_SIDE: ReadonlySet<keyof Speeds> = new Set(['input', 'counter', 'first', 'second', 'third', 'idler']);
const ENGINE_SIDE: ReadonlySet<keyof Speeds> = new Set(['compressor']);

export type Angles = { [K in keyof Speeds]: number };

/** The whole moving state. */
export interface DriveState {
  crank: number;
  angles: Angles;
  shift: Shift;
  /** Engine speed, rpm. */
  rpm: number;
  /** The driven wheels, rpm, positive forward: the vehicle's speed on the road. */
  wheel: number;
  /** Seconds since the key was switched on, the first of them on the starter (the driver's own time, slow motion or not). */
  cranked: number;
  /** Seconds the gas has been down, and seconds gone by: the engine's time, slowed in slow motion. */
  gasHeld: number;
  clock: number;
  /** The speed control: the speed it holds, mph (null when it is not set), and its servo's own share of the throttle. */
  held: number | null;
  servo: number;
  faults: ReadonlySet<DriveFault>;
}

export const zeroAngles = (): Angles => ({
  input: 0,
  counter: 0,
  first: 0,
  third: 0,
  second: 0,
  idler: 0,
  output: 0,
  tcCarrier: 0,
  tcSleeve: 0,
  tcRear: 0,
  tcFront: 0,
  rearCarrier: 0,
  frontCarrier: 0,
  frontWheel: 0,
  frontWheelLeft: 0,
  compressor: 0,
});

/** The pose the models are drawn in, with the sliding parts where the controls put them. */
export function restState(drive: Drivetrain, controls: Controls = DEFAULT_CONTROLS): DriveState {
  return {
    crank: 0,
    angles: zeroAngles(),
    shift: shiftTarget(drive, controls),
    rpm: 0,
    wheel: 0,
    cranked: 0,
    gasHeld: 0,
    clock: 0,
    held: null,
    servo: 0,
    faults: controls.faults,
  };
}

/** Turns the crank by `dCrank` radians (everything else follows at its own speed) and moves the sliding parts for `dt` seconds. */
export function advance(drive: Drivetrain, state: DriveState, controls: Controls, dCrank: number, dt: number): DriveState {
  const shift = dt > 0 ? moveShift(drive, state, controls, dt) : state.shift;
  const k = drive.speeds(shift, controls);
  const angles = { ...state.angles };
  for (const key of Object.keys(angles) as (keyof Angles)[]) angles[key] += k[key] * dCrank;
  return { ...state, crank: state.crank + dCrank, angles, shift, faults: controls.faults };
}

/** Slow motion shows the engine at this speed at idle, rpm. */
export const SLOW_RPM = 60;

/** How fast the engine's and the vehicle's time goes against the driver's: 1 at full speed. */
export const timeScale = (drive: Drivetrain, controls: Pick<Controls, 'slow'>) => (controls.slow ? SLOW_RPM / drive.road.idle : 1);

/** Vehicle speed, m/s, positive forward. */
const roadSpeed = (drive: Drivetrain, wheel: number) => wheel * RAD * tireRadius(drive.road);

/**
 * Each shaft's speed for one turn of the driven wheels: through the gear that is in, or, with the
 * gearbox in neutral and the vehicle rolling, what the wheels still turn behind it. Null when the
 * wheels turn nothing (the transfer case in neutral).
 */
function behindWheels(drive: Drivetrain, shift: Shift, controls: Controls): Speeds | null {
  const inGear = drive.speeds({ ...shift, clutch: 0 }, controls);
  if (inGear.rearCarrier !== 0) return inGear;
  const direct = drive.speeds({ ...shift, s12: 0, rev: 0, s34: drive.travel.fourth, clutch: 0 }, controls);
  return direct.rearCarrier !== 0 ? direct : null;
}

/**
 * Lets `dt` seconds of the driver's time go by: the pedals and levers move, and the engine and the
 * vehicle answer them (src/sim/road.ts); every part turns with its shaft.
 */
export function run(drive: Drivetrain, state: DriveState, controls: Controls, dt: number): DriveState {
  const cranked = controls.power === 'off' ? 0 : Math.min(state.cranked + dt, CRANKING_SECONDS + 1);
  if (controls.paused) return { ...advance(drive, state, controls, 0, dt), cranked };
  const seconds = dt * timeScale(drive, controls);
  const shift = moveShift(drive, state, controls, dt);
  const inGear = drive.speeds({ ...shift, clutch: 0 }, controls);
  const tied = inGear.rearCarrier !== 0;
  const engaged = controls.faults.has('clutch_drag') ? 1 : 1 - shift.clutch;
  const link: Link | null = tied ? { ratio: 1 / inGear.rearCarrier, engaged, keep: engineFiring(state, controls) ? launchSpeed(drive.road, shift.throttle) : null } : null;
  const before = roadSpeed(drive, state.wheel);
  const motion = roadStep(drive.road, state.rpm, before, engineDemand(drive, state, controls, shift), link, shift.brake, seconds);
  const wheel = motion.v / tireRadius(drive.road) / RAD;

  // Every part turns by what its own shaft did over the step.
  const dCrank = motion.engine * seconds;
  const dInput = motion.input !== null ? motion.input * seconds : dCrank * engaged;
  const dWheel = ((before + motion.v) / 2 / tireRadius(drive.road)) * seconds;
  const engine = drive.speeds(shift, controls);
  const behind = tied ? inGear : behindWheels(drive, shift, controls);
  const angles = { ...state.angles };
  for (const key of Object.keys(angles) as (keyof Angles)[]) {
    if (ENGINE_SIDE.has(key)) angles[key] += engine[key] * dCrank;
    else if (tied || INPUT_SIDE.has(key)) angles[key] += inGear[key] * dInput;
    else if (behind) angles[key] += (behind[key] / behind.rearCarrier) * dWheel;
    else if (key === 'rearCarrier') angles[key] += dWheel;
  }

  // The speed control takes the speed it is set at, then works its servo round it.
  const set = controls.cruise && controls.power === 'run' && drive.speedControl === true;
  const mph = Math.abs(roadMph(drive.road, wheel));
  const held = set ? (state.held ?? mph) : null;
  const servo =
    held === null ? 0 : state.held === null ? shift.throttle : pulling(drive, shift) ? Math.min(Math.max(state.servo + SERVO.reset * (held - mph) * seconds, 0), 1) : state.servo;

  return {
    crank: state.crank + dCrank,
    angles,
    shift,
    rpm: motion.rpm,
    wheel,
    cranked,
    gasHeld: controls.gas > 0 ? state.gasHeld + seconds : 0,
    clock: state.clock + seconds,
    held,
    servo,
    faults: controls.faults,
  };
}

/** Something is moving, or about to. */
export function moving(drive: Drivetrain, state: DriveState, controls: Controls): boolean {
  if (!settled(drive, state, controls)) return true;
  if (controls.paused) return false;
  if (state.wheel !== 0) return true;
  if (controls.faults.has('no_crank') && state.rpm === 0) return false;
  return state.rpm > 0 || (controls.power === 'run' && !keyHasReturned(state, controls));
}

/** Crank radians per second at an engine speed. */
export const crankRate = (rpm: number) => (rpm * TAU) / 60;

// ---------------------------------------------------------------------------- engine

/** The engine's moving geometry, inches: what is published, and for the rest the model's own drawing values, so that the motion matches the parts as drawn. */
export interface EngineGeometry {
  firingOrder: readonly Cylinder[];
  /** Lean of a cylinder's bore from upright, radians, positive toward the engine's left. */
  bank: (cylinder: Cylinder) => number;
  throw: number;
  rod: number;
  camLift: Record<ValveKind, number>;
  halfDuration: Record<ValveKind, number>; // cam degrees each side of the lobe centre
  lobeCentre: Record<ValveKind, number>; // crank degrees after firing TDC
  rockerRatio: number;
}

const mod = (value: number, m: number) => ((value % m) + m) % m;

/** Crank degrees since this cylinder's own firing TDC, 0 to 720. */
export function sinceFiring(engine: EngineGeometry, cylinder: Cylinder, crank: number): number {
  const { firingOrder } = engine;
  return mod((-720 / firingOrder.length) * firingOrder.indexOf(cylinder) + crank / DEG, 720);
}

export function strokeAt(since: number): Stroke {
  if (since < 180) return 'Power';
  if (since < 360) return 'Exhaust';
  if (since < 540) return 'Intake';
  return 'Compression';
}

/** The crankpin from the crank centre (x toward the engine's left, y up), inches. A piston is at the top when its pin is in line with its bore. */
export function crankpin(engine: EngineGeometry, cylinder: Cylinder, crank: number): [number, number] {
  const a = engine.bank(cylinder) + sinceFiring(engine, cylinder, crank) * DEG;
  return [engine.throw * Math.sin(a), engine.throw * Math.cos(a)];
}

/** Piston pin's distance from the crank centre along its bore: y = r cos θ + √(L² − (r sin θ)²). */
export function pinHeight(engine: EngineGeometry, cylinder: Cylinder, crank: number): number {
  const a = sinceFiring(engine, cylinder, crank) * DEG;
  return engine.throw * Math.cos(a) + Math.sqrt(engine.rod ** 2 - (engine.throw * Math.sin(a)) ** 2);
}

/** Connecting rod's lean from its bore, radians: positive leans the big end toward the engine's left. */
export function rodLean(engine: EngineGeometry, cylinder: Cylinder, crank: number): number {
  return Math.asin((engine.throw * Math.sin(sinceFiring(engine, cylinder, crank) * DEG)) / engine.rod);
}

/** Tappet (and pushrod) lift off the cam's base circle, inches. */
export function tappetLift(engine: EngineGeometry, kind: ValveKind, cylinder: Cylinder, crank: number): number {
  let phase = (engine.lobeCentre[kind] - sinceFiring(engine, cylinder, crank)) / 2;
  while (phase > 180) phase -= 360;
  while (phase < -180) phase += 360;
  if (Math.abs(phase) >= engine.halfDuration[kind]) return 0;
  return engine.camLift[kind] * Math.cos((Math.PI / 2) * (phase / engine.halfDuration[kind])) ** 2;
}

export function valveLift(engine: EngineGeometry, kind: ValveKind, cylinder: Cylinder, crank: number): number {
  return tappetLift(engine, kind, cylinder, crank) * engine.rockerRatio;
}

/** The cylinder that fired most recently: it is on its power stroke. */
export function firing(engine: EngineGeometry, crank: number): Cylinder {
  let best: Cylinder = 1;
  let least = Infinity;
  for (const cylinder of engine.firingOrder) {
    const since = sinceFiring(engine, cylinder, crank);
    if (since < least) {
      least = since;
      best = cylinder;
    }
  }
  return best;
}

/**
 * Rotor angle in degrees, in the way the distributor turns, from the No. 1 tower (the cap's towers
 * follow the firing order that way round); and the tower it points at.
 */
export function rotor(engine: EngineGeometry, crank: number): { degrees: number; tower: Cylinder } {
  const n = engine.firingOrder.length;
  const degrees = mod(crank / DEG / 2, 360);
  return { degrees, tower: engine.firingOrder[Math.round((degrees * n) / 360) % n] ?? 1 };
}

/** Glow of the power-stroke flash in one cylinder, 0..1: bright at the spark, gone 90° later. */
export function flash(engine: EngineGeometry, cylinder: Cylinder, crank: number): number {
  const since = sinceFiring(engine, cylinder, crank);
  return since < 90 ? (1 - since / 90) ** 2 : 0;
}

// ---------------------------------------------------------------------------- read-out

export interface Telemetry {
  /** Engine speed, whole rpm. */
  rpm: number;
  firing: Cylinder;
  /** What No. 1 is doing. */
  stroke: Stroke;
  /** Distributor rotor past the No. 1 tower, whole degrees. */
  rotor: number;
  /** The engine runs on its own. */
  running: boolean;
  gear: Gear;
  range: Range;
  clutchDown: boolean;
  driveshaftRpm: number;
  rearWheelRpm: number;
  frontWheelRpm: number;
  /** Road speed, mph, positive forward. */
  mph: number;
}

export function telemetry(drive: Drivetrain, state: DriveState, controls: Controls): Telemetry {
  const rpm = controls.paused ? 0 : state.rpm;
  const wheel = controls.paused ? 0 : state.wheel;
  const k = behindWheels(drive, state.shift, controls);
  const perWheel = (key: keyof Speeds) => (k ? (wheel * k[key]) / k.rearCarrier : 0);
  return {
    rpm: Math.round(rpm),
    firing: firing(drive.engine, state.crank),
    stroke: strokeAt(sinceFiring(drive.engine, 1, state.crank)),
    rotor: Math.round(rotor(drive.engine, state.crank).degrees) % 360,
    running: engineFiring(state, controls),
    gear: engagedGear(drive.travel, state.shift),
    range: engagedRange(state.shift),
    clutchDown: state.shift.clutch > 0.4,
    driveshaftRpm: perWheel('tcRear'),
    rearWheelRpm: wheel,
    frontWheelRpm: perWheel('frontWheel'),
    mph: roadMph(drive.road, wheel),
  };
}
