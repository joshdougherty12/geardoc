/**
 * The 1969 Mustang's Autolite 4300 four-barrel: its throttle linkage, accelerator pump, air valves and dashpot; and,
 * on the same engine, the distributor's breaker points and vacuum advance and the fuel pump's arm. Pure: no three.js.
 *
 * Inches and degrees. The carburetor's frame is the reference's (docs/vehicles/1969_ford_mustang_gt/20-induction-ignition.md):
 * x to the car's left, y rearward, z up from the throttle body's base. A turn about +x is positive when it carries +y
 * toward +z; a turn about +y is positive when it carries +z toward +x (right-handed).
 *
 * The distributor's frame: z up its axis, x toward the car's left, y rearward; angles counterclockwise seen from above.
 * Its shaft turns that way at half crank speed. The fuel pump's arm swings in the engine's end view (x, z) about a
 * fore-and-aft pin.
 */

import { DEG } from './powertrain.ts';

export type YZ = readonly [number, number];
export type Vec = readonly [number, number, number];

/** What the linkage is drawn with: points closed, at rest. */
export interface Carburetor {
  /** Primary and secondary throttle shafts' axes. */
  primary: YZ;
  secondary: YZ;
  /** Primary plates' travel, and how far they go before the secondaries start. */
  travel: number;
  start: number;
  /** Rod pins: on the pickup lever (loose on the primary shaft) and on the secondary shaft's lever. */
  pickupPin: Vec;
  secondaryPin: Vec;
  /** Pump lever's fore-and-aft pin; the pump rod's upper pin on that lever and its lower pin on the throttle lever. */
  pumpPivot: Vec;
  pumpRodTop: Vec;
  pumpRodLow: Vec;
  /** Where the pump lever's inner end meets the piston's stem, and the bowl vent valve's arm under it: x. */
  pistonX: number;
  ventX: number;
  /** How far the vent valve can go down before it seats. */
  ventSeat: number;
  /** Air valve shaft, its lever's pin, and the damper lever's pivot and two pins. */
  airShaft: YZ;
  airPin: YZ;
  damperPivot: YZ;
  damperRear: YZ;
  damperFront: YZ;
  /** Air valves wide open. */
  airOpen: number;
  /** Dashpot: middle of the can, its plunger's lean (rearward and up), the throttle lever's tab it bears on (y), its stroke. */
  dashpot: Vec;
  dashpotLean: number;
  dashpotTab: number;
  dashpotStroke: number;
}

/** From the reference's rows (eng.carb.layout.*); `dim` gives the ones that are single numbers. */
export function mustangCarburetor(dim: (id: string) => number): Carburetor {
  const row = (name: string) => dim(`eng.carb.layout.${name}`);
  return {
    primary: [-0.8, 0.28],
    secondary: [0.95, 0.28],
    travel: row('plate_travel'),
    start: row('secondary_start'),
    pickupPin: [2.3, 0.11, 1.25],
    secondaryPin: [2.3, 0.57, 0.19],
    pumpPivot: [1.3, -3.1, 3.13],
    pumpRodTop: [2.75, -1.3, 2.93],
    pumpRodLow: [2.84, -1.15, 0.28],
    pistonX: 0.4,
    ventX: 0.86,
    ventSeat: 0.07,
    airShaft: [1.38, 2.68],
    airPin: [1.33, 3.04],
    damperPivot: [0.29, 4.05],
    damperRear: [1.07, 3.78],
    damperFront: [-0.6, 4.33],
    airOpen: 70,
    dashpot: [3.05, -2.24, 1.77],
    dashpotLean: 14,
    dashpotTab: -1.3,
    dashpotStroke: 0.15,
  };
}

const clamp = (x: number, lo = 0, hi = 1) => Math.min(Math.max(x, lo), hi);
const smooth = (x: number, a: number, b: number) => {
  const t = clamp((x - a) / (b - a));
  return t * t * (3 - 2 * t);
};
/** Degrees into (-180, 180]. */
const wrap = (deg: number) => deg - 360 * Math.ceil((deg - 180) / 360);

/** Turns (a, b) about centre (ca, cb) by `deg`, carrying +a toward +b. */
export function turn2([a, b]: YZ, [ca, cb]: YZ, deg: number): YZ {
  const c = Math.cos(deg * DEG);
  const s = Math.sin(deg * DEG);
  const da = a - ca;
  const db = b - cb;
  return [ca + da * c - db * s, cb + da * s + db * c];
}

/**
 * A lever on `centre`, its pin drawn at `drawn`, linked by a rod of length `rod` to a point drawn at `from` that has
 * moved to `to`: how far the lever has turned (carrying +a toward +b). Of the two ways the rod can meet the lever's
 * circle, it keeps the one it is drawn in.
 */
export function follow(centre: YZ, drawn: YZ, from: YZ, to: YZ, rod: number): number {
  const r = Math.hypot(drawn[0] - centre[0], drawn[1] - centre[1]);
  const rest = Math.atan2(drawn[1] - centre[1], drawn[0] - centre[0]) / DEG;
  const bearing = (p: YZ) => Math.atan2(p[1] - centre[1], p[0] - centre[0]) / DEG;
  const spread = (p: YZ) => {
    const d = Math.hypot(p[0] - centre[0], p[1] - centre[1]);
    return Math.acos(clamp((r * r + d * d - rod * rod) / (2 * r * d), -1, 1)) / DEG;
  };
  const side = wrap(rest - bearing(from)) < 0 ? -1 : 1;
  return wrap(bearing(to) + side * spread(to) - rest);
}

const yz = (p: Vec): YZ => [p[1], p[2]];
const dist2 = (a: YZ, b: YZ) => Math.hypot(a[0] - b[0], a[1] - b[1]);

export interface CarburetorPose {
  /** Turns about +x, degrees: the primary shaft (negative opens), the pickup lever, the secondary shaft (positive opens). */
  primary: number;
  pickup: number;
  secondary: number;
  /** Secondaries' share of their full opening. */
  secondaryOpen: number;
  /** The rod's pins where they now are: pickup, secondary (y, z). */
  pickupPin: YZ;
  secondaryPin: YZ;
  /** Pump lever's turn about +y, degrees (negative lifts its outer end); the rod's pins (x, y, z); the piston's and vent valve's drop (negative down). */
  pumpLever: number;
  pumpRodTop: Vec;
  pumpRodLow: Vec;
  piston: number;
  vent: number;
  /** Air valves' turn about +x (positive opens, the front edge going down), the damper lever's, its link's two pins and the damper piston's rise. */
  airValve: number;
  damper: number;
  airPin: YZ;
  damperRear: YZ;
  dampingPiston: number;
  /** How far the dashpot's plunger has come out along its axis. */
  plunger: number;
}

/** The air valves start to lift at about 2500 rpm and are full open by about 4500, rpm (the reference's "How each one goes"; speeds U). */
export const AIR_VALVE_RPM = [2500, 4500] as const;

/** How far the air drawn through the secondaries lifts the air valves at an engine speed, 0..1. */
export const airDraw = (rpm: number) => clamp((rpm - AIR_VALVE_RPM[0]) / (AIR_VALVE_RPM[1] - AIR_VALVE_RPM[0]));

/** The linkage for a throttle opening (0 closed, 1 wide open); the air valves lift only as far as the air drawn through the secondaries lifts them (`draw`, 0..1). */
export function carburetorPose(G: Carburetor, throttle: number, draw: number): CarburetorPose {
  const primary = -G.travel * clamp(throttle);
  const pickup = Math.min(0, primary + G.start);
  const pickupPin = turn2(yz(G.pickupPin), G.primary, pickup);
  const secondaryRod = dist2(yz(G.pickupPin), yz(G.secondaryPin));
  const secondary = Math.max(0, follow(G.secondary, yz(G.secondaryPin), yz(G.pickupPin), pickupPin, secondaryRod));
  const full = Math.max(0, follow(G.secondary, yz(G.secondaryPin), yz(G.pickupPin), turn2(yz(G.pickupPin), G.primary, G.start - G.travel), secondaryRod));
  const secondaryOpen = full > 0 ? clamp(secondary / full) : 0;
  const secondaryPin = turn2(yz(G.secondaryPin), G.secondary, secondary);

  // Accelerator pump: the throttle lever's pin lifts the rod, the rod lifts the lever's outer end, its inner end pushes the piston down.
  const [lowY, lowZ] = turn2(yz(G.pumpRodLow), G.primary, primary);
  const pumpRodLow: Vec = [G.pumpRodLow[0], lowY, lowZ];
  const rod = Math.hypot(G.pumpRodTop[0] - G.pumpRodLow[0], G.pumpRodTop[1] - G.pumpRodLow[1], G.pumpRodTop[2] - G.pumpRodLow[2]);
  const across = G.pumpRodTop[1] - lowY;
  const inPlane = Math.sqrt(Math.max(rod * rod - across * across, 0));
  const pivot: YZ = [G.pumpPivot[0], G.pumpPivot[2]];
  // In the lever's plane (x, z) a turn about +y carries +z toward +x, which is minus the (x → z) sense `follow` works in.
  const pumpLever = -follow(pivot, [G.pumpRodTop[0], G.pumpRodTop[2]], [G.pumpRodLow[0], G.pumpRodLow[2]], [G.pumpRodLow[0], lowZ], inPlane);
  const [topX, topZ] = turn2([G.pumpRodTop[0], G.pumpRodTop[2]], pivot, -pumpLever);
  const pumpRodTop: Vec = [topX, G.pumpRodTop[1], topZ];
  const sin = Math.sin(pumpLever * DEG);
  const piston = (G.pumpPivot[0] - G.pistonX) * sin;
  const vent = Math.max(-G.ventSeat, (G.pumpPivot[0] - G.ventX) * sin);

  // Air valves: opened by the air drawn through the secondaries, slowed by the damper piston on the lever's far end.
  const airValve = G.airOpen * secondaryOpen * clamp(draw);
  const airPin = turn2(G.airPin, G.airShaft, airValve);
  const link = dist2(G.damperRear, G.airPin);
  const damper = follow(G.damperPivot, G.damperRear, G.airPin, airPin, link);
  const damperRear = turn2(G.damperRear, G.damperPivot, damper);
  const dampingPiston = turn2(G.damperFront, G.damperPivot, damper)[1] - G.damperFront[1];

  return { primary, pickup, secondary, secondaryOpen, pickupPin, secondaryPin, pumpLever, pumpRodTop, pumpRodLow, piston, vent, airValve, damper, airPin, damperRear, dampingPiston, plunger: dashpotPlunger(G, primary) };
}

/** The plunger's direction, (y, z). */
export const dashpotAxis = (G: Carburetor): YZ => [Math.cos(G.dashpotLean * DEG), Math.sin(G.dashpotLean * DEG)];

/** The dashpot's plunger follows the throttle lever's tab as it swings back, until it reaches the end of its stroke. */
export function dashpotPlunger(G: Carburetor, primary: number): number {
  const [dy, dz] = dashpotAxis(G);
  const reach = (G.dashpotTab - G.dashpot[1]) / dy;
  const touch: YZ = [G.dashpotTab, G.dashpot[2] + reach * dz];
  const at = turn2(touch, G.primary, primary);
  const face = turn2([-1, 0], [0, 0], primary); // the tab's face, looking forward at the plunger
  const tip: YZ = [G.dashpot[1] + reach * dy, G.dashpot[2] + reach * dz];
  const along = (face[0] * (at[0] - tip[0]) + face[1] * (at[1] - tip[1])) / (face[0] * dy + face[1] * dz);
  return clamp(along, 0, G.dashpotStroke);
}

// ---------------------------------------------------------------------------- distributor

export interface Distributor {
  /** Where the rubbing block rides on the cam, degrees. */
  rub: number;
  /** Lobe's half width, cam degrees: what the dwell leaves of each 45°. */
  lobe: number;
  /** Cam's lift at the block; the breaker arm's pivot to its rubbing block. */
  lift: number;
  arm: number;
  /** The advance plate's travel, distributor degrees. */
  advance: number;
  /** The vacuum can's line, degrees; its diaphragm's end of the rod (distance out along that line); the hook on the plate (out along the line, and to its counterclockwise side). */
  canLine: number;
  canOut: number;
  hook: YZ;
}

export function mustangDistributor(dim: (id: string) => number): Distributor {
  return {
    rub: 150,
    lobe: (45 - dim('eng.ign.spec.dwell')) / 2,
    lift: 0.011,
    arm: 0.75,
    advance: dim('eng.ign.spec.vacuum') / 2,
    canLine: 280,
    canOut: 3.2,
    hook: [1.0, 0.55],
  };
}

/**
 * Spark advance from vacuum, distributor degrees: none at idle (the port is above the closed plates), most at part
 * throttle, falling away toward wide open as the manifold's vacuum goes. The engine has to be drawing air.
 */
export function vacuumAdvance(D: Distributor, throttle: number, running: boolean): number {
  if (!running) return 0;
  return D.advance * 0.7 * smooth(throttle, 0.04, 0.2) * (1 - smooth(throttle, 0.55, 1));
}

/**
 * Centrifugal advance, crank degrees, at an engine speed: the middle of each published range
 * (`eng.ign.spec.centrifugal`: 0–4 at 1000 rpm, 12–16 at 1800, 14.6–19.4 at 3000, 17–22 at 4000),
 * none at the published idle, and no more past the last.
 */
const CENTRIFUGAL: readonly (readonly [number, number])[] = [
  [650, 0],
  [1000, 2],
  [1800, 14],
  [3000, 17],
  [4000, 19.5],
];
export function centrifugalAdvance(rpm: number): number {
  const first = CENTRIFUGAL[0];
  const last = CENTRIFUGAL[CENTRIFUGAL.length - 1];
  if (!first || !last || rpm <= first[0]) return 0;
  if (rpm >= last[0]) return last[1];
  for (let i = 1; i < CENTRIFUGAL.length; i++) {
    const [x1, y1] = CENTRIFUGAL[i] ?? last;
    const [x0, y0] = CENTRIFUGAL[i - 1] ?? first;
    if (rpm <= x1) return y0 + ((y1 - y0) * (rpm - x0)) / (x1 - x0);
  }
  return last[1];
}

/** How far the cam lifts the rubbing block, inches, with the shaft turned `shaft` degrees and the plate turned back `plate` degrees. */
export function camLift(D: Distributor, shaft: number, plate: number): number {
  // At rest a lobe's leading edge is just reaching the block: No. 1 fires.
  const off = ((((D.lobe - shaft - plate) % 45) + 67.5) % 45) - 22.5;
  const on = clamp(1 - Math.abs(off) / D.lobe);
  return D.lift * (0.5 - 0.5 * Math.cos(Math.PI * on));
}

/** The breaker arm's turn about its pivot, degrees (negative: clockwise seen from above, opening the points). */
export const breakerArm = (D: Distributor, shaft: number, plate: number) => -camLift(D, shaft, plate) / D.arm / DEG;

/** The vacuum advance rod as the plate turns back `plate` degrees: drawn into the can by `travel`, swung `turn` degrees about its diaphragm end. */
export function advanceRod(D: Distributor, plate: number): { travel: number; turn: number } {
  const [a, w] = D.hook;
  const rest: YZ = [a - D.canOut, w]; // from the diaphragm end to the hook, along the can's line and across it
  const length = Math.hypot(rest[0], rest[1]);
  const hook = turn2([a, w], [0, 0], -plate);
  const e: YZ = [hook[0] - D.canOut, hook[1]];
  const travel = e[0] + Math.sqrt(Math.max(e[0] * e[0] - (e[0] * e[0] + e[1] * e[1]) + length * length, 0));
  const now: YZ = [e[0] - travel, e[1]];
  const turn = wrap((Math.atan2(now[1], now[0]) - Math.atan2(rest[1], rest[0])) / DEG);
  return { travel, turn };
}

// ---------------------------------------------------------------------------- fuel pump

export interface FuelPump {
  /** Arm's pivot (x, z); the camshaft's height; the eccentric's throw, where its high side stands at rest (degrees from straight up toward +x), its radius. */
  pivot: YZ;
  camZ: number;
  throw: number;
  phase: number;
  radius: number;
  /** From the arm's center line to its top edge, which bears on the eccentric. */
  half: number;
}

export function mustangFuelPump(dim: (id: string) => number): FuelPump {
  return { pivot: [3.3, 3.75], camZ: dim('eng.layout.cam_centre_distance'), throw: dim('eng.layout.eccentric_throw'), phase: 160, radius: 0.95, half: 0.1 };
}

/** The arm's angle, degrees, its inner end up: its top edge kept against the eccentric. `cam` is the camshaft's turn, degrees, the engine's way. */
export function pumpArm(P: FuelPump, cam: number): number {
  const a = (P.phase + cam) * DEG;
  const ex = P.throw * Math.sin(a);
  const ez = P.camZ + P.throw * Math.cos(a);
  const dx = P.pivot[0] - ex;
  const dz = ez - P.pivot[1];
  return (Math.atan2(dz, dx) - Math.asin((P.radius + P.half) / Math.hypot(dx, dz))) / DEG;
}
