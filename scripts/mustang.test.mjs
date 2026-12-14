// The Mustang's live simulation (src/sim/drivetrains/mustang.ts), checked against its reference.

import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { bankOf, gearSpeeds, mustangDrivetrain, TOPLOADER_PRINTED, valveAt } from '../src/sim/drivetrains/mustang.ts';
import { loopAround } from '../src/sim/loop.ts';
import {
  advance,
  crankpin,
  DEFAULT_CONTROLS,
  DEG,
  engagedGear,
  firing,
  flash,
  GEARS,
  pinHeight,
  restState,
  rodLean,
  rotor,
  run,
  settled,
  shiftTarget,
  sinceFiring,
  strokeAt,
  telemetry,
  valveLift,
} from '../src/sim/powertrain.ts';

const spec = JSON.parse(readFileSync(new URL('../spec/generated/1969_ford_mustang_gt.json', import.meta.url), 'utf8'));
const dim = (id) => {
  const row = spec.dimensions.find((each) => each.id === id);
  assert.equal(typeof row?.value, 'number', `dimension ${id}`);
  return row.value;
};
const car = mustangDrivetrain(dim);
const G = car.engine;
const ORDER = [1, 3, 7, 2, 6, 5, 4, 8];
const START = DEFAULT_CONTROLS;
const near = (a, b, tolerance, message) => assert.ok(Math.abs(a - b) <= tolerance, `${message}: ${a} vs ${b}`);

/** Runs the clock until the sliding parts reach what the controls ask for. */
function settle(state, controls) {
  for (let i = 0; i < 600 && !settled(car, state, controls); i++) state = advance(car, state, controls, 0, 1 / 60);
  assert.ok(settled(car, state, controls), 'shift settles');
  return state;
}

test('the eight cylinders fire 90 degrees apart, in the 351W order', () => {
  ORDER.forEach((cylinder, i) => {
    const crank = (i * 90 + 1) * DEG;
    assert.equal(firing(G, crank), cylinder);
    assert.equal(strokeAt(sinceFiring(G, cylinder, crank)), 'Power');
    assert.ok(flash(G, cylinder, crank) > 0.9);
  });
  assert.equal(firing(G, 721 * DEG), 1);
});

test('opposite cylinders share a crankpin, all the way round', () => {
  for (const crank of [0, 0.7, 2.2, 5.1, 9.9])
    for (const [right, left] of [[1, 5], [2, 6], [3, 7], [4, 8]]) {
      const [a, b] = [crankpin(G, right, crank), crankpin(G, left, crank)];
      near(a[0], b[0], 1e-9, `pins ${right} and ${left}, x`);
      near(a[1], b[1], 1e-9, `pins ${right} and ${left}, y`);
    }
});

test('each rod joins its crankpin to a piston pin on its own bore', () => {
  for (const cylinder of ORDER)
    for (const crank of [0, 1.3, 4.4, 8.8]) {
      const bank = G.bank(cylinder);
      assert.equal(bank < 0, bankOf(cylinder) === 'rh');
      const [x, y] = crankpin(G, cylinder, crank);
      const h = pinHeight(G, cylinder, crank);
      const [px, py] = [h * Math.sin(bank), h * Math.cos(bank)];
      near(Math.hypot(px - x, py - y), G.rod, 1e-9, `rod ${cylinder}`);
      // Positive lean takes the big end toward the engine's left.
      const lean = rodLean(G, cylinder, crank);
      near(px - x, -G.rod * Math.sin(lean - bank), 1e-9, `rod ${cylinder} leans`);
    }
});

test('the valves open when Ford says', () => {
  for (const side of ['rh', 'lh'])
    for (let i = 1; i <= 8; i++) {
      const { kind, cylinder } = valveAt(side, i);
      const at = (degrees) => valveLift(G, kind, cylinder, (degrees - sinceFiring(G, cylinder, 0)) * DEG);
      near(at(dim(`eng.${kind}_lobe_center`)), dim(`eng.${kind}_valve_lift`), 0.002, `${kind} ${cylinder} at full lift`);
      near(at(dim(`eng.${kind}_opens`) - 1), 0, 1e-9, `${kind} ${cylinder} shut before it opens`);
      near(at(dim(`eng.${kind}_closes`) + 1), 0, 1e-9, `${kind} ${cylinder} shut after it closes`);
    }
  assert.deepEqual(valveAt('rh', 1), { kind: 'intake', cylinder: 1 });
  assert.deepEqual(valveAt('lh', 1), { kind: 'exhaust', cylinder: 5 });
  assert.deepEqual(valveAt('lh', 8), { kind: 'intake', cylinder: 8 });
});

test('the rotor points at the tower of the cylinder that is firing', () => {
  ORDER.forEach((cylinder, i) => assert.equal(rotor(G, i * 90 * DEG).tower, cylinder));
});

test('the Toploader turns at the printed ratios', () => {
  const { out } = gearSpeeds(dim);
  for (const gear of ['1', '2', '3', '4']) near(1 / out[gear], TOPLOADER_PRINTED[gear], 0.01, `gear ${gear}`);
  near(-1 / out.R, TOPLOADER_PRINTED.R, 0.01, 'reverse');
});

test('every gear goes in, and the rear wheels follow', () => {
  let state = restState(car, START);
  for (const gear of [...GEARS, '4', 'R', '2', '1', '3', 'N']) {
    const controls = { ...START, gear };
    state = settle(state, controls);
    assert.equal(engagedGear(car.travel, state.shift), gear);
    const k = car.speeds(state.shift, controls);
    const expected = gear === 'N' ? 0 : ((gear === 'R' ? -1 : 1) * 12) / 39 / TOPLOADER_PRINTED[gear];
    near(k.rearCarrier, expected, 0.002, `rear wheels in ${gear}`);
    near(car.speeds(state.shift, { ...controls, mods: new Set(['axle_350']) }).rearCarrier, (k.rearCarrier * 39 * 10) / 12 / 35, 1e-9, '3.50 gears');
    assert.ok(k.counter < 0 && k.idler > 0, 'the cluster turns against the engine, the idler with it');
  }
});

test('the clutch cuts the gearbox off', () => {
  const controls = { ...START, gear: '2', clutchPressed: true };
  const state = settle(restState(car, START), controls);
  const k = car.speeds(state.shift, controls);
  assert.equal(k.input, 0);
  assert.equal(k.rearCarrier, 0);
});

test('idle, the gas and the speed control', () => {
  const running = (controls, seconds = 10, from = restState(car, controls)) => {
    let state = from;
    for (let t = 0; t < seconds; t += 1 / 60) state = run(car, state, controls, 1 / 60);
    return state;
  };
  const on = { ...START, power: 'run' };
  near(running(on).rpm, dim('eng.carb.spec.idle_speed'), 6, 'idle');
  const floored = running({ ...on, gas: 1 }, 3);
  assert.ok(floored.rpm <= car.road.redline && floored.rpm > car.road.redline - 150, `floored in neutral: ${floored.rpm}`);
  assert.equal(shiftTarget(car, { ...START, cruise: true }).throttle, 0, 'no speed control with the engine off');
  // Up to speed in fourth, then the speed control set and the pedal let go.
  let state = running({ ...on, gear: '1', gas: 1 }, 4);
  state = running({ ...on, gear: '2', gas: 1 }, 3, state);
  state = running({ ...on, gear: '3', gas: 0.5 }, 3, state);
  state = running({ ...on, gear: '4', gas: 0.5 }, 3, state);
  const set = Math.abs(telemetry(car, state, on).mph);
  state = running({ ...on, gear: '4', cruise: true }, 30, state);
  near(Math.abs(telemetry(car, state, on).mph), set, 2, 'the speed control holds its speed');
  assert.ok(state.shift.throttle > 0.02, 'with its servo on the throttle');
});

test('flat out through the gears it reaches 60 mph in about 8 s, and never passes the red line', () => {
  let controls = { ...START, power: 'run' };
  let state = restState(car, controls);
  for (let t = 0; t < 3; t += 1 / 120) state = run(car, state, controls, 1 / 120);
  controls = { ...controls, gear: '1', gas: 1 };
  const gears = ['1', '2', '3', '4'];
  let t = 0;
  while (telemetry(car, state, controls).mph < 60 && t < 20) {
    state = run(car, state, controls, 1 / 120);
    t += 1 / 120;
    const at = gears.indexOf(controls.gear);
    if (state.rpm > 5500 && state.shift.clutch === 0 && at < 3) controls = { ...controls, gear: gears[at + 1] };
    assert.ok(state.rpm <= car.road.redline, 'never past the red line');
  }
  near(t, 8, 1, '0-60 mph, seconds');
});

test('the air conditioning turns the compressor', () => {
  const on = settle(restState(car, START), { ...START, ac: true });
  near(car.speeds(on.shift, START).compressor, dim('eng.acc.crank_pulley.diameter') / dim('eng.acc.clutch_pulley.diameter'), 1e-9, 'clutch in');
  assert.equal(car.speeds(restState(car, START).shift, START).compressor, 0);
});

test('the read-out: in first at idle the car creeps, the shafts in step with the engine', () => {
  const controls = { ...START, power: 'run', gear: '1' };
  let state = restState(car, controls);
  for (let i = 0; i < 900; i++) state = run(car, state, controls, 1 / 60);
  const t = telemetry(car, state, controls);
  near(t.rpm, dim('eng.carb.spec.idle_speed'), 40, 'about idle');
  assert.equal(t.gear, '1');
  near(t.driveshaftRpm, state.rpm / 2.32, 1, 'driveshaft');
  near(t.rearWheelRpm, state.rpm / 2.32 / 3.25, 0.5, 'rear wheels');
  near(t.mph, ((state.rpm / 2.32 / 3.25) * Math.PI * dim('road.tire_diameter') * 60) / 63360, 0.05, 'road speed');
});

test('a chain round two sprockets keeps its length and its place', () => {
  const loop = loopAround(dim('eng.layout.cam_centre_distance'), 1.2533, 2.5067);
  near(loop.length, dim('eng.chain_length'), 0.05, 'the timing chain');
  for (let i = 0; i < 200; i++)
    for (const out of [-0.1, 0.12]) {
      const along = (loop.length * i) / 200;
      const { u, w } = loop.at(along, out);
      const back = loop.to(u, w);
      const gap = Math.abs(back.along - along);
      near(Math.min(gap, loop.length - gap), 0, 1e-6, 'along');
      near(back.out, out, 1e-6, 'out');
    }
});
