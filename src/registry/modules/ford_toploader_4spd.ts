import type { ModuleDef } from '../types.ts';

/** Ford Toploader four-speed with its clutch, shifter and driveshaft. */
export const fordToploader: ModuleDef = {
  id: 'ford_toploader_4spd',
  kind: 'powertrain',
  label: 'Toploader 4-speed and clutch',
  owns: ['trans', 'driveline'],
  models: ['ford_toploader_4spd'],
  benches: [
    { root: 'trans', label: 'Toploader 4-speed' },
    { root: 'driveline', label: 'Driveshaft' },
  ],
  housings: ['trans.clutch.housing', 'trans.clutch.pressure_plate', 'trans.top.cover', 'trans.case.front_retainer', 'trans.case.housing', 'trans.case.tailhousing'],
  kinematicNodes: [
    'trans.clutch.release_lever',
    'trans.clutch.release_bearing',
    'trans.clutch.disc',
    'trans.case.input_shaft',
    'trans.case.cluster_gear',
    'trans.case.gear_3rd',
    'trans.case.gear_2nd',
    'trans.case.gear_1st',
    'trans.case.sync_34_sleeve',
    'trans.case.sync_12_sleeve',
    'trans.case.idler_gear',
    'trans.case.reverse_slider',
    'trans.case.output_shaft',
    'trans.top.fork_34',
    'trans.top.fork_12',
    'trans.top.fork_rev',
    'trans.shifter.lever',
    'trans.shifter.rod_34',
    'trans.shifter.rod_12',
    'trans.shifter.rod_rev',
    'driveline.rear_shaft',
  ],
};
