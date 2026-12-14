import type { ModuleDef } from '../types.ts';

/** Autolite 4300 four-barrel carburetor. */
export const autolite4300: ModuleDef = {
  id: 'autolite_4300_4v',
  kind: 'powertrain',
  label: 'Autolite 4300 carburetor',
  owns: ['eng.carb'],
  models: ['autolite_4300_4v'],
  benches: [{ root: 'eng.carb', label: 'Autolite 4300 carburetor' }],
  housings: ['eng.carb.air_horn', 'eng.carb.main_body', 'eng.carb.throttle_body'],
  kinematicNodes: [
    'eng.carb.throttle_shaft',
    'eng.carb.throttle_plate_rh',
    'eng.carb.throttle_plate_lh',
    'eng.carb.secondary_shaft',
    'eng.carb.secondary_plate_rh',
    'eng.carb.secondary_plate_lh',
    'eng.carb.secondary_link',
    'eng.carb.pump_link',
    'eng.carb.pump_rod',
    'eng.carb.pump_piston',
  ],
};
