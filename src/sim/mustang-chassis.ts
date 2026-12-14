/**
 * The 1969 Mustang's pedal linkages that the chassis section draws: the brake push rod and the speed control's
 * dump valve, the clutch's upper rod, equalizer bar and release rod, the speed control's crank, bellows and rod,
 * and the two ends of the throttle cable. Pure: no three.js, no React.
 *
 * Inches, in the car's frame as the app has it: +x the car's left, +y up, +z forward, the origin on the ground
 * under the middle of the front wheels. Points are the reference's drawing values, given there as X, Y to the
 * rear, Z up: docs/vehicles/1969_ford_mustang_gt/80-chassis.md (`brakes.layout`, `clutch.layout`,
 * `cruise.layout`), 75-interior.md (the pedals), 40-transmission.md (the clutch fork) and
 * 20-induction-ignition.md (the throttle lever). Rows with more than one number are copied here.
 *
 * The pedals, the fork and the throttle lever are other models'; they move as their own rigs move them
 * (each pedal turns about its pivot in proportion to its control, the fork about its pivot, the throttle shaft
 * by the plate travel), and the rods here are fitted between those ends.
 */

import { mustangCarburetor } from './mustang-carburetor.ts';
import { DEG } from './powertrain.ts';

export type Vec = readonly [number, number, number];

const point = (x: number, rear: number, up: number): Vec => [x, up, -rear];
const plus = (a: Vec, b: Vec): Vec => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
const minus = (a: Vec, b: Vec): Vec => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const scale = (a: Vec, k: number): Vec => [a[0] * k, a[1] * k, a[2] * k];
const dot = (a: Vec, b: Vec) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const length = (a: Vec) => Math.hypot(a[0], a[1], a[2]);
export const distance = (a: Vec, b: Vec) => length(minus(a, b));
const unit = (a: Vec): Vec => scale(a, 1 / length(a));
const clamp = (x: number, lo = 0, hi = 1) => Math.min(Math.max(x, lo), hi);

/** `p` turned about the line along +x through `pivot`, right-handed. */
export function turnX(p: Vec, pivot: Vec, angle: number): Vec {
  const c = Math.cos(angle);
  const s = Math.sin(angle);
  const y = p[1] - pivot[1];
  const z = p[2] - pivot[2];
  return [p[0], pivot[1] + y * c - z * s, pivot[2] + y * s + z * c];
}

/** `p` turned about the line along the unit `axis` through `pivot`, right-handed. */
export function turnAbout(p: Vec, pivot: Vec, axis: Vec, angle: number): Vec {
  const v = minus(p, pivot);
  const c = Math.cos(angle);
  const s = Math.sin(angle);
  const k = axis;
  const d = dot(v, k) * (1 - c);
  return plus(pivot, [
    v[0] * c + (k[1] * v[2] - k[2] * v[1]) * s + k[0] * d,
    v[1] * c + (k[2] * v[0] - k[0] * v[2]) * s + k[1] * d,
    v[2] * c + (k[0] * v[1] - k[1] * v[0]) * s + k[2] * d,
  ]);
}

export interface MustangChassis {
  /** Brake pedal: pivot, the push rod's pin, full swing (radians, negative); the rod's other end, in the booster. */
  brakePivot: Vec;
  brakePin: Vec;
  brakeSwing: number;
  pushRodEnd: Vec;
  /** Where the brake arm's back meets the dump valve's plunger, any gap there at rest, and the plunger's stroke. */
  dumpTouch: Vec;
  dumpGap: number;
  dumpStroke: number;
  /** Clutch pedal: pivot, the upper rod's pin, full swing. */
  clutchPivot: Vec;
  clutchPin: Vec;
  clutchSwing: number;
  /** Equalizer bar: a point on its axis (along x), the long arm's hole, the short arm's hole and the swivel in it. */
  barAxis: Vec;
  armTop: Vec;
  armHole: Vec;
  swivel: Vec;
  /** The release rod's two nuts, behind the swivel along the rod: where each one's face is, inches from the swivel. */
  nuts: readonly [number, number];
  /** The clutch fork's outer end, its pivot and axis (the transmission is tipped with the engine), and its full swing. */
  forkTip: Vec;
  forkPivot: Vec;
  forkAxis: Vec;
  forkSwing: number;
  /** Return springs: the bar's (firewall end, arm end) and the fork's (equalizer end, fork end). */
  barSpring: readonly [Vec, Vec];
  forkSpring: readonly [Vec, Vec];
  /** Speed control: the crank's axis, its driven arm's end (over the bellows) and its loop (in front of the gas pedal's arm). */
  crankAxis: Vec;
  crankDriven: Vec;
  crankLoop: Vec;
  crankSwing: number;
  /** The bellows' base, its height relaxed, and its rod's lower end (on the bellows' top plate). */
  bellowsBase: Vec;
  bellowsTall: number;
  servoRodLow: Vec;
  /** Gas pedal: pivot, the top of its arm where the throttle cable hooks on, full swing. */
  gasPivot: Vec;
  gasArm: Vec;
  gasSwing: number;
  /** Throttle cable: the housing's end in the car and at the carburetor; the stud on the throttle lever, the throttle shaft. */
  cableCabin: Vec;
  cableCarb: Vec;
  throttleStud: Vec;
  throttleShaft: Vec;
  plateTravel: number;
}

export function mustangChassis(dim: (id: string) => number): MustangChassis {
  // The transmission's frame in the car's: its origin is the engine's (rear face of the block, on the crank's
  // center line) moved back by the engine's rear plate, and both are tipped down toward the rear.
  const tilt = dim('car.layout.powertrain_angle') * DEG;
  const plate = dim('car.layout.engine_plate');
  const trans = (x: number, rear: number, up: number): Vec =>
    point(
      x,
      dim('car.layout.engine_setback') + plate * Math.cos(tilt) + rear * Math.cos(tilt) + up * Math.sin(tilt),
      dim('car.layout.crank_height') - plate * Math.sin(tilt) - rear * Math.sin(tilt) + up * Math.cos(tilt),
    );
  const hole = point(8.97, 10.69, 15.13);
  const top = point(16.4, 12.72, 22.39);
  const tip = point(10.0, 16.4, 14.5);
  // The carburetor sits level: its frame is the car's moved. The stud is 3.2, -1.07, 1.50 there and 3.2, 1.5, 30.4 here.
  const carb = mustangCarburetor(dim);
  const stud = point(3.2, 1.5, 30.4);
  const shaft = point(3.2, 1.5 + (carb.primary[0] + 1.07), 30.4 + (carb.primary[1] - 1.5));
  return {
    brakePivot: point(12.0, 23.8, 26.4),
    brakePin: point(12.3, 24.9, 23.6),
    brakeSwing: dim('cabin.layout.brake_swing') * DEG,
    pushRodEnd: point(12.8, 18.2, 25.2),
    dumpTouch: point(11.85, 25.0, 24.6),
    dumpGap: 0,
    dumpStroke: 0.35,
    clutchPivot: point(16.5, 24.5, 27.5),
    clutchPin: point(16.8, 25.4, 24.3),
    clutchSwing: dim('cabin.layout.clutch_swing') * DEG,
    barAxis: point(11.2, 10.1, 18.5),
    armTop: top,
    armHole: hole,
    swivel: plus(hole, [-0.35, 0, 0]),
    nuts: [0.46, 0.67],
    forkTip: tip,
    forkPivot: trans(dim('trans.layout.fork_pivot_x'), dim('trans.layout.fork_pivot_y'), 0),
    forkAxis: [0, Math.cos(tilt), -Math.sin(tilt)],
    forkSwing: dim('trans.layout.fork_swing') * DEG,
    barSpring: [point(15.9, 18.1, 22.3), plus(top, [0, -0.75, -0.25])],
    forkSpring: [plus(hole, [0.06, -0.85, -0.15]), plus(tip, [-0.35, -0.35, 0.2])],
    crankAxis: point(3.2, 19.9, 26.4),
    crankDriven: point(3.2, 21.6, 26.4),
    crankLoop: point(7.5, 19.9, 28.0),
    crankSwing: dim('cruise.layout.crank_swing') * DEG,
    bellowsBase: point(3.2, 21.6, 20.5),
    bellowsTall: 4.5,
    servoRodLow: point(3.2, 21.6, 25.02),
    gasPivot: point(7.0, 20.5, 20.5),
    gasArm: point(7.0, 20.2, 28.5),
    gasSwing: dim('cabin.layout.gas_swing') * DEG,
    cableCabin: point(7.0, 18.9, 28.55),
    cableCarb: point(3.5, 4.6, 30.25),
    throttleStud: stud,
    throttleShaft: shaft,
    plateTravel: dim('eng.carb.layout.plate_travel') * DEG,
  };
}

/** A rod or spring as it stands: where its reference point is, and the line along it (not normalized). */
export interface Line {
  at: Vec;
  line: Vec;
}

export interface ChassisPose {
  brake: number;
  /** Push rod: at its pedal pin, the line toward the booster. */
  pushRod: Line;
  /** Dump valve plunger, out of the valve (forward) after the brake arm, inches. */
  plunger: number;
  clutch: number;
  /** Equalizer bar's turn about +x, radians: top forward. */
  bar: number;
  /** Upper rod: at the long arm's hole, the line to the pedal pin. */
  upperRod: Line;
  fork: number;
  /** Release rod: at the fork's end, the line back from the swivel to it. */
  lowerRod: Line;
  /** Swivel in the short arm, and the rod's nuts behind it. */
  swivel: Vec;
  hole: Vec;
  nuts: readonly [Vec, Vec];
  /** Springs: their fixed or near end, and the line to the other end. */
  barSpring: Line;
  forkSpring: Line;
  /** Speed control crank's turn about +x, radians (negative pulls), and the bellows' height over its height relaxed. */
  crank: number;
  servoRod: Line;
  bellows: number;
  /** Gas pedal and throttle lever turns, radians. */
  gas: number;
  throttle: number;
  /** Throttle cable's ends: from the housing's end to the eye, and how much longer that is than drawn, inches. */
  pedalCore: Line & { slide: number };
  carbCore: Line & { slide: number };
}

export interface ChassisControls {
  clutch: number;
  brake: number;
  throttle: number;
  /** The speed control's servo: 0 at rest .. 1 holding; and the throttle it holds, 0..1. */
  cruise: number;
  servo?: number;
}

/** The equalizer's turn that keeps the upper rod's length with the pedal pin at `pin`. */
function barTurn(G: MustangChassis, pin: Vec, rod: number): number {
  let lo = -0.3;
  let hi = 1.2;
  for (let i = 0; i < 48; i++) {
    const mid = (lo + hi) / 2;
    if (distance(pin, turnX(G.armTop, G.barAxis, mid)) > rod) hi = mid;
    else lo = mid;
  }
  return (lo + hi) / 2;
}

/** How far the gas pedal's arm has gone back at the height of the crank's loop, inches. */
function armBack(G: MustangChassis, gas: number): number {
  const at: Vec = [G.gasArm[0], G.crankLoop[1], G.gasArm[2]];
  return -(turnX(at, G.gasPivot, gas)[2] - at[2]);
}

export function chassisPose(G: MustangChassis, c: ChassisControls): ChassisPose {
  // Brake: the rod's pedal end goes with the pin, its other end slides along the booster's axis.
  const brake = clamp(c.brake) * G.brakeSwing;
  const pin = turnX(G.brakePin, G.brakePivot, brake);
  const along = unit(minus(G.pushRodEnd, G.brakePin));
  const pushLength = distance(G.pushRodEnd, G.brakePin);
  const w = minus(G.pushRodEnd, pin);
  const wu = dot(w, along);
  const slide = -wu + Math.sqrt(Math.max(wu * wu - dot(w, w) + pushLength * pushLength, 0));
  const end = plus(G.pushRodEnd, scale(along, slide));
  const touch = turnX(G.dumpTouch, G.brakePivot, brake);
  const plunger = clamp(touch[2] - G.dumpTouch[2] - G.dumpGap, 0, G.dumpStroke);

  // Clutch: the pedal pin drives the long arm through the upper rod; the short arm's swivel carries the release
  // rod, whose end sits in the fork. The fork goes as the transmission's rig turns it.
  const clutch = clamp(c.clutch) * G.clutchSwing;
  const clutchPin = turnX(G.clutchPin, G.clutchPivot, clutch);
  const bar = barTurn(G, clutchPin, distance(G.clutchPin, G.armTop));
  const top = turnX(G.armTop, G.barAxis, bar);
  const fork = clamp(c.clutch) * G.forkSwing;
  const tip = turnAbout(G.forkTip, G.forkPivot, G.forkAxis, fork);
  const swivel = turnX(G.swivel, G.barAxis, bar);
  const hole = turnX(G.armHole, G.barAxis, bar);
  const rod = unit(minus(tip, swivel));
  const nuts: readonly [Vec, Vec] = [plus(swivel, scale(rod, G.nuts[0])), plus(swivel, scale(rod, G.nuts[1]))];
  const springEnd = turnX(G.barSpring[1], G.barAxis, bar);
  const near = turnX(G.forkSpring[0], G.barAxis, bar);
  const far = turnAbout(G.forkSpring[1], G.forkPivot, G.forkAxis, fork);

  // Speed control: the bellows pulls the crank, whose loop pushes the gas pedal's arm back; the driver can press
  // the pedal further, away from the loop. The crank cannot go past its stop.
  const gas = clamp(c.throttle) * G.gasSwing;
  const held = clamp(c.cruise) * armBack(G, clamp(c.servo ?? 0) * G.gasSwing);
  const loopTravel = Math.min(held, armBack(G, gas));
  const reach = G.crankLoop[1] - G.crankAxis[1];
  const crank = Math.max(-Math.asin(clamp(loopTravel / reach)), G.crankSwing);
  const eye = turnX(G.crankDriven, G.crankAxis, crank);
  const rodLength = distance(G.crankDriven, G.servoRodLow);
  const off = Math.hypot(eye[0] - G.servoRodLow[0], eye[2] - G.servoRodLow[2]);
  const low: Vec = [G.servoRodLow[0], eye[1] - Math.sqrt(Math.max(rodLength * rodLength - off * off, 0)), G.servoRodLow[2]];
  const bellows = (G.bellowsTall - (G.servoRodLow[1] - low[1])) / G.bellowsTall;

  // Throttle cable: each eye goes with its lever; the wire runs from the housing's end to it.
  const throttle = -clamp(c.throttle) * G.plateTravel;
  const arm = turnX(G.gasArm, G.gasPivot, gas);
  const stud = turnX(G.throttleStud, G.throttleShaft, throttle);
  const core = (from: Vec, drawn: Vec, now: Vec) => ({ at: from, line: minus(now, from), slide: distance(now, from) - distance(drawn, from) });

  return {
    brake,
    pushRod: { at: pin, line: minus(end, pin) },
    plunger,
    clutch,
    bar,
    upperRod: { at: top, line: minus(clutchPin, top) },
    fork,
    lowerRod: { at: tip, line: minus(tip, swivel) },
    swivel,
    hole,
    nuts,
    barSpring: { at: G.barSpring[0], line: minus(springEnd, G.barSpring[0]) },
    forkSpring: { at: near, line: minus(far, near) },
    crank,
    servoRod: { at: eye, line: minus(low, eye) },
    bellows,
    gas,
    throttle,
    pedalCore: core(G.cableCabin, G.gasArm, arm),
    carbCore: core(G.cableCarb, G.throttleStud, stud),
  };
}
