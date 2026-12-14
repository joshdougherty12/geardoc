/**
 * What the 1969 Mustang's speedometer reads. Pure, like src/sim/powertrain.ts.
 */

import type { Controls, DriveState, Drivetrain } from './powertrain.ts';
import { roadMph } from './road.ts';

const STOCK: ReadonlySet<string> = new Set();

/**
 * Road speed on the speedometer, mph. Its cable is turned by the gearbox output, geared for the
 * stock axle: a changed axle misleads it, and backing up reads nothing.
 */
export function speedometer(drive: Drivetrain, s: Pick<DriveState, 'wheel' | 'shift'>, controls: Pick<Controls, 'faults' | 'mods'>): number {
  // The output's turns for one of the wheels, in direct drive: the axle ratio, as fitted and as the cable is geared for.
  const direct = { ...s.shift, s12: 0, rev: 0, s34: drive.travel.fourth, clutch: 0 };
  const axle = (mods: ReadonlySet<string>) => {
    const k = drive.speeds(direct, { faults: controls.faults, mods });
    return k.output / k.rearCarrier;
  };
  return Math.max(0, roadMph(drive.road, s.wheel) * (axle(controls.mods) / axle(STOCK)));
}
