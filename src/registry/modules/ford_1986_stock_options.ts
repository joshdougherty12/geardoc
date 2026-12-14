import type { ModuleDef } from '../types.ts';

/** What the 4.9L left the factory with in 1986 and this truck has been converted from: TFI-IV ignition, feedback carburetor controls and the Thermactor air pump. */
export const ford1986Stock: ModuleDef = {
  id: 'ford_1986_stock_options',
  kind: 'powertrain',
  label: '1986 factory ignition, carburetor controls and air pump',
  owns: ['eng.tfi', 'eng.smog', 'eng.carb.feedback'],
  models: ['ford_1986_stock_options'],
  kinematicNodes: ['eng.smog.pulley'],
};
