// The live simulation's kinematics (src/sim/powertrain.ts), checked against the spec and the models' drawn pose.

import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import {
  advance as advanceIn,
  CRANKING_SECONDS,
  DEFAULT_CONTROLS,
  DEG,
  engagedGear as engagedIn,
  engagedRange,
  firing as firingIn,
  GEARS,
  pinHeight,
  RANGES,
  restState as restIn,
  rodLean,
  rotor as rotorIn,
  run as runIn,
  settled as settledIn,
  SLOW_RPM,
  sinceFiring as sinceIn,
  strokeAt,
  telemetry as telemetryIn,
  valveLift,
} from '../src/sim/powertrain.ts';
import { f150Drivetrain, gearRatio, LOW_RANGE, NP435_PRINTED, teethFrom } from '../src/sim/drivetrains/f150.ts';
import { steeringGeometry, steeringPose } from '../src/sim/steering.ts';

const spec = JSON.parse(readFileSync(new URL('../spec/generated/1986_ford_f150_4wd.json', import.meta.url), 'utf8'));
const dim = (id) => {
  const row = spec.dimensions.find((each) => each.id === id);
  assert.equal(typeof row?.value, 'number', `dimension ${id}`);
  return row.value;
};
const teeth = teethFrom(dim);
const f150 = f150Drivetrain(dim);
const G = f150.engine;
const { idle: IDLE, redline: REDLINE, cranking: CRANKING } = f150.road;
const STEER_LOCK = f150.steering.lock;
const FIRING_ORDER = G.firingOrder;
const advance = (state, controls, dCrank, dt) => advanceIn(f150, state, controls, dCrank, dt);
const run = (state, controls, dt) => runIn(f150, state, controls, dt);
const settled = (state, controls) => settledIn(f150, state, controls);
const restState = (controls) => restIn(f150, controls);
const telemetry = (state, controls) => telemetryIn(f150, state, controls);
const speeds = (shift) => f150.speeds(shift, DEFAULT_CONTROLS);
const engagedGear = (shift) => engagedIn(f150.travel, shift);
const firing = (crank) => firingIn(G, crank);
const rotor = (crank) => rotorIn(G, crank);
const sinceFiring = (cylinder, crank) => sinceIn(G, cylinder, crank);
const near = (a, b, tolerance, message) => assert.ok(Math.abs(a - b) <= tolerance, `${message}: ${a} vs ${b}`);

/** Runs the clock until the sliding parts reach what the controls ask for. */
function settle(state, controls) {
  for (let i = 0; i < 400 && !settled(state, controls); i++) state = advance(state, controls, 0, 1 / 60);
  assert.ok(settled(state, controls), 'shift settles');
  return state;
}

/** Lets time go by, a sixtieth of a second at a time. */
function wait(state, controls, seconds) {
  for (let t = 0; t < seconds; t += 1 / 60) state = run(state, controls, 1 / 60);
  return state;
}

test('tooth counts give the printed NP435 ratios', () => {
  for (const gear of ['1', '2', '3', '4', 'R']) {
    near(Math.abs(gearRatio(teeth, gear)), NP435_PRINTED[gear], 0.006, `gear ${gear}`);
  }
  assert.ok(gearRatio(teeth, 'R') < 0, 'reverse turns the output backward');
  // Low range as VEHICLE_SPEC prints it, and as the planetary is drawn (1 + ring/sun).
  const printed = readFileSync(new URL('../docs/VEHICLE_SPEC.md', import.meta.url), 'utf8').match(/low range (\d\.\d\d):1/);
  assert.equal(Number(printed?.[1]), LOW_RANGE);
  near(1 + dim('tcase.layout.ring_teeth') / dim('tcase.layout.sun_teeth'), LOW_RANGE, 0.005, 'planetary as drawn');
});

test('firing order 1-5-3-6-2-4 at 120° intervals, rotor on the firing tower', () => {
  for (let k = 0; k < 12; k++) {
    const crank = k * 120 * DEG;
    const expected = FIRING_ORDER[k % 6];
    assert.equal(firing(crank + 1e-9), expected, `firing at ${k * 120}°`);
    assert.equal(rotor(crank + 1e-9).tower, expected, `rotor at ${k * 120}°`);
    assert.equal(strokeAt(sinceFiring(expected, crank + 1e-9)), 'Power');
  }
  // Every cylinder goes through all four strokes in 720°.
  for (const cylinder of FIRING_ORDER) {
    const seen = new Set();
    for (let degree = 0; degree < 720; degree += 15) seen.add(strokeAt(sinceFiring(cylinder, degree * DEG)));
    assert.equal(seen.size, 4);
  }
});

test('slider-crank matches the drawn pose', () => {
  // No. 1 at TDC: pin at throw + rod; the model draws the No. 1 pin at 0.2082 m.
  near(pinHeight(G, 1, 0), G.throw + G.rod, 1e-9, 'TDC');
  near(pinHeight(G, 1, 0) * 0.0254, 0.2082, 0.0001, 'No. 1 pin in the model');
  near(pinHeight(G, 1, Math.PI), G.rod - G.throw, 1e-9, 'BDC');
  // The model draws rod 2 leaned -16.1° (quaternion z -0.1402).
  near(rodLean(G, 2, 0), 2 * Math.asin(-0.1402), 0.002, 'rod 2 lean');
  // Exhaust 2 is drawn open about 0.35 in (its seat 0.0088 m below the others).
  near(valveLift(G, 'exhaust', 2, 0) * 0.0254, 0.0088, 0.0003, 'exhaust 2 drawn open');
  assert.equal(valveLift(G, 'exhaust', 1, 0), 0, 'No. 1 valves shut on its firing stroke');
  assert.equal(valveLift(G, 'intake', 1, 0), 0);
});

test('every gear: what turns and how fast', () => {
  for (const gear of GEARS) {
    const controls = { ...DEFAULT_CONTROLS, gear };
    const state = settle(restState(), controls);
    assert.equal(engagedGear(state.shift), gear);
    const k = speeds(state.shift);
    assert.ok(k.counter < 0, `${gear}: the cluster turns, the other way`);
    if (gear === 'N') {
      assert.equal(k.output, 0, 'neutral: output stopped');
    } else {
      near(k.output, 1 / gearRatio(teeth, gear), 1e-12, `${gear} output`);
    }
    assert.equal(k.idler !== 0, gear === 'R', `${gear}: idler only in reverse`);
  }
});

test('clutch pressed decouples the input shaft', () => {
  const controls = { ...DEFAULT_CONTROLS, gear: '2', clutchPressed: true };
  const state = settle(restState(), controls);
  const k = speeds(state.shift);
  assert.equal(Math.abs(k.input), 0);
  assert.equal(Math.abs(k.output), 0);
  assert.equal(Math.abs(k.counter), 0);
  const t = telemetry({ ...state, rpm: 60 }, { ...controls, power: 'run' });
  assert.equal(Math.abs(t.rearWheelRpm), 0);
  assert.equal(t.clutchDown, true);
});

test('transfer case ranges and hubs', () => {
  for (const range of RANGES) {
    for (const hubs of ['FREE', 'LOCK']) {
      const controls = { ...DEFAULT_CONTROLS, gear: '4', range, hubs };
      const state = { ...settle(restState(), controls), rpm: 30 };
      assert.equal(engagedRange(state.shift), range);
      const k = speeds(state.shift);
      const rear = range === '2H' || range === '4H' ? 1 : range === '4L' ? 1 / LOW_RANGE : 0;
      near(k.tcRear, rear, 1e-12, `${range} rear`);
      near(k.tcFront, range === '4H' || range === '4L' ? rear : 0, 1e-12, `${range} front`);
      near(k.frontWheel, hubs === 'LOCK' ? k.frontCarrier : 0, 1e-12, `${range} ${hubs} front wheels`);
      // Rolling at 10 rpm of the rear wheels: the rear driveshaft turns the axle ratio faster, unless the case is in neutral.
      const t = telemetry({ ...state, wheel: 10 }, controls);
      near(t.rearWheelRpm, 10, 1e-9, `${range} rear wheel rpm`);
      near(t.driveshaftRpm, rear ? 10 * (teeth.rearRing / teeth.rearPinion) : 0, 1e-9, `${range} driveshaft rpm`);
    }
  }
});

test('a shift goes through neutral: never two gears in mesh', () => {
  let controls = { ...DEFAULT_CONTROLS, gear: '1' };
  let state = settle(restState(), controls);
  for (const gear of ['3', 'R', '2', '4', '1', 'N']) {
    controls = { ...controls, gear };
    for (let i = 0; i < 400 && !settled(state, controls); i++) {
      const before = state.shift;
      state = advance(state, controls, 0.05, 1 / 60);
      const moved = ['s12', 's34', 'rev', 'gate'].some((key) => state.shift[key] !== before[key]);
      if (moved) assert.equal(before.clutch, 1, `${gear}: gears move only with the clutch down`);
      const inMesh = [state.shift.s12, state.shift.s34, state.shift.rev].filter((value) => Math.abs(value) > 1e-9).length;
      assert.ok(inMesh <= 1, `${gear}: one slider out of neutral at a time`);
    }
    assert.equal(engagedGear(state.shift), gear);
    near(state.shift.clutch, 0, 1e-9, `${gear}: the clutch comes back up by itself`);
  }
});

test('key, idle and gas: the real idle, up to the red line with the pedal down, and back', () => {
  const on = { ...DEFAULT_CONTROLS, power: 'run' };
  let state = wait(restState(), on, CRANKING_SECONDS / 2);
  near(state.rpm, CRANKING, CRANKING * 0.15, 'the starter turns it');
  state = wait(state, on, 3);
  near(state.rpm, IDLE, IDLE * 0.01, 'idle');
  state = wait(state, { ...on, gas: 1 }, 0.25);
  assert.ok(state.rpm > IDLE * 1.5 && state.rpm < REDLINE - 200, `picks up: ${state.rpm}`);
  let most = 0;
  for (let t = 0; t < 3; t += 1 / 60) {
    state = run(state, { ...on, gas: 1 }, 1 / 60);
    most = Math.max(most, state.rpm);
  }
  assert.ok(most <= REDLINE && most > REDLINE - 150, `up to the red line, no further: ${most}`);
  state = wait(state, on, 0.25);
  assert.ok(state.rpm > IDLE && state.rpm < REDLINE - 300, 'slows');
  state = wait(state, on, 4);
  near(state.rpm, IDLE, IDLE * 0.01, 'back to idle');
  state = wait(state, DEFAULT_CONTROLS, 3);
  assert.equal(state.rpm, 0, 'key off');
  const still = wait(state, DEFAULT_CONTROLS, 1);
  assert.equal(still.crank, state.crank, 'and it stays put');
});

test('slow motion: the engine is seen at 60 rpm at idle; at full speed, at its real idle', () => {
  const on = { ...DEFAULT_CONTROLS, power: 'run' };
  const idling = wait(restState(), on, 3);
  for (const slow of [true, false]) {
    const after = wait(idling, { ...on, slow }, 1);
    const seen = ((after.crank - idling.crank) / (2 * Math.PI)) * 60;
    near(seen, slow ? SLOW_RPM : IDLE, (slow ? SLOW_RPM : IDLE) * 0.02, `${slow ? 'slow' : 'full speed'}: turns a second`);
    near(after.rpm, IDLE, IDLE * 0.01, 'the engine speed is the real one either way');
  }
});

test('the brake stops the wheels and lets the engine idle', () => {
  const drive = { ...DEFAULT_CONTROLS, power: 'run', gear: '3' };
  let state = wait(restState(), drive, 4);
  assert.ok(telemetry(state, drive).rearWheelRpm > 0, 'in gear it creeps off at idle');
  state = wait(state, { ...drive, brake: true }, 2);
  assert.equal(telemetry(state, drive).rearWheelRpm, 0, 'stopped');
  assert.equal(state.shift.clutch, 1, 'clutch down');
  near(state.rpm, IDLE, IDLE * 0.02, 'still idling');
  state = wait(state, drive, 1);
  assert.ok(telemetry(state, drive).rearWheelRpm > 0, 'off the brake it pulls away again');
});

test('in gear, road speed is engine speed through the gears and the tire', () => {
  const drive = { ...DEFAULT_CONTROLS, power: 'run', gear: '4', gas: 1 };
  let state = wait(restState(), { ...drive, gear: '1' }, 4);
  for (const gear of ['2', '3']) state = wait(state, { ...drive, gear }, 3);
  state = wait(state, drive, 6);
  const t = telemetry(state, drive);
  const overall = NP435_PRINTED['4'] * (teeth.rearRing / teeth.rearPinion);
  const mph = ((state.rpm / overall) * Math.PI * f150.road.tire * 60) / 63360;
  near(t.mph, mph, mph * 0.003, 'speedometer');
  assert.ok(t.mph > 30, `moving: ${t.mph} mph`);
});

test('steering: both front wheels follow the wheel, the links keep their length', () => {
  const g = steeringGeometry(dim, f150.steering.ratio);
  const distance = (a, b) => Math.hypot(...a.map((v, i) => v - b[i]));
  const rest = steeringPose(g, 0);
  near(rest.left, 0, 1e-9, 'straight ahead');
  near(rest.right, 0, 1e-9, 'straight ahead');
  for (let wheel = -STEER_LOCK; wheel <= STEER_LOCK; wheel += STEER_LOCK / 12) {
    const pose = steeringPose(g, wheel);
    near(distance(pose.pitmanStud, pose.studRight), distance(g.pitmanStud, g.studRight), 1e-6, 'drag link');
    near(distance(pose.tieInner, pose.studLeft), distance(g.tieInner, g.studLeft), 1e-6, 'tie rod');
    if (Math.abs(wheel) > 1e-6) {
      assert.equal(Math.sign(pose.left), -Math.sign(wheel), 'left wheel turns the way the steering wheel does');
      assert.equal(Math.sign(pose.right), -Math.sign(wheel), 'right wheel too');
    }
  }
  const lock = steeringPose(g, STEER_LOCK);
  for (const side of ['left', 'right']) assert.ok(Math.abs(lock[side]) / DEG > 25 && Math.abs(lock[side]) / DEG < 45, `${side} wheel at lock: ${lock[side] / DEG}`);
  // The joint the tie rod hangs from is where the model draws it.
  near(g.eye[0], 3.0, 1e-9, 'drag link joint');
});

test('deterministic: one big turn equals many small ones', () => {
  const controls = { ...DEFAULT_CONTROLS, gear: '3', range: '4L', hubs: 'LOCK' };
  const ready = settle(restState(), controls);
  const once = advance(ready, controls, 10 * Math.PI, 0);
  let many = ready;
  for (let i = 0; i < 240; i++) many = advance(many, controls, (10 * Math.PI) / 240, 0);
  for (const key of Object.keys(once.angles)) near(many.angles[key], once.angles[key], 1e-9, key);
});
