// The app's own rules engine (src/sim), run under Node against the generated spec.
// Node strips the TypeScript types; the modules import nothing but each other.

import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { buildIndex, looseningOrder, memberId, resolve, tighteningOrder } from '../src/sim/model.ts';
import { searchJobs } from '../src/sim/search.ts';
import { applyInstall, applyRemove, installReasons, isGone, isOn, removalReasons } from '../src/sim/shop.ts';
import { guideSteps, isReversible, orderedGroup, stepDone, torqueLines } from '../src/sim/walkthrough.ts';

const fleet = ['1986_ford_f150_4wd', '1969_ford_mustang_gt'].map((id) => {
  const spec = JSON.parse(readFileSync(new URL(`../spec/generated/${id}.json`, import.meta.url), 'utf8'));
  return { id, spec, index: buildIndex(spec) };
});
const [{ spec, index }] = fleet;

/** Takes an id off the way the app's batch button does: a group fastener by fastener, in order. */
function takeOff(index, state, id) {
  const ref = resolve(index, id);
  const ids = ref?.kind === 'group' ? looseningOrder(index, ref.group).map((seq) => memberId(ref.group.id, seq)) : [id];
  for (const each of ids) {
    const world = { removed: state.removed, bench: state.bench };
    if (isGone(index, world, each)) continue;
    const reasons = removalReasons(index, world, each);
    if (reasons.length) return { blocked: each, reasons };
    Object.assign(state, applyRemove(index, world, state.carriedBy, each, true));
  }
  return null;
}

function putBack(index, state, id) {
  const ref = resolve(index, id);
  const ids = ref?.kind === 'group' ? tighteningOrder(index, ref.group).map((seq) => memberId(ref.group.id, seq)) : [id];
  for (const each of ids) {
    const world = { removed: state.removed, bench: state.bench };
    if (isOn(index, world, each)) continue;
    const reasons = installReasons(index, world, state.carriedBy, each);
    if (reasons.length) return { blocked: each, reasons };
    Object.assign(state, applyInstall(index, world, state.carriedBy, each));
  }
  return null;
}

const describe = (problem) => `${problem.blocked}: ${problem.reasons.map((r) => `${r.kind} ${r.id ?? r.group?.id ?? ''}`).join(', ')}`;

for (const { id: vehicle, spec, index } of fleet) test(`${vehicle}: every job can be done and undone in order under the Shop Manual rules`, () => {
  for (const job of spec.jobs) {
    const state = { removed: new Set(), carriedBy: new Map(), bench: job.bench ?? null };
    const acked = new Set();
    for (const step of guideSteps(index, job, 'off')) {
      if (step.action === 'remove') {
        for (const id of step.ids) {
          const problem = takeOff(index, state, id);
          assert.equal(problem, null, problem && `${job.id} ${step.key}: ${describe(problem)}`);
        }
      }
      acked.add(step.key);
      assert.ok(stepDone(index, state, step, acked), `${job.id} ${step.key} should be done`);
    }
    const removedCount = state.removed.size;
    if (!job.steps.every((step) => step.action === 'show' || step.action === 'note')) {
      assert.ok(removedCount > 0, `${job.id} removed nothing`);
    }
    for (const step of guideSteps(index, job, 'on')) {
      if (step.action === 'install') {
        for (const id of step.ids) {
          const problem = putBack(index, state, id);
          assert.equal(problem, null, problem && `${job.id} reassembly ${step.key}: ${describe(problem)}`);
        }
      }
      acked.add(step.key);
      assert.ok(stepDone(index, state, step, acked), `${job.id} ${step.key} should be done`);
    }
    assert.deepEqual([...state.removed], [], `${job.id}: reassembly left parts off`);
  }
});

for (const { id: vehicle, spec, index } of fleet) test(`${vehicle}: a job says each step once, in a few words, with its torques on the way back`, () => {
  for (const job of spec.jobs) {
    for (const direction of ['off', 'on']) {
      const steps = guideSteps(index, job, direction);
      if (direction === 'off' || isReversible(job)) assert.ok(steps.length > 0, `${job.id} ${direction} has no steps`);
      const texts = steps.map((step) => `${step.text} ${step.ids}`);
      assert.equal(new Set(texts).size, texts.length, `${job.id} ${direction} says a step twice`);
      for (const step of steps) {
        if (step.action !== 'show') assert.ok(step.text.length <= 75, `${job.id}: "${step.text}" is long`);
        if (step.action !== 'install') continue;
        for (const line of torqueLines(index, step)) {
          assert.ok(line.standard || /\d/.test(line.torque), `${job.id}: ${line.label} has no figure: ${line.torque}`);
          assert.ok(line.label.length <= 60 && line.torque.length <= 70, `${job.id}: ${line.label}: ${line.torque} is long`);
        }
      }
    }
  }
});

test('head bolts go back in order, and shared steps are said once', () => {
  const head = guideSteps(index, index.jobs.get('head_gasket'), 'on');
  const bolts = head.find((step) => step.ids.includes('eng.head.casting.bolt'));
  assert.deepEqual(torqueLines(index, bolts).map((line) => line.label), ['Cylinder head bolts']);
  assert.equal(orderedGroup(index, bolts)?.id, 'eng.head.casting.bolt');
  // Two jobs that both need the coolant drained and the radiator out ask for each once.
  const pan = guideSteps(index, index.jobs.get('oil_pan'), 'off').map((step) => step.text);
  assert.equal(pan.filter((text) => text === 'Drain the coolant.').length, 1);
});

test('the engine cannot be pulled until everything in the way is off', () => {
  const world = { removed: new Set(), bench: null };
  const firsts = removalReasons(index, world, 'eng')
    .filter((reason) => reason.kind === 'first')
    .map((reason) => reason.id);
  for (const id of ['cooling.radiator', 'exhaust.inlet_pipe.flange_nut', 'eng.starter', 'body.hood', 'fuel.pump_hose', 'eng.mount_lh.stud_nut', 'elec.harness.ign_w16_coil']) {
    assert.ok(firsts.includes(id), `pulling the engine should wait for ${id}`);
  }
});

test('a part is held by its own fasteners, and an order-dependent group comes out in sequence', () => {
  const world = { removed: new Set(), bench: null };
  const held = removalReasons(index, world, 'eng.top.valve_cover');
  assert.ok(held.some((reason) => reason.kind === 'first' && reason.id === 'eng.air_cleaner'));
  const [first] = looseningOrder(index, index.groups.get('eng.head.casting.bolt'));
  const wrong = memberId('eng.head.casting.bolt', first === 1 ? 2 : 1);
  const outOfOrder = removalReasons(index, { removed: new Set(['eng.top.valve_cover']), bench: null }, wrong);
  assert.ok(outOfOrder.some((reason) => reason.kind === 'sequence' && reason.seq === first));
});

test('on the workbench, truck-only blockers and parts outside the bench do not count', () => {
  const truck = removalReasons(index, { removed: new Set(), bench: null }, 'eng.oil.pan');
  assert.ok(truck.some((reason) => reason.id === 'eng.starter'));
  const bench = removalReasons(index, { removed: new Set(['eng.oil.pan.screw.01']), bench: 'eng' }, 'eng.oil.pan');
  assert.ok(!bench.some((reason) => reason.id === 'eng.starter'));
  // An engine pulled from the truck is whole on the bench.
  assert.equal(isGone(index, { removed: new Set(['eng']), bench: 'eng' }, 'eng.oil.pan'), false);
  assert.equal(isGone(index, { removed: new Set(['eng']), bench: null }, 'eng.oil.pan'), true);
});

test('parts that come off with another go back on with it', () => {
  let state = { removed: new Set(['eng.head.casting.bolt.01']), carriedBy: new Map(), bench: 'eng' };
  state = { ...state, ...applyRemove(index, state, state.carriedBy, 'eng.head.casting', true) };
  assert.ok(state.removed.has('eng.manifold'));
  assert.equal(state.carriedBy.get('eng.manifold'), 'eng.head.casting');
  const alone = installReasons(index, state, state.carriedBy, 'eng.manifold');
  assert.ok(alone.some((reason) => reason.kind === 'carried'));
  state = { ...state, ...applyInstall(index, state, state.carriedBy, 'eng.head.casting') };
  assert.ok(!state.removed.has('eng.manifold'));
});

test('the brief\'s example searches find their jobs first', () => {
  const expect = {
    'Valve cover gasket': 'valve_cover_gasket',
    'Pull engine': 'engine_removal',
    'Remove NP435 transmission': 'transmission',
    'Head gasket replacement': 'head_gasket',
    'Duraspark II wiring': 'duraspark_wiring',
    'Front wheel bearings': 'front_wheel_bearings_lh',
    'Rear 8.8 diff service': 'rear_diff_service',
  };
  for (const [query, id] of Object.entries(expect)) {
    assert.equal(searchJobs(spec.jobs, query)[0]?.job.id, id, query);
  }
  assert.deepEqual(searchJobs(spec.jobs, 'zzz'), []);
});
