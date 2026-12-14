import type { ModuleDef } from '../types.ts';

/** Ford 8.8 in rear axle, drum brakes and leaf springs. */
export const ford88: ModuleDef = {
  id: 'ford_88_rear',
  kind: 'powertrain',
  label: 'Ford 8.8 rear axle',
  owns: ['raxle'],
  models: ['ford_88_rear'],
  benches: [{ root: 'raxle', label: 'Ford 8.8 rear axle' }],
  housings: ['raxle.housing', 'raxle.cover'],
  kinematicNodes: ['raxle.pinion', 'raxle.diff.case', 'raxle.lh.axle_shaft', 'raxle.rh.axle_shaft'],
};
