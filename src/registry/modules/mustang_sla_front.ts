import type { ModuleDef } from '../types.ts';

/** 1969 Mustang front suspension, disc brakes and power-assisted steering linkage. */
export const mustangFront: ModuleDef = {
  id: 'mustang_sla_front',
  kind: 'powertrain',
  label: 'Front suspension and steering',
  owns: ['faxle', 'steering'],
  models: ['mustang_front_end'],
  benches: [
    { root: 'faxle', label: 'Front suspension' },
    { root: 'steering', label: 'Power steering' },
  ],
  housings: ['steering.gear.housing', 'steering.gear.sector_cover'],
  kinematicNodes: ['steering.gear.worm', 'steering.gear.ball_nut', 'steering.gear.sector_shaft', 'steering.pitman_arm', 'steering.center_link'],
};
