// The vehicle in use. `main.tsx` loads it before the app, so everything that indexes
// the spec once at start (src/spec/index.ts) finds it here. Another vehicle means a reload.

import { modulesOf, vehicles } from './catalog';
import type { LoadedVehicle, ModuleManifest, VehicleDef } from './types';

const files = import.meta.glob<ModuleManifest>('./manifests/*.json', { import: 'default' });

export async function loadVehicle(def: VehicleDef): Promise<LoadedVehicle> {
  const modules = modulesOf(def);
  const manifests = await Promise.all(
    modules.map((module) => {
      const load = files[`./manifests/${module.id}.json`];
      if (!load) throw new Error(`module '${module.id}' has no manifest: run \`npm run spec\``);
      return load();
    }),
  );
  return { def, modules, manifests };
}

let active: LoadedVehicle | null = null;

export function installVehicle(vehicle: LoadedVehicle): void {
  active = vehicle;
}

export function activeVehicle(): LoadedVehicle {
  if (!active) throw new Error('no vehicle is loaded yet');
  return active;
}

const KEY = 'geardoc.vehicle';

/** Local storage, where there is any: an embedded preview may refuse it. */
export const storage = {
  get(key: string): string | null {
    try {
      return window.localStorage.getItem(key);
    } catch {
      return null;
    }
  },
  set(key: string, value: string): void {
    try {
      window.localStorage.setItem(key, value);
    } catch {
      /* kept for this visit only */
    }
  },
};

/** The vehicle the address or the last visit asks for; the first one otherwise. */
export function chosenVehicle(): VehicleDef {
  const asked = new URLSearchParams(window.location.search).get('vehicle') ?? storage.get(KEY);
  const def = vehicles.find((vehicle) => vehicle.id === asked) ?? vehicles[0];
  if (!def) throw new Error('the registry has no vehicles');
  return def;
}

/** Opens another vehicle: remembers it and starts the app afresh. */
export function switchVehicle(id: string): void {
  storage.set(KEY, id);
  window.location.assign(`${window.location.pathname}?vehicle=${encodeURIComponent(id)}`);
}
