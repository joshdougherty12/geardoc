// Every vehicle and module the app knows. To add a vehicle: write its modules in
// ./modules and its definition in ./vehicles, list both here, and have
// `npm run spec` cut its manifests (docs/ARCHITECTURE.md, "Adding a vehicle").

import { autolite4300 } from './modules/autolite_4300_4v.ts';
import { bw1345 } from './modules/bw1345_tcase.ts';
import { carterYfa } from './modules/carter_yfa_1bbl.ts';
import { chassis1986F150 } from './modules/chassis_1986_ford_f150_4wd.ts';
import { chassis1969Mustang } from './modules/chassis_1969_ford_mustang_gt.ts';
import { dana44Ttb } from './modules/dana44_ttb.ts';
import { ford1986Stock } from './modules/ford_1986_stock_options.ts';
import { ford300I6 } from './modules/ford_300_i6.ts';
import { ford351w } from './modules/ford_351w_v8.ts';
import { ford88 } from './modules/ford_88_rear.ts';
import { ford9in } from './modules/ford_9in_rear.ts';
import { fordToploader } from './modules/ford_toploader_4spd.ts';
import { mustangFront } from './modules/mustang_sla_front.ts';
import { np435 } from './modules/np435_4spd.ts';
import type { ModuleDef, VehicleDef } from './types.ts';
import { mustang } from './vehicles/1969_ford_mustang_gt/index.ts';
import { f150 } from './vehicles/1986_ford_f150_4wd/index.ts';

export const modules: readonly ModuleDef[] = [
  chassis1986F150,
  ford300I6,
  carterYfa,
  ford1986Stock,
  np435,
  bw1345,
  dana44Ttb,
  ford88,
  chassis1969Mustang,
  ford351w,
  autolite4300,
  fordToploader,
  ford9in,
  mustangFront,
];

export const vehicles: readonly VehicleDef[] = [f150, mustang];

const byId = new Map(modules.map((module) => [module.id, module]));

/** A vehicle's modules: its chassis first. */
export function modulesOf(vehicle: VehicleDef): ModuleDef[] {
  return [vehicle.chassis, ...vehicle.powertrain].map((id) => {
    const module = byId.get(id);
    if (!module) throw new Error(`vehicle '${vehicle.id}' lists module '${id}', which is not in the registry`);
    return module;
  });
}
