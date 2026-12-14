import type { ModuleDef } from '../types.ts';

/** 1986 F-150 4x4: frame, cab, box, fuel, cooling, exhaust, brakes, steering, harness, driveshafts. */
export const chassis1986F150: ModuleDef = {
  id: '1986_ford_f150_4wd',
  kind: 'chassis',
  label: '1986 F-150 4x4 chassis and body',
  owns: ['chassis', 'body', 'fuel', 'cooling', 'exhaust', 'brakes', 'steering', 'elec', 'driveline', 'truck'],
  models: ['chassis_body', 'f150_driveshafts'],
  kinematicNodes: [
    'brakes.pedal',
    'brakes.clutch_pedal',
    'brakes.accelerator_pedal',
    'steering.wheel',
    'steering.intermediate_shaft',
    'steering.pitman_arm',
    'driveline.front_shaft',
    'driveline.rear_shaft',
  ],
};
