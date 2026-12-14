import { mustangDrivetrain } from '../../../sim/drivetrains/mustang.ts';
import type { VehicleDef } from '../../types.ts';
import { circuits, elements, GROUND, testPoints, vacuumSources } from './circuits.ts';
import { symptoms } from './symptoms.ts';

export const mustang: VehicleDef = {
  id: '1969_ford_mustang_gt',
  name: '1969 Ford Mustang GT',
  short: '1969 Mustang GT',
  noun: 'car',
  chassis: '1969_ford_mustang_gt',
  powertrain: ['ford_351w_v8', 'autolite_4300_4v', 'ford_toploader_4spd', 'ford_9in_rear', 'mustang_sla_front'],
  groups: [
    ['351w_v8', '351w_induction', 'autolite_4300_4v', '351w_accessories'],
    ['ford_toploader_4spd'],
    ['ford_9in_rear'],
    ['mustang_front_end'],
    ['mustang_body', 'mustang_interior', 'mustang_cooling', 'mustang_chassis', 'mustang_electrical'],
  ],
  shell: ['body', 'cabin'],
  drivetrain: mustangDrivetrain,
  circuits,
  electrics: { elements, ground: GROUND },
  vacuum: vacuumSources,
  testPoints,
  symptoms,
  mods: [
    {
      id: 'axle_350',
      label: '3.50 rear gears',
      instead: '3.25 rear gears',
      standard: false,
      adds: [],
      drops: [],
    },
  ],
};
