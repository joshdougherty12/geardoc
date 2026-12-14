import type { ModuleDef } from '../types.ts';

/** Carter YFA one-barrel carburetor on its spacer. */
export const carterYfa: ModuleDef = {
  id: 'carter_yfa_1bbl',
  kind: 'powertrain',
  label: 'Carter YFA carburetor',
  owns: ['eng.carb', 'eng.carb_stack'],
  models: ['carter_yfa_1bbl'],
  benches: [{ root: 'eng.carb', label: 'Carter YFA carburetor' }],
  housings: ['eng.carb.air_horn', 'eng.carb.main_body', 'eng.carb.throttle_body', 'eng.carb.pump_housing'],
  kinematicNodes: ['eng.carb.throttle_plate', 'eng.carb.throttle_shaft', 'eng.carb.pump_link', 'eng.carb.pump_diaphragm', 'eng.carb.metering_rod'],
};
