import type { ModuleDef } from '../types.ts';

/** Dana 44 twin traction beam front axle, hubs, brakes, suspension and steering linkage. */
export const dana44Ttb: ModuleDef = {
  id: 'dana44_ttb',
  kind: 'powertrain',
  label: 'Dana 44 TTB front axle',
  owns: ['faxle'],
  models: ['dana44_ttb'],
  benches: [{ root: 'faxle', label: 'Dana 44 TTB front axle' }],
  housings: ['faxle.diff.carrier', 'faxle.arm_lh', 'faxle.arm_rh', 'faxle.lh.knuckle', 'faxle.rh.knuckle', 'faxle.lh.spindle', 'faxle.rh.spindle'],
  kinematicNodes: ['faxle.diff.pinion', 'faxle.diff.case', 'faxle.lh.axle_shaft', 'faxle.rh.axle_shaft', 'faxle.lh.hub_rotor', 'faxle.rh.hub_rotor'],
};
