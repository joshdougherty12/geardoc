// How the 1969 Mustang's induction and ignition move: the Autolite 4300's throttle linkage, accelerator pump, air valves
// and dashpot; the distributor's shaft, breaker points and vacuum advance; the fuel pump's arm on the cam's eccentric.
// The choke is drawn open (a warm engine) and stays so. The centrifugal weights are drawn at rest; the cam and rotor run ahead of the shaft as they would swing out.

import { Quaternion, Vector3 } from 'three';
import {
  advanceRod,
  airDraw,
  breakerArm,
  carburetorPose,
  centrifugalAdvance,
  dashpotAxis,
  mustangCarburetor,
  mustangDistributor,
  mustangFuelPump,
  pumpArm,
  vacuumAdvance,
  type Vec,
  type YZ,
} from '../../../sim/mustang-carburetor';
import { DEG, type DriveState } from '../../../sim/powertrain';
import { dim } from '../../../state/powertrain';
import type { RigTools } from '../../motion';
import { IN, X, Z } from '../../pieces';

const C = mustangCarburetor(dim);
const D = mustangDistributor(dim);
const P = mustangFuelPump(dim);

/** The engine draws air through the carburetor. */
const running = (s: DriveState) => s.rpm > 0;

/** The linkage as it stands: worked out once for each throttle opening and air valve lift. */
let posedThrottle = NaN;
let posedDraw = NaN;
let pose = carburetorPose(C, 0, 0);
function poseOf(s: DriveState) {
  const draw = Math.round(airDraw(s.rpm) * 100) / 100;
  if (s.shift.throttle !== posedThrottle || draw !== posedDraw) {
    posedThrottle = s.shift.throttle;
    posedDraw = draw;
    pose = carburetorPose(C, posedThrottle, posedDraw);
  }
  return pose;
}

/** The carburetor sits level in the car: its frame is the engine's turned about x by the manifold pad's tilt. */
const PAD = dim('eng.intake.layout.pad_tilt') * DEG;
/** A carburetor-frame vector (x left, y rearward, z up), in the asset's frame (+x left, +y up, +z forward). */
function fromCarb(x: number, y: number, z: number, out = new Vector3()): Vector3 {
  const c = Math.cos(PAD);
  const s = Math.sin(PAD);
  return out.set(x, y * s + z * c, -(y * c - z * s));
}
/** How far a pin in the carburetor's (y, z) plane has moved from where it is drawn, in the asset's frame, metres. */
const moved = (now: YZ, drawn: YZ, out: Vector3) => fromCarb(0, now[0] - drawn[0], now[1] - drawn[1], out).multiplyScalar(IN);
/** Direction of a rod in the carburetor's (y, z) plane, radians: a turn about x adds to it. */
const bearing = (from: YZ, to: YZ) => Math.atan2(to[1] - from[1], to[0] - from[0]);

function carburetor({ at, add, spin, slide }: RigTools) {
  const carb = (name: string) => `eng.carb.${name}`;
  const pair = (name: string) => [carb(name), carb(`${name}.screw.01`), carb(`${name}.screw.02`)];

  // Primary shaft: the plates, the throttle lever (cable stud, the pump rod's pin, the dashpot's tab) and the fast idle lever.
  const primary = at(carb('throttle_shaft'));
  const onPrimary = [carb('throttle_shaft'), ...pair('throttle_plate_rh'), ...pair('throttle_plate_lh'), carb('idle_screw'), carb('fast_idle_lever'), carb('fast_idle_lever.nut.01'), carb('fast_idle_screw')];
  if (primary) spin(onPrimary, X, primary, (s) => poseOf(s).primary * DEG);
  // From three-quarters on, the throttle lever picks up the loose lever, whose rod opens the secondaries.
  const pickup = at(carb('secondary_lever'));
  if (pickup) spin([carb('secondary_lever')], X, pickup, (s) => poseOf(s).pickup * DEG);
  const secondary = at(carb('secondary_shaft'));
  const onSecondary = [carb('secondary_shaft'), ...pair('secondary_plate_rh'), ...pair('secondary_plate_lh'), carb('throttle_stop'), carb('throttle_stop.nut.01')];
  if (secondary) spin(onSecondary, X, secondary, (s) => poseOf(s).secondary * DEG);
  const pickupPin: YZ = [C.pickupPin[1], C.pickupPin[2]];
  const secondaryPin: YZ = [C.secondaryPin[1], C.secondaryPin[2]];
  const rodRest = bearing(pickupPin, secondaryPin);
  const link = at(carb('secondary_link'));
  if (link) {
    add(carb('secondary_link'), {
      pivot: link,
      turn: (s, q) => q.setFromAxisAngle(X, bearing(poseOf(s).pickupPin, poseOf(s).secondaryPin) - rodRest),
      offset: (s, out) => moved(poseOf(s).pickupPin, pickupPin, out),
    });
  }
  add(carb('secondary_link.clip.01'), { offset: (s, out) => moved(poseOf(s).pickupPin, pickupPin, out) });
  add(carb('secondary_link.clip.02'), { offset: (s, out) => moved(poseOf(s).secondaryPin, secondaryPin, out) });

  // Accelerator pump: rod up from the throttle lever, the lever about its fore-and-aft pin, the piston and the bowl vent down.
  const lever = at(carb('pump_link'));
  const pumpAxis = fromCarb(0, 1, 0).normalize();
  if (lever) spin([carb('pump_link')], pumpAxis, lever, (s) => poseOf(s).pumpLever * DEG);
  const low = at(carb('pump_rod'));
  if (low) {
    const along = (top: Vec, bottom: Vec, out: Vector3) => fromCarb(top[0] - bottom[0], top[1] - bottom[1], top[2] - bottom[2], out).normalize();
    const drawn = along(C.pumpRodTop, C.pumpRodLow, new Vector3());
    const now = new Vector3();
    add(carb('pump_rod'), {
      pivot: low,
      turn: (s, q) => q.setFromUnitVectors(drawn, along(poseOf(s).pumpRodTop, poseOf(s).pumpRodLow, now)),
      offset: (s, out) => fromCarb(0, poseOf(s).pumpRodLow[1] - C.pumpRodLow[1], poseOf(s).pumpRodLow[2] - C.pumpRodLow[2], out).multiplyScalar(IN),
    });
  }
  const down = fromCarb(0, 0, 1).normalize();
  slide([carb('pump_piston')], down, (s) => poseOf(s).piston * IN);
  slide([carb('vent_valve')], down, (s) => poseOf(s).vent * IN);

  // Air valves: open with the secondaries while the engine draws air; the damper's lever, link and piston go with them.
  const air = at(carb('air_valve_shaft'));
  if (air) spin([carb('air_valve_shaft'), ...pair('air_valve_rh'), ...pair('air_valve_lh')], X, air, (s) => poseOf(s).airValve * DEG);
  const damper = at(carb('dampener_lever'));
  if (damper) spin([carb('dampener_lever')], X, damper, (s) => poseOf(s).damper * DEG);
  const linkRest = bearing(C.damperRear, C.airPin);
  const rear = at(carb('dampener_link'));
  if (rear) {
    add(carb('dampener_link'), {
      pivot: rear,
      turn: (s, q) => q.setFromAxisAngle(X, bearing(poseOf(s).damperRear, poseOf(s).airPin) - linkRest),
      offset: (s, out) => moved(poseOf(s).damperRear, C.damperRear, out),
    });
  }
  slide([carb('dampener_piston')], down, (s) => poseOf(s).dampingPiston * IN);

  // Dashpot: its plunger follows the throttle lever's tab back until it runs out of stroke.
  const [ay, az] = dashpotAxis(C);
  slide([carb('dashpot_plunger')], fromCarb(0, ay, az).normalize(), (s) => poseOf(s).plunger * IN);
}

function distributor({ at, add, spin }: RigTools) {
  const seat = at('eng.ign.shaft'); // on the axis, where the housing sits on the block
  if (!seat) return;
  const tilt = dim('eng.layout.distributor_tilt') * DEG;
  // The distributor's own axes: x toward the car's left, y toward the rear, up its shaft (leaning toward the right).
  const ex = new Vector3(Math.cos(tilt), Math.sin(tilt), 0);
  const ey = new Vector3(0, 0, -1);
  const up = new Vector3(-Math.sin(tilt), Math.cos(tilt), 0);

  // Shaft, cam, weights and rotor: counterclockwise seen from above at half crank speed. The rotor is drawn on
  // No. 1's tower with No. 1 at top dead centre; firing 1-3-7-2-6-5-4-8, it meets each tower 45° on.
  const shaft = (s: DriveState) => s.crank / 2;
  spin(['eng.ign.shaft', 'eng.ign.weight_1', 'eng.ign.weight_2'], up, seat, shaft);
  // The weights carry the cam and rotor ahead of the shaft as the engine speeds up: half the crank degrees.
  const cam = (s: DriveState) => shaft(s) + (centrifugalAdvance(s.rpm) / 2) * DEG;
  spin(['eng.ign.cam', 'eng.ign.rotor'], up, seat, cam);

  // Vacuum advance: the plate, with the points and condenser on it, turns back against the shaft.
  const advance = (s: DriveState) => vacuumAdvance(D, s.shift.throttle, running(s));
  const back = (s: DriveState) => -advance(s) * DEG;
  spin(['eng.ign.breaker_plate', 'eng.ign.points', 'eng.ign.points.screw.01', 'eng.ign.points.screw.02', 'eng.ign.condenser', 'eng.ign.condenser.screw.01'], up, seat, back);

  // Breaker arm: rides with the plate, and swings open about its own pin each time a lobe passes the rubbing block.
  const pivot = at('eng.ign.breaker_arm');
  if (pivot) {
    const q = new Quaternion();
    add('eng.ign.breaker_arm', {
      pivot,
      turn: (s, out) => out.setFromAxisAngle(up, back(s) + breakerArm(D, cam(s) / DEG, advance(s)) * DEG),
      offset: (s, out) => out.copy(pivot).sub(seat).applyQuaternion(q.setFromAxisAngle(up, back(s))).add(seat).sub(pivot),
    });
  }

  // The diaphragm draws its rod into the can; the rod swings a little about its end as the hook goes round.
  const line = D.canLine * DEG;
  const out = ex.clone().multiplyScalar(Math.cos(line)).addScaledVector(ey, Math.sin(line));
  const end = seat.clone().addScaledVector(out, D.canOut * IN);
  add('eng.ign.advance_rod', {
    pivot: end,
    turn: (s, q) => q.setFromAxisAngle(up, advanceRod(D, advance(s)).turn * DEG),
    offset: (s, v) => v.copy(out).multiplyScalar(advanceRod(D, advance(s)).travel * IN),
  });
}

function fuelPump({ at, spin }: RigTools) {
  // The arm's top edge stays on the eccentric, which turns with the camshaft (the engine's way, half crank speed).
  const pin = at('eng.fuel_pump.arm');
  const rest = pumpArm(P, 0);
  // Raising its inner end is a turn about the rearward axis, which is -z here.
  if (pin) spin(['eng.fuel_pump.arm'], Z, pin, (s) => -(pumpArm(P, s.crank / 2 / DEG) - rest) * DEG);
}

export function induction(tools: RigTools) {
  if (tools.models.includes('autolite_4300_4v')) carburetor(tools);
  if (tools.models.includes('351w_induction')) {
    distributor(tools);
    fuelPump(tools);
  }
}
