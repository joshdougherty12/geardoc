// Which parts are on the vehicle for a set of mods. Pure.

import type { Build, VehicleDef } from './types.ts';

/** The vehicle as its owner has it: every mod fitted that is fitted by default. */
export function standardBuild(vehicle: VehicleDef): Build {
  return Object.fromEntries(vehicle.mods.map((mod) => [mod.id, mod.standard]));
}

export function isFitted(vehicle: VehicleDef, build: Build, modId: string): boolean {
  return build[modId] ?? vehicle.mods.find((mod) => mod.id === modId)?.standard ?? false;
}

/** Ids of what is not on the vehicle with these mods. */
export function absentIds(vehicle: VehicleDef, build: Build): Set<string> {
  return new Set(vehicle.mods.flatMap((mod) => (isFitted(vehicle, build, mod.id) ? mod.drops : mod.adds)));
}

/** Whether something that needs these mods (`-id`: needs it not fitted) applies to the vehicle as built. */
export function fits(vehicle: VehicleDef, build: Build, needs: readonly string[] = []): boolean {
  return needs.every((need) => (need.startsWith('-') ? !isFitted(vehicle, build, need.slice(1)) : isFitted(vehicle, build, need)));
}
