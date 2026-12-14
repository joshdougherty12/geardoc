// The vehicle registry: modules and vehicles that hang together, mods, and what
// GearDoc works out from them (circuits and meter readings, faults, bolt maps, prep lists).

import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import { test } from 'node:test';
import { absentIds, fits, standardBuild } from '../src/registry/build.ts';
import { modules, modulesOf, vehicles } from '../src/registry/catalog.ts';
import { joinManifests, splitSpec } from '../src/registry/split.ts';
import { boltMap, boltSize, facing, mappable, PAGE, tiles, trace } from '../src/sim/boltmap.ts';
import { circuitOfWire, circuitsOf } from '../src/sim/circuits.ts';
import { netVolts, readingText, readOhms, readVolts, vacuumAt } from '../src/sim/electrics.ts';
import { buildIndex, resolve } from '../src/sim/model.ts';
import { prepCsv, prepList, prepMarkdown, toolFor } from '../src/sim/prep.ts';
import { isGone } from '../src/sim/shop.ts';
import { guideSteps } from '../src/sim/walkthrough.ts';

const read = (path) => JSON.parse(readFileSync(new URL(`../${path}`, import.meta.url), 'utf8'));
const spec = read('spec/generated/1986_ford_f150_4wd.json');
const manifestOf = (id) => read(`src/registry/manifests/${id}.json`);

/** A vehicle the way the app loads it. */
const load = (vehicle) => joinManifests(modulesOf(vehicle).map((module) => manifestOf(module.id)));

/** Each vehicle with its spec, its parts and its electrics. */
const fleet = vehicles.map((vehicle) => {
  const spec = read(`spec/generated/${vehicle.id}.json`);
  const index = buildIndex(load(vehicle));
  const known = (id) => !!resolve(index, id);
  const { elements, ground } = vehicle.electrics;
  const first = Object.fromEntries(vehicle.circuits.flatMap((circuit) => (circuit.choices ? [[circuit.id, circuit.choices[0].id]] : [])));
  /** Every part of a build in place, nothing broken. */
  const sound = (build = standardBuild(vehicle), more = {}) => {
    const world = { removed: new Set(), bench: null, absent: absentIds(vehicle, build) };
    return {
      key: 'OFF',
      running: false,
      turning: false,
      crank: 0.2,
      choice: (circuit) => first[circuit],
      fitted: (ids) => ids.every((id) => known(id) && !isGone(index, world, id)),
      opened: new Set(),
      ohms: new Map(),
      ...more,
    };
  };
  const netOf = (id) => {
    const point = vehicle.testPoints.find((each) => each.id === id);
    assert.ok(point, `${vehicle.id}: test point '${id}'`);
    return point.net;
  };
  return { vehicle, spec, index, known, elements, ground, sound, netOf };
});
/** A test that every vehicle has to pass. */
const forEach = (name, check) => {
  for (const each of fleet) test(`${each.vehicle.id}: ${name}`, () => check(each));
};
const [{ vehicle: f150, index, known, elements, ground, sound, netOf }] = fleet;

// ------------------------------------------------------------------ modules and vehicles

forEach('cutting the spec into modules and joining them again loses nothing', ({ vehicle, spec }) => {
  const joined = joinManifests(splitSpec(spec, modulesOf(vehicle)));
  for (const key of ['fasteners', 'threadedParts', 'wires', 'connectors', 'modulePinout', 'vacuumLines', 'jobs', 'dimensions', 'supplies']) {
    assert.equal(joined[key].length, spec[key].length, key);
  }
  assert.deepEqual(new Set(Object.keys(joined.sequences)), new Set(Object.keys(spec.sequences)));
  assert.deepEqual(new Set(Object.keys(joined.blockers)), new Set(Object.keys(spec.blockers)));
  const ids = (nodes) => nodes.flatMap((node) => [node.id, ...ids(node.children)]).sort();
  assert.deepEqual(ids(joined.partTree), ids(spec.partTree));
  assert.deepEqual(
    joined.jobs.map((job) => job.id),
    spec.jobs.map((job) => job.id),
  );
});

forEach('the manifests on disk are the ones the spec gives', ({ vehicle, spec }) => {
  for (const manifest of splitSpec(spec, modulesOf(vehicle))) assert.deepEqual(manifestOf(manifest.id), JSON.parse(JSON.stringify(manifest)), manifest.id);
});

forEach('it loads, and every model it names is built', ({ vehicle }) => {
  const listed = modulesOf(vehicle);
  assert.ok(load(vehicle).partTree.length > 0);
  assert.equal(listed[0].kind, 'chassis');
  const grouped = vehicle.groups.flat();
  assert.deepEqual([...grouped].sort(), [...new Set(listed.flatMap((module) => module.models))].sort(), "every module's model is in a group");
  for (const model of grouped) assert.ok(existsSync(new URL(`../public/models/${model}.glb`, import.meta.url)), model);
});

forEach('its modules name only parts that exist', ({ vehicle, spec, known }) => {
  // A module may also claim a family of dimensions that no part is named for.
  const measured = (id) => spec.dimensions.some((each) => each.id.startsWith(`${id}.`)) || spec.wires.some((each) => each.id.startsWith(`${id}.`));
  for (const module of modulesOf(vehicle)) {
    for (const id of module.owns) assert.ok(known(id) || measured(id), `${module.id}: ${id}`);
    for (const id of [...(module.kinematicNodes ?? []), ...(module.housings ?? []), ...(module.benches ?? []).map((bench) => bench.root)]) {
      assert.ok(known(id), `${module.id}: ${id}`);
    }
  }
});

test('a second vehicle can share modules: the same truck without its options', () => {
  const other = { ...f150, id: 'fixture', powertrain: f150.powertrain.filter((id) => id !== 'ford_1986_stock_options') };
  const loaded = load(other);
  const there = buildIndex(loaded);
  assert.ok(there.parts.has('eng.block'));
  assert.ok(there.parts.has('eng.carb.main_body'));
  assert.ok(!there.parts.has('eng.smog.pump'));
  assert.ok(!loaded.jobs.some((job) => job.id === 'air_pump'));
});

test('a part that hangs on a module the vehicle has not got is an error', () => {
  const parts = modulesOf(f150).map((module) => manifestOf(module.id));
  assert.throws(() => joinManifests(parts.filter((manifest) => manifest.id !== 'ford_300_i6')), /no module of the vehicle has/);
});

// ------------------------------------------------------------------ mods

forEach('mods name parts that exist', ({ vehicle, known }) => {
  for (const mod of vehicle.mods) for (const id of [...mod.adds, ...mod.drops]) assert.ok(known(id), `${mod.id}: ${id}`);
});

test('each truck has one ignition', () => {
  const standard = standardBuild(f150);
  const now = absentIds(f150, standard);
  assert.ok(now.has('eng.tfi') && !now.has('eng.ign.distributor'));
  const stock = absentIds(f150, { ...standard, duraspark2: false });
  assert.ok(!stock.has('eng.tfi') && stock.has('eng.ign.distributor') && stock.has('elec.ign_module'));
});

test('a part that is not fitted counts as off, with everything under it', () => {
  const world = { removed: new Set(), bench: null, absent: absentIds(f150, standardBuild(f150)) };
  assert.ok(isGone(index, world, 'eng.tfi.module'));
  assert.ok(isGone(index, world, 'eng.smog.pump'));
  assert.ok(!isGone(index, world, 'eng.ign.distributor'));
});

forEach('jobs and symptoms that need a mod name one that exists', ({ vehicle, spec }) => {
  const ids = new Set(vehicle.mods.map((mod) => mod.id));
  for (const thing of [...spec.jobs, ...vehicle.symptoms]) for (const need of thing.build ?? []) assert.ok(ids.has(need.replace(/^-/, '')), `${thing.id}: ${need}`);
});

test('the distributor job follows the ignition fitted', () => {
  const standard = standardBuild(f150);
  const named = (build) => spec.jobs.filter((job) => job.id.startsWith('distributor') && fits(f150, build, job.build)).map((job) => job.id);
  assert.deepEqual(named(standard), ['distributor']);
  assert.deepEqual(named({ ...standard, duraspark2: false }), ['distributor_tfi']);
  // A job both share leaves out the steps about parts the truck has not got.
  const belts = spec.jobs.find((job) => job.id === 'drive_belts');
  const count = (build) => guideSteps(index, belts, 'off', absentIds(f150, build)).filter((step) => step.action === 'remove').length;
  assert.equal(count({ ...standard, air_delete: false }), count(standard) + 1);
});

// ------------------------------------------------------------------ circuits

forEach('circuits, test points and faults name parts that exist', ({ vehicle, spec, known }) => {
  for (const circuit of vehicle.circuits) for (const { id } of circuit.components) assert.ok(known(id), `${circuit.id}: ${id}`);
  const ids = new Set(vehicle.circuits.map((circuit) => circuit.id));
  const nets = new Set(vehicle.electrics.elements.flatMap(({ a, b }) => [a, b]));
  const sources = new Set(vehicle.vacuum.map((source) => source.net));
  for (const point of vehicle.testPoints) {
    assert.ok(known(point.part), `${point.id}: ${point.part}`);
    for (const each of point.circuits) assert.ok(ids.has(each), `${point.id}: ${each}`);
    assert.ok((point.kind === 'vacuum' ? sources : nets).has(point.net), `${point.id}: net ${point.net}`);
  }
  for (const element of vehicle.electrics.elements) for (const id of element.parts ?? []) assert.ok(known(id), `${element.id}: ${id}`);
  for (const source of vehicle.vacuum) for (const id of source.parts) assert.ok(known(id), `${source.net}: ${id}`);
  for (const wire of spec.wires) assert.ok(circuitOfWire(vehicle.circuits, wire.id), wire.id);
});

test('a part knows its circuits', () => {
  assert.ok(circuitsOf(f150.circuits, index, 'eng.ign.coil').includes('ignition'));
  assert.ok(circuitsOf(f150.circuits, index, 'elec.harness.chg_w36').includes('charging'));
});

const volts = (state, red, black = 'bat-') => readVolts(elements, state, ground, netOf(red), netOf(black)).value;
const ohms = (state, red, black) => readOhms(elements, state, ground, netOf(red), netOf(black));

test('the meter reads what a sound truck gives', () => {
  const off = sound();
  const on = sound(undefined, { key: 'RUN' });
  const cranking = sound(undefined, { key: 'START', turning: true });
  const idling = sound(undefined, { key: 'RUN', running: true, turning: true });
  const between = (value, low, high, what) => assert.ok(value >= low && value <= high, `${what}: ${value}`);
  between(volts(off, 'bat+'), 12.5, 12.7, 'battery');
  assert.equal(readingText(readVolts(elements, off, ground, netOf('coil+'), 'bat-')).figure, '0.0');
  between(volts(on, 'coil+'), 5, 8, 'coil BATT, RUN');
  between(volts(on, 'c321_20'), 11.5, 12.7, 'module feed');
  between(volts(cranking, 'coil+'), 8, 12.6, 'coil BATT, START');
  between(volts(cranking, 'relay_m'), 8, 12.6, 'starter stud');
  between(volts(idling, 'bat+'), 13.5, 14.8, 'charging');
  between(volts(idling, 'alt_s'), 6, 8, 'stator');
  const ground60 = ohms(off, 'c323_60', 'block');
  between(ground60.value, 0.2, 1, 'module ground');
  between(ohms(off, 'c323_144', 'c323_147').value, 400, 1000, 'pickup');
  between(ohms(off, 'front_sender', 'bat-').value, 10, 73, 'front sender');
  assert.equal(ohms(on, 'coil+', 'bat-').kind, 'live');
});

test('taking a wire off, or leaving the key off, shows on the meter', () => {
  const on = sound(undefined, { key: 'RUN' });
  const bare = { ...on, fitted: (ids) => !ids.includes('elec.harness.ign_w20') && on.fitted(ids) };
  assert.ok(volts(bare, 'c321_20') < 1);
  assert.equal(ohms({ ...sound(), fitted: (ids) => !ids.includes('eng.ign.stator') && on.fitted(ids) }, 'c323_144', 'c323_147').kind, 'open');
});

test('with Duraspark II left off, the TFI circuit carries the ignition', () => {
  const stock = sound({ ...standardBuild(f150), duraspark2: false }, { key: 'RUN' });
  assert.ok(volts(stock, 'tfi_3') > 11.5);
  assert.ok(volts(stock, 'tfi+') > 11.5);
  assert.ok(volts(sound(undefined, { key: 'RUN' }), 'tfi_3') < 0.5);
  const primary = ohms({ ...stock, key: 'OFF' }, 'tfi+', 'tfi-').value;
  assert.ok(primary >= 0.3 && primary <= 1.0, `coil primary ${primary}`);
});

test('the vacuum gauge reads what the engine makes', () => {
  const idle = { running: true, turning: true, throttle: 0, crank: 0, leak: 0, fitted: () => true, opened: new Set() };
  const at = (net, state) => vacuumAt(f150.vacuum.find((source) => source.net === net), state);
  assert.ok(at('vac_manifold', idle) >= 18 && at('vac_manifold', idle) <= 21);
  assert.equal(at('vac_advance', idle), 0);
  assert.ok(at('vac_advance', { ...idle, throttle: 0.3 }) > 5);
  assert.equal(at('vac_booster', { ...idle, fitted: () => false }), 0);
  assert.ok(at('vac_manifold', { ...idle, leak: 7 }) < 14);
});

forEach('every fault can be found: its job is there, and a check tells it from a sound vehicle', ({ vehicle, spec, known, elements, ground, sound, netOf }) => {
  const standard = standardBuild(vehicle);
  const elementIds = new Set(elements.map((element) => element.id));
  const benches = new Set(modulesOf(vehicle).flatMap((module) => (module.benches ?? []).map((bench) => bench.root)));
  for (const symptom of vehicle.symptoms) {
    const build = { ...standard, ...Object.fromEntries((symptom.build ?? []).map((need) => [need.replace(/^-/, ''), !need.startsWith('-')])) };
    const job = spec.jobs.find((each) => each.id === symptom.job);
    assert.ok(job, `${symptom.id}: job '${symptom.job}'`);
    assert.ok(fits(vehicle, build, job.build), `${symptom.id}: job '${symptom.job}' does not apply to the build`);
    for (const id of symptom.culprits) assert.ok(known(id), `${symptom.id}: ${id}`);
    for (const check of symptom.checks) for (const id of check.show ?? []) assert.ok(known(id), `${symptom.id}: ${id}`);
    for (const check of symptom.checks) if (check.bench) assert.ok(benches.has(check.bench), `${symptom.id}: bench '${check.bench}'`);
    for (const id of [...(symptom.fault.opened ?? []), ...Object.keys(symptom.fault.ohms ?? {})]) {
      // A reading, or what a driven fault does, stands for an opened id that is neither.
      assert.ok(elementIds.has(id) || known(id) || id === 'tfi_stator', `${symptom.id}: opened '${id}'`);
    }
    const fault = { opened: new Set(symptom.fault.opened), ohms: new Map(Object.entries(symptom.fault.ohms ?? {})) };
    let told = false;
    for (const check of symptom.checks) {
      if (!check.mode) {
        told ||= !!check.result || !!symptom.fault.drive;
        continue;
      }
      if (check.mode === 'vac') {
        const source = vehicle.vacuum.find((each) => each.net === check.vac);
        const state = { running: true, turning: true, throttle: 0, crank: 0, leak: 0, fitted: () => true, opened: new Set() };
        told ||= Math.abs(vacuumAt(source, state) - vacuumAt(source, { ...state, leak: symptom.fault.leak ?? 0, opened: fault.opened })) > 3;
        continue;
      }
      const cranks = !symptom.fault.drive?.includes('no_crank');
      const running = !!check.run;
      const state = sound(build, { key: check.key ?? (running ? 'RUN' : 'OFF'), running, turning: running || (check.key === 'START' && cranks), ...(check.choices ? { choice: (circuit) => check.choices[circuit] ?? sound().choice(circuit) } : {}) });
      const reading = (each) => readingText((check.mode === 'V' ? readVolts : readOhms)(elements, each, ground, netOf(check.red), netOf(check.black)));
      told ||= reading(state).figure !== reading({ ...state, ...fault }).figure;
    }
    assert.ok(told, `${symptom.id}: no check tells it from a sound truck`);
  }
});

forEach('each check that names a figure reads inside it on a sound vehicle', ({ vehicle, elements, ground, sound, netOf }) => {
  // "12 V", "5 to 8 V", "Over 9 V", "Under 1 Ω", "0.3 to 1.0 Ω"
  const standard = standardBuild(vehicle);
  for (const symptom of vehicle.symptoms) {
    const build = { ...standard, ...Object.fromEntries((symptom.build ?? []).map((need) => [need.replace(/^-/, ''), !need.startsWith('-')])) };
    for (const check of symptom.checks) {
      if (check.mode !== 'V' && check.mode !== 'Ω') continue;
      const running = !!check.run;
      const state = sound(build, { key: check.key ?? (running ? 'RUN' : 'OFF'), running, turning: running || check.key === 'START', ...(check.choices ? { choice: (circuit) => check.choices[circuit] ?? sound().choice(circuit) } : {}) });
      const reading = (check.mode === 'V' ? readVolts : readOhms)(elements, state, ground, netOf(check.red), netOf(check.black));
      const figures = [...check.good.matchAll(/\d+(?:\.\d+)?/g)].map(Number);
      if (figures.length === 0) continue;
      assert.notEqual(reading.kind, 'open', `${symptom.id}: ${check.text}`);
      assert.notEqual(reading.kind, 'live', `${symptom.id}: ${check.text}`);
      const [low, high] = /^over/i.test(check.good)
        ? [figures[0], Infinity]
        : /^under/i.test(check.good)
          ? [-figures[0], figures[0]]
          : figures.length > 1
            ? figures
            : [figures[0] * 0.92, figures[0] * 1.08];
      assert.ok(reading.value >= low && reading.value <= high, `${symptom.id}: ${check.text}: ${reading.value} against "${check.good}"`);
    }
  }
});

test('the solver agrees with a divider worked by hand', () => {
  const parts = [
    { id: 'cell', a: 'p', b: 'g', ohms: 1, emf: () => 12 },
    { id: 'r1', a: 'p', b: 'm', ohms: 3 },
    { id: 'r2', a: 'm', b: 'g', ohms: 2 },
  ];
  const state = { key: 'OFF', running: false, turning: false, crank: 0, choice: () => 'front', fitted: () => true, opened: new Set(), ohms: new Map() };
  const found = netVolts(parts, state, 'g');
  assert.ok(Math.abs(found.get('m') - 4) < 1e-3);
  assert.ok(Math.abs(found.get('p') - 10) < 1e-3);
});

// ------------------------------------------------------------------ bag and tag

const CUBE = (() => {
  // A 100 by 60 mm plate, 10 mm thick, as triangles (metres), lying flat.
  const [x0, x1, y0, y1, z0, z1] = [0, 0.1, 0, 0.01, 0, 0.06];
  const quad = (a, b, c, d) => [...a, ...b, ...c, ...a, ...c, ...d];
  return Float32Array.from([
    ...quad([x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]),
    ...quad([x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1]),
  ]);
})();

test('a bolt map is full size, with the holes where the bolts are', () => {
  const spots = [
    [0.01, 0.01],
    [0.09, 0.01],
    [0.09, 0.05],
    [0.01, 0.05],
  ];
  const map = boltMap(
    spots.map(([x, z], i) => ({ id: `b${i}`, at: [x, 0.01, z], out: [0, 1, 0] })),
    CUBE,
  );
  assert.equal(map.holes.length, 4);
  const span = (key) => Math.max(...map.holes.map((hole) => hole[key])) - Math.min(...map.holes.map((hole) => hole[key]));
  assert.ok(Math.abs(span('x') - 80) < 0.2, `x ${span('x')}`);
  assert.ok(Math.abs(span('y') - 40) < 0.2, `y ${span('y')}`);
  const loop = map.outline[0];
  const wide = Math.max(...loop.map(([x]) => x)) - Math.min(...loop.map(([x]) => x));
  assert.ok(Math.abs(wide - 100) <= 2, `outline ${wide}`);
  assert.equal(tiles(map).length, 1);
  assert.equal(tiles({ width: PAGE[0] * 2.5, height: 100 }).length, 3);
});

test('bolts that face different ways go on different maps', () => {
  const bolt = (id, out) => ({ id, at: [0, 0, 0], out });
  const lots = facing([bolt('a', [0, 1, 0]), bolt('b', [0, 1, 0.1]), bolt('c', [1, 0, 0])]);
  assert.deepEqual(
    lots.map((lot) => lot.map((each) => each.id)),
    [['a', 'b'], ['c']],
  );
  assert.ok(trace(Uint8Array.from([0, 0, 0, 0, 1, 0, 0, 0, 0]), 3, 3).length === 1);
});

test('hole labels carry the thread and length the reference prints, and nothing it does not', () => {
  assert.deepEqual(boltSize('1/4-20 × 5/8 in'), { thread: '1/4-20', length: '5/8 in' });
  assert.deepEqual(boltSize('M8 × 1.25 × 38'), { thread: 'M8 × 1.25', length: '38 mm' });
  assert.deepEqual(boltSize('Not published'), { thread: '', length: '' });
  assert.ok(mappable(index, ['eng.oil.pan']).includes('eng.oil.pan.screw'));
  assert.ok(!mappable(index, ['eng.ign.distributor']).includes('eng.ign.coil_bracket.bolt'));
});

// ------------------------------------------------------------------ prep list

test('a prep list holds the tools, fluids, sealants and gaskets of its jobs', () => {
  const job = (id) => spec.jobs.find((each) => each.id === id);
  const absent = absentIds(f150, standardBuild(f150));
  const sections = prepList(index, spec, [job('water_pump')], absent);
  const texts = (kind) => sections.find((each) => each.kind === kind)?.items.map((item) => item.text) ?? [];
  assert.ok(texts('fluid').some((text) => /coolant/i.test(text)));
  assert.ok(texts('sealant').some((text) => /sealer/i.test(text)));
  assert.ok(texts('part').some((text) => /gasket/i.test(text)));
  assert.ok(texts('tool').some((text) => /torque wrench/i.test(text)));
  const two = prepList(index, spec, [job('water_pump'), job('thermostat')], absent);
  const coolant = two.find((each) => each.kind === 'fluid').items.filter((item) => /coolant/i.test(item.text));
  assert.equal(coolant.length, 1, 'shared supplies are listed once');
  assert.match(prepMarkdown('Saturday', two), /^# Saturday/);
  assert.match(prepMarkdown('Saturday', two), /- \[ \] /);
  const rows = prepCsv(two).trim().split('\n');
  assert.ok(rows.length > 4);
  assert.equal(toolFor({ size: '3/8-16 × 1 in', label: 'Bolt' }), 'Socket 9/16 in');
});

forEach('every job makes a prep list', ({ vehicle, spec, index }) => {
  for (const build of [standardBuild(vehicle), Object.fromEntries(vehicle.mods.map((mod) => [mod.id, false]))]) {
    const absent = absentIds(vehicle, build);
    for (const job of spec.jobs) if (fits(vehicle, build, job.build)) assert.doesNotThrow(() => prepList(index, spec, [job], absent), job.id);
  }
});

forEach('supplies and hoses name parts that exist', ({ spec, known }) => {
  for (const row of spec.supplies) for (const id of row.when) assert.ok(known(id), `${row.id}: ${id}`);
  for (const line of spec.vacuumLines) assert.ok(known(line.id), line.id);
});
