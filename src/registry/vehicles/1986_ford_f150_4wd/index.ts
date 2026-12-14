import { f150Drivetrain } from '../../../sim/drivetrains/f150.ts';
import type { VehicleDef } from '../../types.ts';
import { circuits, elements, GROUND, testPoints, vacuumSources } from './circuits.ts';
import { symptoms } from './symptoms.ts';

const sides = (id: string) => [id.replace('@', 'lh'), id.replace('@', 'rh')];

export const f150: VehicleDef = {
  id: '1986_ford_f150_4wd',
  name: '1986 Ford F-150 4x4',
  short: '1986 F-150',
  noun: 'truck',
  chassis: '1986_ford_f150_4wd',
  powertrain: ['ford_300_i6', 'carter_yfa_1bbl', 'ford_1986_stock_options', 'np435_4spd', 'bw1345_tcase', 'dana44_ttb', 'ford_88_rear'],
  groups: [
    ['300_i6', 'carter_yfa_1bbl', 'ford_1986_stock_options'],
    ['np435_4spd', 'bw1345_tcase', 'f150_driveshafts'],
    ['dana44_ttb'],
    ['ford_88_rear'],
    ['chassis_body'],
  ],
  shell: ['body'],
  drivetrain: f150Drivetrain,
  circuits,
  electrics: { elements, ground: GROUND },
  vacuum: vacuumSources,
  testPoints,
  symptoms,
  mods: [
    {
      id: 'yfa_1981',
      label: '1981 non-feedback Carter YFA',
      instead: 'Factory feedback YFA',
      standard: true,
      adds: ['eng.carb.dashpot'],
      drops: ['eng.carb.feedback'],
    },
    {
      id: 'duraspark2',
      label: 'Blue-grommet Duraspark II',
      instead: 'Factory TFI-IV ignition',
      standard: true,
      adds: [
        'elec.ign_module',
        'elec.c322',
        'elec.c323',
        ...['white', 'red', 'orange', 'purple', 'black', 'green'].map((colour) => `elec.harness.ign_module_${colour}`),
        ...['w144', 'w147', 'w60', 'w11', 'w16_coil'].map((wire) => `elec.harness.ign_${wire}`),
        ...['w144', 'w147', 'w60', 'w11', 'w16'].map((wire) => `eng.ign.${wire}`),
        'eng.ign.distributor',
        'eng.ign.armature',
        'eng.ign.stator',
        'eng.ign.vacuum_advance',
        'eng.ign.vacuum_hose',
        'eng.ign.coil',
        'eng.ign.coil_bracket',
        'eng.ign.coil_connector',
      ],
      drops: ['eng.tfi'],
    },
    {
      id: 'air_delete',
      label: 'AIR smog pump delete',
      instead: 'Factory Thermactor air pump',
      standard: true,
      adds: [],
      drops: ['eng.smog'],
    },
    {
      id: 'overload_springs',
      label: 'Rear overload springs',
      instead: 'Standard leaf springs',
      standard: true,
      adds: ['raxle.@.aux_spring', 'raxle.@.aux_bracket'].flatMap(sides),
      drops: [],
    },
    {
      id: 'external_regulator',
      label: 'External voltage regulator',
      instead: 'Regulator built into the alternator',
      standard: false,
      adds: ['elec.regulator', ...['w35', 'w36', 'w904'].map((wire) => `elec.harness.chg_ext_${wire}`)],
      drops: ['elec.harness.chg_w36', 'elec.harness.chg_w904'],
    },
  ],
};
