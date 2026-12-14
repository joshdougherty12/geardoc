/**
 * 1986 F-150 4x4: 300 inline six, NP435 four-speed, BorgWarner 1345 transfer case, Dana 44 and 8.8
 * axles. Pure, like src/sim/powertrain.ts.
 */

import {
  DEG,
  type DriveFault,
  type Drivetrain,
  engagedGear,
  engagedRange,
  type EngineGeometry,
  type Gear,
  near,
  type Shift,
  type Speeds,
  TAU,
  type ValveKind,
  zeroAngles,
} from '../powertrain.ts';
import { roadSpec } from '../road.ts';

/** The engine's, with the valve gear's own geometry. */
export interface F150Engine extends EngineGeometry {
  pushrodLean: number; // radians, inward from vertical
  valveArm: number;
}

export interface F150Drivetrain extends Drivetrain {
  engine: F150Engine;
  teeth: Teeth;
}

/**
 * NP435 ratios as printed (its reference; one Ford book prints first as 6.68, another and the brief
 * 6.69). Shown in the read-out. The motion itself comes from the published tooth counts, which give
 * 6.685, 3.339, 1.785, 1.00 and 8.256, so meshing teeth never drift apart.
 */
export const NP435_PRINTED: Record<Gear, number> = { R: 8.26, N: 0, '1': 6.69, '2': 3.34, '3': 1.79, '4': 1.0 };

/** BW1345 low range: VEHICLE_SPEC prints 2.74:1 (rated A). The Phase 6 brief says 2.72:1; the sourced figure is used. */
export const LOW_RANGE = 2.74;

/** NP435 tooth counts (VEHICLE_SPEC), and the ring and pinion teeth the axle models are drawn with. */
export interface Teeth {
  input: number;
  clusterDrive: number;
  clusterThird: number;
  clusterSecond: number;
  clusterFirst: number;
  third: number;
  second: number;
  first: number;
  idlerBig: number;
  idlerSmall: number;
  rearRing: number;
  rearPinion: number;
  frontRing: number;
  frontPinion: number;
}

export function teethFrom(dim: (id: string) => number): Teeth {
  return {
    input: dim('trans.input_teeth'),
    clusterDrive: dim('trans.cluster_teeth_drive'),
    clusterThird: dim('trans.cluster_teeth_third'),
    clusterSecond: dim('trans.cluster_teeth_second'),
    clusterFirst: dim('trans.cluster_teeth_first'),
    third: dim('trans.third_teeth'),
    second: dim('trans.second_teeth'),
    first: dim('trans.first_teeth'),
    idlerBig: dim('trans.idler_teeth'),
    idlerSmall: dim('trans.layout.idler_small_teeth'),
    rearRing: dim('raxle.layout.ring_teeth'),
    rearPinion: dim('raxle.layout.pinion_teeth'),
    frontRing: dim('faxle.layout.ring_teeth'),
    frontPinion: dim('faxle.layout.pinion_teeth'),
  };
}

/** Overall ratio of each gear from the tooth counts (input turns per output turn; reverse negative). */
export function gearRatio(teeth: Teeth, gear: Gear): number {
  const drive = teeth.clusterDrive / teeth.input;
  switch (gear) {
    case '1':
      return drive * (teeth.first / teeth.clusterFirst);
    case '2':
      return drive * (teeth.second / teeth.clusterSecond);
    case '3':
      return drive * (teeth.third / teeth.clusterThird);
    case '4':
      return 1;
    case 'R':
      // Cluster first gear → idler (large) → idler (small) → sliding gear.
      return -drive * (teeth.idlerBig / teeth.clusterFirst) * (teeth.first / teeth.idlerSmall);
    default:
      return Infinity;
  }
}

/**
 * Shift travel, inches. First gear's 1.00 in and the reverse idler's 0.95 in are the drivetrain
 * model's own (`slide_travel`, `idler_travel`); the others are drawing estimates sized to the gaps
 * in the model.
 */
export const TRAVEL = {
  first: -1.0,
  second: 0.3,
  third: -0.25,
  fourth: 0.25,
  reverse: 0.95,
  /** Where the shift lever's lower end sits across the gates: the model's `rail_x`. */
  gate: { '12': -1.25, '34': 0, R: 1.25 },
  rangeLow: 0.5,
  lockup: 0.4,
  releaseBearing: 0.3,
  throttleDegrees: 78, // plate drawn closed at 12° from square to the bore; wide open is 90°
  pumpStroke: 0.2,
};

/** Transfer case forks from the selector: the lockup collar goes in at 4H and stays; the reduction sleeve moves from 4H through N to 4L. */
export function tcForks(tc: number): { range: number; lockup: number } {
  return {
    lockup: Math.min(Math.max(tc, 0), 1) * TRAVEL.lockup,
    range: (Math.min(Math.max(tc - 1, 0), 2) / 2) * TRAVEL.rangeLow,
  };
}

function speeds(shift: Shift, teeth: Teeth, faults: ReadonlySet<DriveFault>): Speeds {
  const input = faults.has('clutch_drag') ? 1 : 1 - shift.clutch;
  const toCounter = teeth.input / teeth.clusterDrive;
  // The cluster turns the other way; every mainshaft gear it drives turns whether or not it is locked.
  const counter = -input * toCounter;
  const third = input * toCounter * (teeth.clusterThird / teeth.third);
  const second = input * toCounter * (teeth.clusterSecond / teeth.second);
  const gear = engagedGear(TRAVEL, shift);
  const idler = gear === 'R' ? input * toCounter * (teeth.clusterFirst / teeth.idlerBig) : 0;
  const output = gear === 'N' ? 0 : input / gearRatio(teeth, gear);

  const range = engagedRange(shift);
  const tcCarrier = output / LOW_RANGE;
  const tcSleeve = range === '4L' ? tcCarrier : output;
  const tcRear = range === '2H' || range === '4H' ? output : range === '4L' ? tcCarrier : 0;
  const tcFront = range === '4H' || range === '4L' ? tcRear : 0;
  const rearCarrier = tcRear * (teeth.rearPinion / teeth.rearRing);
  const frontCarrier = tcFront * (teeth.frontPinion / teeth.frontRing);
  // On stands nothing turns a front wheel unless its hub locks it to a driven axle shaft.
  const frontWheel = near(shift.hubs, 1) ? frontCarrier : 0;
  const frontWheelLeft = faults.has('hub_lh') ? 0 : frontWheel;
  return { ...zeroAngles(), input, counter, third, second, idler, output, tcCarrier, tcSleeve, tcRear, tcFront, rearCarrier, frontCarrier, frontWheel, frontWheelLeft };
}

/** The engine: stroke, rod, pushrod and camshaft position from the reference; lobes, pushrod lean, fulcrum and springs as the model draws them (blender/assets/engine/layout.py). */
function engineGeometry(dim: (id: string) => number): F150Engine {
  const camAngle = dim('eng.layout.cam_angle') * DEG;
  const camX = dim('eng.layout.cam_centre_distance') * Math.cos(camAngle);
  const camBase = 0.7;
  const tappetSeat = 1.55;
  const lean = 6.5 * DEG;
  const fulcrumX = 0.9;
  const valveX = -dim('eng.layout.valve_offset');
  const cupX = camX - Math.sin(lean) * (camBase + tappetSeat + dim('eng.pushrod_length'));
  const valveArm = fulcrumX - valveX;
  const pushrodArm = cupX - fulcrumX;
  return {
    throw: dim('eng.stroke') / 2,
    rod: dim('eng.rod_length'),
    firingOrder: [1, 5, 3, 6, 2, 4],
    bank: () => 0,
    camLift: { exhaust: 0.25, intake: 0.25 },
    halfDuration: { exhaust: 65, intake: 65 },
    lobeCentre: { exhaust: 250, intake: 470 },
    pushrodLean: lean,
    valveArm,
    rockerRatio: valveArm / pushrodArm,
  };
}

/** Valves, tappets, pushrods, rockers and springs are numbered 1 to 12 from the front, exhaust ahead of intake. */
export function valveAt(index: number): { kind: ValveKind; cylinder: number } {
  return { kind: index % 2 === 1 ? 'exhaust' : 'intake', cylinder: Math.ceil(index / 2) };
}

// ---------------------------------------------------------------------------- belt drive and carburetor

/** Pulley radii as the engine model draws them (layout.py). Ford does not publish them, so these speeds are estimates. */
export const PULLEY = { crank: 3.05, waterPump: 2.9, alternator: 1.25, powerSteering: 2.8, airPump: 1.35 };

export const beltRatio = {
  waterPump: PULLEY.crank / PULLEY.waterPump,
  alternator: PULLEY.crank / PULLEY.alternator,
  powerSteering: PULLEY.crank / PULLEY.powerSteering,
  airPump: PULLEY.crank / PULLEY.airPump,
};

/** Throttle plate opening (radians past its closed angle) and the accelerator pump's stroke (inches). */
export function carb(throttle: number): { plate: number; pump: number } {
  return { plate: throttle * TRAVEL.throttleDegrees * DEG, pump: throttle * TRAVEL.pumpStroke };
}

/** Four turns lock to lock; 17 turns of the wheel to one of the Pitman arm (the reference). */
const STEERING = { lock: 2 * TAU, ratio: 17 };

export function f150Drivetrain(dim: (id: string) => number): F150Drivetrain {
  const teeth = teethFrom(dim);
  return {
    engine: engineGeometry(dim),
    // Top gear and high range are direct, so the overall ratio is the rear axle's.
    road: roadSpec(dim, { idle: 'road.idle', top: teeth.rearRing / teeth.rearPinion }),
    pedalSeconds: 1 / 3,
    fourWheelDrive: true,
    airConditioning: false,
    steering: STEERING,
    travel: TRAVEL,
    speeds: (shift, { faults }) => speeds(shift, teeth, faults),
    printed: NP435_PRINTED,
    // An H with reverse to the right and down; which end is first is taken from the model's shift rails.
    pattern: [
      ['1', '2'],
      ['3', '4'],
      [null, 'R'],
    ],
    teeth,
  };
}
