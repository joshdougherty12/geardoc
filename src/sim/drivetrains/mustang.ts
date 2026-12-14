/**
 * 1969 Mustang GT: 351 Windsor, Toploader four-speed, 9-inch axle. Pure, like src/sim/powertrain.ts.
 */

import { roadSpec } from '../road.ts';
import { DEG, type Drivetrain, engagedGear, type EngineGeometry, type Gear, type Shift, type ShiftTravel, type Speeds, type ValveKind, zeroAngles } from '../powertrain.ts';

type Dim = (id: string) => number;

/** The 351W's valve gear is laid out in each bank's own frame (the reference's "Bank frame"); lengths in inches, angles in radians. */
export interface MustangEngine extends EngineGeometry {
  /** A tappet's and a pushrod's line, leaning from the bore's toward the valley. */
  pushrodLean: number;
  valveLean: number;
  /** Rocker pivot to valve tip. */
  valveArm: number;
}

/** Passenger side 1 to 4, driver's side 5 to 8, each from the front. */
export const bankOf = (cylinder: number): 'rh' | 'lh' => (cylinder <= 4 ? 'rh' : 'lh');

/** Valves and all that works them are numbered 1 to 8 from the front of each bank: intake first on the right, exhaust first on the left. */
export function valveAt(side: 'rh' | 'lh', index: number): { kind: ValveKind; cylinder: number } {
  return { kind: (index % 2 === 1) === (side === 'rh') ? 'intake' : 'exhaust', cylinder: Math.ceil(index / 2) + (side === 'lh' ? 4 : 0) };
}

export function engineGeometry(dim: Dim): MustangEngine {
  const halfBank = (dim('eng.bank_angle') / 2) * DEG;
  // Opening and closing are in crank degrees; a lobe's half is a quarter of the crank degrees it lasts.
  const half = (kind: ValveKind) => (dim(`eng.${kind}_closes`) - dim(`eng.${kind}_opens`)) / 4;
  return {
    throw: dim('eng.stroke') / 2,
    rod: dim('eng.rod_length'),
    firingOrder: [1, 3, 7, 2, 6, 5, 4, 8],
    bank: (cylinder) => (bankOf(cylinder) === 'rh' ? -halfBank : halfBank),
    camLift: { intake: dim('eng.intake_lobe_lift'), exhaust: dim('eng.exhaust_lobe_lift') },
    halfDuration: { intake: half('intake'), exhaust: half('exhaust') },
    lobeCentre: { intake: dim('eng.intake_lobe_center'), exhaust: dim('eng.exhaust_lobe_center') },
    rockerRatio: dim('eng.intake_valve_lift') / dim('eng.intake_lobe_lift'),
    pushrodLean: dim('eng.layout.pushrod_lean') * DEG,
    valveLean: dim('eng.layout.valve_angle') * DEG,
    valveArm: dim('eng.layout.rocker_valve_arm'),
  };
}

/** Close-ratio Toploader ratios as printed. The motion itself comes from the tooth counts. */
export const TOPLOADER_PRINTED: Record<Gear, number> = { R: 2.32, N: 0, '1': 2.32, '2': 1.69, '3': 1.29, '4': 1.0 };

/** How fast each of the gearbox's shafts turns for one turn of the input, positive the engine's way (the cluster turns the other). */
export interface GearSpeeds {
  cluster: number;
  first: number;
  second: number;
  third: number;
  idler: number;
  /** The output shaft, in each gear. */
  out: Readonly<Record<Gear, number>>;
}

export function gearSpeeds(dim: Dim): GearSpeeds {
  const cluster = dim('trans.input_teeth') / dim('trans.cluster_teeth_drive');
  const first = (cluster * dim('trans.cluster_teeth_first')) / dim('trans.first_teeth');
  const second = (cluster * dim('trans.cluster_teeth_second')) / dim('trans.second_teeth');
  const third = (cluster * dim('trans.cluster_teeth_third')) / dim('trans.third_teeth');
  // The idler runs off the cluster's first gear; its sliding gear turns with it, and for reverse meets the teeth round the 1-2 sleeve.
  const idler = (cluster * dim('trans.cluster_teeth_first')) / dim('trans.idler_teeth');
  const reverse = (idler * dim('trans.reverse_slider_teeth')) / dim('trans.sleeve_reverse_teeth');
  return { cluster, first, second, third, idler, out: { R: -reverse, N: 0, '1': first, '2': second, '3': third, '4': 1 } };
}

/**
 * Shift travel, inches: sleeves back for first and third, forward for second and fourth; the sliding
 * gear forward for reverse. The gates are the knob's, to the car's left: it rests between the two
 * forward gates, with reverse past first and second's.
 */
export function shiftTravel(dim: Dim): ShiftTravel {
  const sleeve = dim('trans.layout.sleeve_travel');
  const gate = dim('trans.layout.gate_spacing') / 2;
  return {
    first: -sleeve,
    second: sleeve,
    third: -sleeve,
    fourth: sleeve,
    reverse: dim('trans.layout.slider_travel'),
    gate: { N: 0, '12': gate, '34': -gate, R: gate + dim('trans.layout.gate_reverse') },
  };
}

export function mustangDrivetrain(dim: Dim): Drivetrain {
  const gears = gearSpeeds(dim);
  const travel = shiftTravel(dim);
  const axle = (teeth: '325' | '350') => dim(`raxle.pinion_teeth_${teeth}`) / dim(`raxle.ring_teeth_${teeth}`);
  const [axle325, axle350] = [axle('325'), axle('350')];
  const compressor = dim('eng.acc.crank_pulley.diameter') / dim('eng.acc.clutch_pulley.diameter');
  return {
    engine: engineGeometry(dim),
    // Top gear is direct, so its overall ratio is the standard 3.25 axle's.
    road: roadSpec(dim, { idle: 'eng.carb.spec.idle_speed', top: 1 / axle325 }),
    pedalSeconds: 1.2,
    speedControl: true,
    fourWheelDrive: false,
    airConditioning: true,
    steering: { lock: dim('steering.wheel_turn') * DEG, ratio: dim('steering.wheel_turn') / dim('steering.pitman_turn') },
    travel,
    speeds(shift: Shift, { faults, mods }): Speeds {
      const input = faults.has('clutch_drag') ? 1 : 1 - shift.clutch;
      const output = input * gears.out[engagedGear(travel, shift)];
      return {
        ...zeroAngles(),
        input,
        // All in mesh all the time: they turn whatever gear is in.
        counter: -input * gears.cluster,
        first: input * gears.first,
        second: input * gears.second,
        third: input * gears.third,
        idler: input * gears.idler,
        output,
        tcRear: output,
        rearCarrier: output * (mods.has('axle_350') ? axle350 : axle325),
        compressor: shift.ac * compressor,
      };
    },
    printed: TOPLOADER_PRINTED,
    pattern: [
      [null, 'R'],
      ['1', '2'],
      ['3', '4'],
    ],
    readout: true,
  };
}
