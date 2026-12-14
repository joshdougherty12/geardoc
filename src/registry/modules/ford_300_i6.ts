import type { ModuleDef } from '../types.ts';

/** Ford 4.9L (300 cu in) inline six, with its accessories and manifolds. */
export const ford300I6: ModuleDef = {
  id: 'ford_300_i6',
  kind: 'powertrain',
  label: '300 inline six engine',
  owns: ['eng'],
  models: ['300_i6'],
  benches: [{ root: 'eng', label: '300 inline six engine' }],
  housings: [
    'eng.block',
    'eng.head.casting',
    'eng.top.valve_cover',
    'eng.top.pushrod_cover',
    'eng.front.cover',
    'eng.oil.pan',
    'eng.ign.cap',
    'eng.air_cleaner',
  ],
  kinematicNodes: ['eng.rot.crankshaft', 'eng.cam.camshaft', 'eng.ign.rotor', 'eng.cool.fan', 'eng.alt.alternator', 'eng.ps.pulley'],
};
