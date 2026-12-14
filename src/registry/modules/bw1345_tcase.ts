import type { ModuleDef } from '../types.ts';

/** BorgWarner 13-45 part-time transfer case. */
export const bw1345: ModuleDef = {
  id: 'bw1345_tcase',
  kind: 'powertrain',
  label: 'BorgWarner 1345 transfer case',
  owns: ['tcase'],
  models: ['bw1345_tcase'],
  benches: [{ root: 'tcase', label: 'BorgWarner 1345 transfer case' }],
  housings: ['tcase.case', 'tcase.cover'],
  kinematicNodes: ['tcase.input_shaft', 'tcase.planetary', 'tcase.lockup_collar', 'tcase.chain', 'tcase.upper_output', 'tcase.lower_output', 'tcase.shift_cam'],
};
