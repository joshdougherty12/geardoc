// The F-150's circuits: what the tracer isolates, and the same wiring as a circuit
// the virtual meter reads. Colours, routes and printed resistances come from the
// wiring tables of docs/VEHICLE_SPEC.md. Loads the sources do not print (relay coil,
// choke heater, selector solenoid, starter) carry an assumed resistance, marked so.

import type { NetElement, TestPoint, VacuumSource } from '../../../sim/electrics.ts';
import type { CircuitDef } from '../../types.ts';

const plugWires = Array.from({ length: 6 }, (_, i) => ({ id: `eng.ign.plug_wire_${i + 1}`, name: '' }));

export const circuits: CircuitDef[] = [
  {
    id: 'ignition',
    label: 'Ignition',
    prefixes: ['elec.ign.', 'elec.tfi.'],
    components: [
      { id: 'elec.ign_module', name: 'Ignition module' },
      { id: 'elec.c321', name: 'C321' },
      { id: 'elec.c323', name: 'C323' },
      { id: 'elec.c322', name: 'C322' },
      { id: 'elec.c325', name: 'C325' },
      { id: 'eng.ign.coil', name: 'Coil' },
      { id: 'eng.ign.coil_connector', name: '' },
      { id: 'eng.ign.distributor', name: 'Distributor' },
      { id: 'eng.ign.cap', name: '' },
      { id: 'eng.ign.stator', name: '' },
      { id: 'eng.ign.coil_wire', name: '' },
      { id: 'eng.tfi.module', name: 'TFI module' },
      { id: 'eng.tfi.module_plug', name: '' },
      { id: 'eng.tfi.spout', name: 'SPOUT C170' },
      { id: 'eng.tfi.distributor', name: 'Distributor' },
      { id: 'eng.tfi.coil', name: 'Coil' },
      ...plugWires,
    ],
  },
  {
    id: 'charging',
    label: 'Charging',
    prefixes: ['elec.chg.', 'elec.chg_ext.', 'elec.pwr.'],
    components: [
      { id: 'eng.alt.alternator', name: 'Alternator' },
      { id: 'elec.regulator', name: 'Regulator' },
      { id: 'elec.battery', name: 'Battery' },
      { id: 'elec.starter_relay', name: 'Starter relay' },
      { id: 'elec.fuse_links', name: 'Fuse links' },
      { id: 'elec.c610', name: 'C610' },
      { id: 'eng.carb.choke_cap', name: 'Choke heater' },
    ],
  },
  {
    id: 'starting',
    label: 'Starting',
    prefixes: ['elec.start.', 'elec.gnd.'],
    components: [
      { id: 'eng.starter', name: 'Starter' },
      { id: 'elec.starter_relay', name: 'Starter relay' },
      { id: 'elec.battery', name: 'Battery' },
      { id: 'elec.clutch_switch', name: 'Clutch switch' },
      { id: 'elec.c121', name: 'C121' },
    ],
  },
  {
    id: 'tank',
    label: 'Fuel tanks',
    choices: [
      { id: 'front', label: 'Front tank' },
      { id: 'rear', label: 'Rear tank' },
    ],
    prefixes: ['elec.fuel.'],
    components: [
      { id: 'elec.selector_switch', name: 'Selector switch' },
      { id: 'fuel.selector_valve', name: 'Selector valve' },
      { id: 'fuel.mid_tank.sender', name: 'Front tank sender' },
      { id: 'fuel.aft_tank.sender', name: 'Rear tank sender' },
      { id: 'elec.c127', name: 'C127' },
    ],
  },
  {
    id: 'feedback',
    label: 'Feedback carburetor',
    prefixes: ['elec.fbc.'],
    components: [
      { id: 'eng.carb.feedback.solenoid', name: 'Mixture solenoid' },
      { id: 'eng.carb.feedback.tps', name: 'Throttle sensor' },
      { id: 'eng.carb.feedback.isc', name: 'Idle motor' },
    ],
  },
  {
    id: 'vacuum',
    label: 'Vacuum',
    prefixes: [],
    components: [
      { id: 'eng.manifold.intake', name: 'Intake manifold' },
      { id: 'eng.ign.vacuum_advance', name: 'Vacuum advance' },
      { id: 'eng.ign.vacuum_hose', name: '' },
      { id: 'eng.top.pcv_valve', name: 'PCV valve' },
      { id: 'eng.top.pcv_hose', name: '' },
      { id: 'brakes.booster', name: 'Brake booster' },
      { id: 'brakes.vacuum_hose', name: '' },
      { id: 'brakes.check_valve', name: 'Check valve' },
      { id: 'eng.carb.pulldown', name: 'Choke pulldown' },
      { id: 'eng.smog.valve', name: 'Air valve' },
    ],
  },
];

/** The battery's negative post: every voltage is counted from here. */
export const GROUND = 'bat-';

const on = (...keys: string[]) => ({ when: (state: { key: string }) => keys.includes(state.key) });
const wire = (id: string, a: string, b: string, parts: string[] = [], ohms = 0.03): NetElement => ({ id, a, b, ohms, parts });
/** Six firings to two turns of the crank: the module holds the coil on for half of each. */
const dwell = (crank: number) => (((crank * 3) / (2 * Math.PI)) % 1) < 0.5;

export const elements: NetElement[] = [
  // ---- battery, grounds, starting
  // Being charged, its voltage comes up to meet the alternator's.
  { id: 'battery', a: 'bat+', b: GROUND, ohms: 0.012, emf: (state, v) => (state.running && v('alt_b') > 13.4 ? 14.1 : 12.6), parts: ['elec.battery'] },
  wire('ground_cable', GROUND, 'block', ['elec.harness.start_cable_ground'], 0.002),
  wire('engine_strap', 'block', 'body', ['elec.harness.gnd_engine_body'], 0.002),
  wire('body_g701', 'body', 'g701', [], 0.01),
  wire('battery_cable', 'bat+', 'relay_b', ['elec.harness.start_cable_battery'], 0.0006),
  { id: 'relay_contact', a: 'relay_b', b: 'relay_m', ohms: 0.0006, parts: ['elec.starter_relay'], when: (_, v) => v('relay_s') - v('body') > 6 },
  { id: 'relay_coil', a: 'relay_s', b: 'body', ohms: 4, parts: ['elec.starter_relay'] }, // assumed
  wire('starter_cable', 'relay_m', 'starter', ['elec.harness.start_cable_starter'], 0.001),
  { id: 'starter', a: 'starter', b: 'block', ohms: 0.06, parts: ['eng.starter'] }, // assumed
  // ---- charging
  wire('fuse_link_j', 'relay_b', 'sp203', ['elec.fuse_links'], 0.01),
  wire('shunt', 'sp203', 'sp202', ['elec.harness.chg_w38_shunt'], 0.005),
  wire('w38', 'sp202', 'alt_b', ['elec.harness.chg_w38_output'], 0.01),
  {
    id: 'alternator',
    a: 'alt_b',
    b: 'block',
    ohms: 0.02,
    parts: ['eng.alt.alternator', 'eng.alt.belt'],
    emf: (state, v) => (state.running && v('reg_s') - v('block') > 6 ? 14.4 : 0),
  },
  {
    id: 'stator',
    a: 'alt_s',
    b: 'block',
    ohms: 0.5,
    parts: ['eng.alt.alternator', 'eng.alt.belt'],
    emf: (state, v) => (state.running && v('reg_s') - v('block') > 6 ? 7.4 : 0),
  },
  wire('w36', 'sp203', 'reg_a', ['elec.harness.chg_w36']),
  wire('w36_ext', 'sp203', 'reg_a', ['elec.harness.chg_ext_w36', 'elec.regulator']),
  wire('w904', 'run', 'reg_s', ['elec.harness.chg_w904', 'elec.c610']),
  wire('w904_ext', 'run', 'reg_s', ['elec.harness.chg_ext_w904', 'elec.c610', 'elec.regulator']),
  wire('w35_ext', 'reg_a', 'alt_f', ['elec.harness.chg_ext_w35', 'elec.regulator']),
  { id: 'field', a: 'alt_f', b: 'block', ohms: 4, parts: ['eng.alt.alternator'] }, // assumed
  { id: 'regulator', a: 'reg_s', b: 'block', ohms: 60 }, // assumed
  wire('w4', 'alt_s', 'choke', ['elec.harness.chg_w4']),
  { id: 'choke_heater', a: 'choke', b: 'block', ohms: 10, parts: ['eng.carb.choke_cap'] }, // assumed
  wire('w37', 'sp202', 'sp101', ['elec.harness.chg_w37', 'elec.c610'], 0.01),
  wire('w37_key', 'sp101', 'key_b', ['elec.harness.pwr_w37_ign'], 0.02),
  // ---- ignition switch
  { id: 'key_run', a: 'key_b', b: 'run', ohms: 0.01, ...on('RUN', 'START') },
  { id: 'key_i2', a: 'key_b', b: 'i2', ohms: 0.01, ...on('START') },
  { id: 'key_st', a: 'key_b', b: 'st', ohms: 0.01, ...on('START') },
  { id: 'key_acc', a: 'key_b', b: 'acc', ohms: 0.01, ...on('ACC', 'RUN') },
  wire('w32_switch', 'st', 'clutch_in', ['elec.harness.start_w32_switch']),
  // The driver holds the clutch down to start.
  { id: 'clutch_switch', a: 'clutch_in', b: 'clutch_out', ohms: 0.05, parts: ['elec.clutch_switch'], ...on('START') },
  wire('w32_relay', 'clutch_out', 'relay_s', ['elec.harness.start_w32_relay', 'elec.c121']),
  // ---- ignition feeds, the same for either ignition
  wire('w16_resistor', 'run', 'sp216', ['elec.harness.ign_w16_resistor'], 1.1),
  wire('w262', 'i2', 'sp216', ['elec.harness.ign_w262']),
  wire('w20', 'run', 'c321_20', ['elec.harness.ign_w20', 'elec.c321']),
  wire('w32', 'clutch_out', 'c321_32', ['elec.harness.ign_w32', 'elec.c321', 'elec.c121']),
  // ---- Duraspark II
  wire('w16_coil', 'sp216', 'coil+', ['elec.harness.ign_w16_coil', 'elec.c325', 'eng.ign.w16', 'eng.ign.coil_connector']),
  { id: 'coil', a: 'coil+', b: 'coil-', ohms: 1.17, parts: ['eng.ign.coil'] },
  wire('w11', 'coil-', 'c323_11', ['elec.harness.ign_w11', 'elec.c323', 'eng.ign.w11', 'eng.ign.coil_connector']),
  {
    id: 'module',
    a: 'c323_11',
    b: 'c323_60',
    ohms: 0.3,
    parts: ['elec.ign_module', 'elec.c323'],
    when: (state, v) =>
      Math.max(v('c321_20'), v('c321_32')) - v('c323_60') > 6 && (!state.turning || state.opened.has('pickup') || dwell(state.crank)),
  },
  { id: 'module_run', a: 'c321_20', b: 'c323_60', ohms: 60, parts: ['elec.ign_module', 'elec.c323'] }, // assumed
  { id: 'module_start', a: 'c321_32', b: 'c323_60', ohms: 60, parts: ['elec.ign_module', 'elec.c323'] }, // assumed
  wire('w60', 'c323_60', 'block', ['elec.harness.ign_w60', 'elec.c323', 'elec.c322', 'eng.ign.w60', 'eng.ign.distributor']),
  wire('w144', 'c323_144', 'pickup_144', ['elec.harness.ign_w144', 'elec.c323', 'elec.c322', 'eng.ign.w144'], 0.05),
  { id: 'pickup', a: 'pickup_144', b: 'pickup_147', ohms: 650, parts: ['eng.ign.stator', 'eng.ign.distributor'] },
  wire('w147', 'pickup_147', 'c323_147', ['elec.harness.ign_w147', 'elec.c323', 'elec.c322', 'eng.ign.w147'], 0.05),
  // ---- TFI-IV (factory)
  wire('tfi_coil_feed', 'c321_20', 'tfi+', ['eng.tfi.w20_coil']),
  { id: 'tfi_coil', a: 'tfi+', b: 'tfi-', ohms: 0.6, parts: ['eng.tfi.coil'] },
  wire('tfi_run', 'c321_20', 'tfi_3', ['eng.tfi.w20']),
  wire('tfi_start', 'c321_32', 'tfi_4', ['eng.tfi.w32']),
  {
    id: 'tfi_module',
    a: 'tfi-',
    b: 'tfi_1',
    ohms: 0.4,
    parts: ['eng.tfi.module', 'eng.tfi.w11'],
    when: (state, v) => Math.max(v('tfi_3'), v('tfi_4')) > 6 && state.turning && !state.opened.has('tfi_stator') && dwell(state.crank),
  },
  wire('tfi_ground', 'tfi_1', 'block', ['eng.tfi.w57']),
  // ---- fuel tanks
  wire('w973', 'run', 'sw_2', ['elec.harness.fuel_w973'], 0.05),
  { id: 'switch_valve', a: 'sw_2', b: 'sw_1', ohms: 0.02, parts: ['elec.selector_switch'], when: (state) => state.choice('tank') === 'front' },
  wire('w674', 'sw_1', 'valve', ['elec.harness.fuel_w674', 'elec.c127'], 0.05),
  { id: 'valve', a: 'valve', b: 'valve_g', ohms: 25, parts: ['fuel.selector_valve'] }, // assumed
  wire('w57_valve', 'valve_g', 'g701', ['elec.harness.fuel_w57_valve', 'elec.harness.fuel_w57', 'elec.c127']),
  { id: 'switch_front', a: 'sw_5', b: 'sw_4', ohms: 0.02, parts: ['elec.selector_switch'], when: (state) => state.choice('tank') === 'front' },
  { id: 'switch_rear', a: 'sw_5', b: 'sw_6', ohms: 0.02, parts: ['elec.selector_switch'], when: (state) => state.choice('tank') === 'rear' },
  wire('w673', 'sw_4', 'front_sender', ['elec.harness.fuel_w673', 'elec.c127'], 0.05),
  wire('w675', 'sw_6', 'rear_sender', ['elec.harness.fuel_w675', 'elec.c127'], 0.05),
  // Ford's gauge test resistors are 10 ohm (full) and 73 ohm (empty): drawn at a quarter and three quarters full.
  { id: 'front_sender', a: 'front_sender', b: 'front_sender_g', ohms: 26, parts: ['fuel.mid_tank.sender'] },
  { id: 'rear_sender', a: 'rear_sender', b: 'rear_sender_g', ohms: 57, parts: ['fuel.aft_tank.sender'] },
  wire('w57_mid', 'front_sender_g', 'g701', ['elec.harness.fuel_w57_mid', 'elec.harness.fuel_w57', 'elec.c127']),
  wire('w57_aft', 'rear_sender_g', 'g701', ['elec.harness.fuel_w57_aft', 'elec.harness.fuel_w57', 'elec.c127']),
];

const p = (id: string, label: string, net: string, part: string, at: [number, number, number], ...of: string[]): TestPoint => ({
  id,
  label,
  net,
  kind: 'electric',
  part,
  at,
  circuits: of,
});
const v = (id: string, label: string, part: string, at: [number, number, number]): TestPoint => ({
  id,
  label,
  net: id,
  kind: 'vacuum',
  part,
  at,
  circuits: ['vacuum'],
});

const ALL = ['ignition', 'charging', 'starting', 'tank'];

export const testPoints: TestPoint[] = [
  p('bat+', 'Battery +', 'bat+', 'elec.battery', [0.82, 1, 0.75], 'charging', 'starting', 'ignition'),
  p('bat-', 'Battery −', GROUND, 'elec.battery', [0.18, 1, 0.75], ...ALL),
  p('block', 'Engine block', 'block', 'eng.block', [0.9, 0.62, 0.4], ...ALL),
  p('body', 'Body ground', 'body', 'elec.harness.gnd_engine_body', [0.5, 1, 0], ...ALL),
  p('relay_b', 'Relay, battery stud', 'relay_b', 'elec.starter_relay', [0.5, 0.75, 1], 'starting', 'charging'),
  p('relay_m', 'Relay, starter stud', 'relay_m', 'elec.starter_relay', [0.5, 0.75, 0], 'starting'),
  p('relay_s', 'Relay S terminal, R/LB', 'relay_s', 'elec.starter_relay', [0.5, 0.3, 0.5], 'starting'),
  p('starter', 'Starter stud', 'starter', 'eng.starter', [0.5, 0.95, 0.5], 'starting'),
  p('clutch_in', 'Clutch switch, key side', 'clutch_in', 'elec.clutch_switch', [0.5, 1, 1], 'starting'),
  p('clutch_out', 'Clutch switch, relay side', 'clutch_out', 'elec.clutch_switch', [0.5, 1, 0], 'starting'),
  p('alt_b', 'Alternator B+, BK/O', 'alt_b', 'eng.alt.alternator', [0.5, 0.8, 0], 'charging'),
  p('alt_s', 'Alternator stator, W/BK', 'alt_s', 'eng.alt.alternator', [0.5, 0.3, 0], 'charging'),
  p('reg_s', 'Regulator turn-on, LG/R', 'reg_s', 'elec.c610', [0.5, 1, 0.5], 'charging'),
  p('choke', 'Choke heater, W/BK', 'choke', 'eng.carb.choke_cap', [0, 0.5, 0.5], 'charging'),
  p('c321_20', 'C321 RUN, W/LB', 'c321_20', 'elec.c321', [0.5, 1, 1], 'ignition'),
  p('c321_32', 'C321 START, R/LB', 'c321_32', 'elec.c321', [0.5, 1, 0], 'ignition'),
  p('c323_144', 'C323 pickup, O/Y', 'c323_144', 'elec.c323', [0.2, 1, 1], 'ignition'),
  p('c323_147', 'C323 pickup, P/LB', 'c323_147', 'elec.c323', [0.8, 1, 1], 'ignition'),
  p('c323_60', 'C323 ground, BK/LG', 'c323_60', 'elec.c323', [0.2, 1, 0], 'ignition'),
  p('c323_11', 'C323 coil, DG/Y', 'c323_11', 'elec.c323', [0.8, 1, 0], 'ignition'),
  p('coil+', 'Coil BATT, R/LG', 'coil+', 'eng.ign.coil_connector', [0.5, 1, 1], 'ignition'),
  p('coil-', 'Coil TACH, DG/Y', 'coil-', 'eng.ign.coil_connector', [0.5, 1, 0], 'ignition'),
  p('tfi+', 'Coil BATT, W/LB', 'tfi+', 'eng.tfi.coil', [0.5, 1, 0.8], 'ignition'),
  p('tfi-', 'Coil TACH, DG/Y', 'tfi-', 'eng.tfi.coil', [0.5, 1, 0.2], 'ignition'),
  p('tfi_3', 'TFI run, W/LB', 'tfi_3', 'eng.tfi.module_plug', [0.5, 0.65, 0], 'ignition'),
  p('tfi_4', 'TFI start, R/LB', 'tfi_4', 'eng.tfi.module_plug', [0.5, 0.35, 0], 'ignition'),
  p('tfi_1', 'TFI ground, BK', 'tfi_1', 'eng.tfi.module_plug', [0.5, 1, 0], 'ignition'),
  p('sw_2', 'Switch supply, R', 'sw_2', 'elec.selector_switch', [0.5, 1, 1], 'tank'),
  p('valve', 'Valve feed, BR/W', 'valve', 'fuel.selector_valve', [0.5, 1, 1], 'tank'),
  p('valve_g', 'Valve ground, BK', 'valve_g', 'fuel.selector_valve', [0.5, 1, 0], 'tank'),
  p('front_sender', 'Front sender, DB/Y', 'front_sender', 'fuel.mid_tank.sender', [0.5, 1, 0.5], 'tank'),
  p('rear_sender', 'Rear sender, Y/LB', 'rear_sender', 'fuel.aft_tank.sender', [0.5, 1, 0.5], 'tank'),
  v('vac_manifold', 'Intake manifold', 'eng.manifold.intake', [0.4, 1, 0.5]),
  v('vac_advance', 'Vacuum advance hose', 'eng.ign.vacuum_advance', [0.5, 1, 0.5]),
  v('vac_booster', 'Booster hose', 'brakes.check_valve', [0.5, 1, 0.5]),
  v('vac_pcv', 'PCV hose', 'eng.top.pcv_valve', [0.5, 1, 0.5]),
  v('vac_pulldown', 'Choke pulldown', 'eng.carb.pulldown', [0.5, 1, 0.5]),
];

export const vacuumSources: VacuumSource[] = [
  { net: 'vac_manifold', kind: 'manifold', parts: ['eng.manifold.intake'] },
  // Which kind of port the YFA gives the distributor is not published; ported is usual.
  { net: 'vac_advance', kind: 'ported', parts: ['eng.ign.vacuum_hose'] },
  { net: 'vac_booster', kind: 'manifold', parts: ['brakes.vacuum_hose'], holds: true },
  { net: 'vac_pcv', kind: 'manifold', parts: ['eng.top.pcv_hose'] },
  { net: 'vac_pulldown', kind: 'manifold', parts: ['eng.carb.pulldown'] },
];
