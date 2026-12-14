import type { ModuleDef } from '../types.ts';

/** New Process 435 four-speed with its hydraulic clutch. */
export const np435: ModuleDef = {
  id: 'np435_4spd',
  kind: 'powertrain',
  label: 'NP435 4-speed and clutch',
  owns: ['trans'],
  models: ['np435_4spd'],
  benches: [{ root: 'trans', label: 'NP435 transmission' }],
  housings: ['trans.clutch.housing', 'trans.clutch.dust_shield', 'trans.case.housing', 'trans.case.adapter', 'trans.top.housing'],
  kinematicNodes: [
    'trans.clutch.disc',
    'trans.clutch.release_lever',
    'trans.case.input_shaft',
    'trans.case.countershaft',
    'trans.case.output_shaft',
    'trans.case.gear_1st',
    'trans.case.gear_2nd',
    'trans.case.gear_3rd',
    'trans.case.sync_34',
    'trans.case.idler_gear',
    'trans.top.rail_12',
    'trans.top.rail_34',
    'trans.top.rail_rev',
    'trans.shifter.lever',
  ],
};
