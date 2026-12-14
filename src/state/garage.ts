import { create } from 'zustand';
import { storage } from '../registry';
import { absentIds, fits, isFitted, standardBuild } from '../registry/build';
import type { Build } from '../registry/types';
import { isAbsent } from '../sim/shop';
import { jobs as allJobs, specIndex, vehicle } from '../spec';
import type { Job } from '../spec/types';

interface GarageState {
  build: Build;
  /** Part and fastener group ids that are not on this vehicle. */
  absent: ReadonlySet<string>;
  setMod: (id: string, on: boolean) => void;
}

const KEY = `geardoc.build.${vehicle.id}`;

function savedBuild(): Build {
  const build: Record<string, boolean> = { ...standardBuild(vehicle) };
  try {
    const saved = JSON.parse(storage.get(KEY) ?? '{}') as Record<string, unknown>;
    for (const mod of vehicle.mods) if (typeof saved[mod.id] === 'boolean') build[mod.id] = saved[mod.id] as boolean;
  } catch {
    /* unreadable: the vehicle as it usually is */
  }
  return build;
}

const start = savedBuild();

export const useGarage = create<GarageState>()((set, get) => ({
  build: start,
  absent: absentIds(vehicle, start),
  setMod: (id, on) => {
    const build = { ...get().build, [id]: on };
    storage.set(KEY, JSON.stringify(build));
    set({ build, absent: absentIds(vehicle, build) });
  },
}));

export function hasMod(id: string): boolean {
  return isFitted(vehicle, useGarage.getState().build, id);
}

/** The jobs that apply to the vehicle as it is built: none left out by a mod, or all about parts it has not got. */
export function jobsFor(build: Build): Job[] {
  const absent = absentIds(vehicle, build);
  return allJobs.filter((job) => {
    if (!fits(vehicle, build, job.build)) return false;
    const ids = job.steps.filter((step) => step.action !== 'after').flatMap((step) => step.ids);
    return ids.length === 0 || ids.some((id) => !isAbsent(specIndex, { absent }, id));
  });
}
