import type { ModuleDef } from '../types.ts';

/** 1969 Mustang GT SportsRoof: body, interior, fuel, cooling, exhaust, brakes, speed control, air conditioning and wiring. */
export const chassis1969Mustang: ModuleDef = {
  id: '1969_ford_mustang_gt',
  kind: 'chassis',
  label: '1969 Mustang GT body, interior and chassis',
  owns: ['body', 'cabin', 'fuel', 'cooling', 'ac', 'exhaust', 'brakes', 'cruise', 'clutch', 'elec', 'car'],
  models: ['mustang_body', 'mustang_interior', 'mustang_cooling', 'mustang_chassis', 'mustang_electrical'],
  // In Cutaway the interior is ghosted with the body, all but what moves.
  kinematicNodes: [
    'cabin.wheel.rim',
    'cabin.wheel.spokes',
    'cabin.wheel.pad',
    'cabin.wheel.emblem',
    'cabin.column.shaft',
    'cabin.pedals.brake',
    'cabin.pedals.brake.pad',
    'cabin.pedals.clutch',
    'cabin.pedals.clutch.pad',
    'cabin.pedals.gas',
    'cabin.pedals.gas.pad',
    'cabin.dash.cluster.tachometer',
    'cabin.dash.cluster.tachometer.needle',
    'cabin.dash.cluster.speedometer',
    'cabin.dash.cluster.speedometer.needle',
    'cabin.dash.cluster.temp',
    'cabin.dash.cluster.temp.needle',
    'cabin.dash.cluster.fuel',
    'cabin.dash.cluster.fuel.needle',
  ],
};
