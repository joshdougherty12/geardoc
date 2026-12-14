import type { ModuleDef } from '../types.ts';

/** Ford 9 in rear axle, drum brakes, leaf springs and staggered shocks. */
export const ford9in: ModuleDef = {
  id: 'ford_9in_rear',
  kind: 'powertrain',
  label: 'Ford 9-inch rear axle',
  owns: ['raxle'],
  models: ['ford_9in_rear'],
  benches: [{ root: 'raxle', label: 'Ford 9-inch rear axle' }],
  housings: ['raxle.housing', 'raxle.carrier', 'raxle.pinion.retainer'],
  kinematicNodes: [
    'raxle.pinion.flange',
    'raxle.pinion.gear',
    'raxle.diff.case',
    'raxle.diff.ring_gear',
    'raxle.lh.axle_shaft',
    'raxle.rh.axle_shaft',
    'raxle.lh.drum',
    'raxle.rh.drum',
    'raxle.lh.wheel',
    'raxle.rh.wheel',
  ],
};
