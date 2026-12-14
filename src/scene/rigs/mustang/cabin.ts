// How the inside of the 1969 Mustang moves: steering wheel, pedals and the cluster's needles.

import { Vector3 } from 'three';
import { mustangDrivetrain } from '../../../sim/drivetrains/mustang';
import { speedometer } from '../../../sim/mustangGauges';
import { DEG, type DriveState } from '../../../sim/powertrain';
import { dim, usePowertrain } from '../../../state/powertrain';
import type { RigTools } from '../../motion';
import { IN, X } from '../../pieces';

const drivetrain = mustangDrivetrain(dim);

/** How far each pedal swings, degrees (docs/vehicles/1969_ford_mustang_gt/75-interior.md, "What moves"). */
const PEDAL = { clutch: 25, brake: 8.5, gas: 14 };

/** Straight out of every dial toward the driver: the cluster leans back 10 degrees. Clockwise to the driver is a negative turn. */
const NEEDLE = new Vector3(0, Math.sin(10 * DEG), -Math.cos(10 * DEG));
const DIAL = { speedo: { degrees: 260, top: 120 }, tach: { degrees: 240, top: 8000 } };
/** The small needles hang down and swing through the bottom, a quarter turn from C to H and from E to F. */
const SMALL_SWING = 90;
const NORMAL = { temp: 0.5, fuel: 0.65 };
/** Engine speed, rpm, above which the small gauges are fully up: below the slowest the starter turns it, so they sink as the engine stops. */
const AWAKE = drivetrain.road.cranking / 4;

const dial = (reading: number, { degrees, top }: { degrees: number; top: number }) => -Math.min(Math.max(reading / top, 0), 1) * degrees * DEG;
const awake = (s: DriveState) => Math.min(s.rpm / AWAKE, 1);

export function cabin({ at, add, spin }: RigTools) {
  // The wheel and all that turns with it. The turn signal lever is drawn about a point lower on the same axis.
  const wheel = at('cabin.wheel');
  const lower = at('cabin.column.turn_lever');
  if (wheel && lower) {
    const column = wheel.clone().sub(lower).normalize();
    spin(['cabin.wheel', 'cabin.column.shaft', 'cabin.column.bearing_spring', 'cabin.column.bearing_sleeve'], column, wheel, (s) => -s.shift.steer);
  }

  // Each pedal carries its pad. The speed control's crank pulls the gas pedal down with the throttle.
  const clutch = (s: DriveState) => -s.shift.clutch * PEDAL.clutch * DEG;
  spin(['cabin.pedals.clutch'], X, 'self', clutch);
  spin(['cabin.pedals.brake'], X, 'self', (s) => -s.shift.brake * PEDAL.brake * DEG);
  spin(['cabin.pedals.gas'], X, 'self', (s) => -s.shift.throttle * PEDAL.gas * DEG);

  // The clutch's helper spring: one end on its bracket, the other following the top of the pedal.
  const pivot = at('cabin.pedals.clutch');
  if (pivot) {
    const fixed = new Vector3(0, 0.35, 4.45).multiplyScalar(IN).add(pivot);
    const hook = new Vector3(0, 1.05, -0.45).multiplyScalar(IN);
    const line = (s: DriveState) => hook.clone().applyAxisAngle(X, clutch(s)).add(pivot).sub(fixed).normalize();
    const line0 = hook.clone().add(pivot).sub(fixed).normalize();
    add('cabin.pedals.assist_spring', { pivot: fixed, turn: (s, q) => q.setFromUnitVectors(line0, line(s)) });
  }

  // Needles, drawn at the bottom of their scales.
  const cluster = 'cabin.dash.cluster';
  spin([`${cluster}.tachometer.needle`], NEEDLE, 'self', (s) => dial(s.rpm, DIAL.tach));
  spin([`${cluster}.speedometer.needle`], NEEDLE, 'self', (s) => dial(speedometer(drivetrain, s, usePowertrain.getState().controls), DIAL.speedo));
  for (const gauge of ['temp', 'fuel'] as const) spin([`${cluster}.${gauge}.needle`], NEEDLE, 'self', (s) => awake(s) * NORMAL[gauge] * SMALL_SWING * DEG);
}
