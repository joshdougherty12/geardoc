// How the 1969 Mustang's clutch, Toploader four-speed, shifter and driveshaft move.

import { Matrix4, Quaternion, Vector3 } from 'three';
import { DEG, type DriveState } from '../../../sim/powertrain';
import { meshing, type Point, ramp, reverseTurn, rodPose, sleeveTurn } from '../../../sim/toploader';
import { dim } from '../../../state/powertrain';
import type { RigTools } from '../../motion';
import { IN, ORIGIN, X, Y, Z } from '../../pieces';

type Angle = (s: DriveState) => number;

const part = (group: string, ...names: string[]) => names.map((name) => `trans.${group}.${name}`);
const numbered = (id: string, count: number) => Array.from({ length: count }, (_, i) => `${id}.${i + 1}`);

/** Every shaft turns the engine's way as its angle grows. */
const turning =
  (key: 'input' | 'counter' | 'idler' | 'first' | 'second' | 'third' | 'output'): Angle =>
  (s) =>
    -s.angles[key];

const FREE = 0.1; // inches the release bearing moves before it meets the levers

function clutch({ at, add, spin, slide }: RigTools) {
  const travel = dim('trans.layout.bearing_travel');
  const pushed = (s: DriveState) => Math.max(0, s.shift.clutch * travel - FREE);

  spin(part('clutch', 'pressure_plate'), Z, ORIGIN, (s) => -s.crank);
  spin(part('clutch', 'disc'), Z, ORIGIN, turning('input'));
  const lift = (dim('trans.layout.ring_lift') / (travel - FREE)) * IN;
  spin(part('clutch', 'pressure_ring'), Z, ORIGIN, (s) => -s.crank, (s, v) => v.set(0, 0, -pushed(s) * lift));

  // The bearing pushes the levers' inner ends forward; they go round with the cover they hinge on.
  const tipRadius = 1.1 * IN;
  const round = new Quaternion();
  for (let n = 1; n <= 3; n++) {
    const id = `trans.clutch.release_finger_${n}`;
    const pivot = at(id);
    if (!pivot) continue;
    const out = new Vector3(pivot.x, pivot.y, 0);
    const reach = out.length() - tipRadius;
    const hinge = new Vector3().crossVectors(Z, out).normalize();
    add(id, {
      pivot,
      turn: (s, q) => q.setFromAxisAngle(hinge, Math.asin((1.12 * pushed(s) * IN) / reach)).premultiply(round.setFromAxisAngle(Z, -s.crank)),
      offset: (s, v) => v.copy(out).applyAxisAngle(Z, -s.crank).sub(out),
    });
  }

  slide(part('clutch', 'release_bearing'), Z, (s) => s.shift.clutch * travel * IN);
  const swing = dim('trans.layout.fork_swing') * DEG;
  spin(part('clutch', 'release_lever', 'fork_spring'), Y, 'self', (s) => s.shift.clutch * swing);
}

function gears({ at, add, spin, slide }: RigTools) {
  const input = turning('input');
  const output = turning('output');
  const counter = turning('counter');
  const idler = turning('idler');

  spin(part('case', 'input_shaft', 'input_snap_ring'), Z, ORIGIN, input);
  spin(part('case', 'gear_1st'), Z, ORIGIN, turning('first'));
  spin(part('case', 'gear_2nd'), Z, ORIGIN, turning('second'));
  spin(part('case', 'gear_3rd'), Z, ORIGIN, turning('third'));
  spin(
    [
      ...part('case', 'output_shaft', 'output_seal', 'gear_1st_washer', 'gear_2nd_washer', 'gear_2nd_snap_ring', 'rear_bearing_snap_ring', 'speedo_drive', 'speedo_ball', 'speedo_snap_ring'),
      ...part('case', 'blocker_1', 'blocker_2', 'blocker_3', 'blocker_4'),
      ...['12', '34'].flatMap((pair) => [
        ...part('case', `sync_${pair}_hub`, `sync_${pair}_snap_ring`),
        ...numbered(`trans.case.sync_${pair}_insert`, 3),
        ...numbered(`trans.case.sync_${pair}_spring`, 2),
      ]),
    ],
    Z,
    ORIGIN,
    output,
  );
  // A ball bearing's balls go round at about two fifths of its shaft's speed, and nothing else in it shows.
  spin(part('case', 'input_bearing'), Z, ORIGIN, (s) => 0.4 * input(s));
  spin(part('case', 'rear_bearing'), Z, ORIGIN, (s) => 0.4 * output(s));
  // Loose rollers go round between what they run in and what they run on.
  spin(numbered('trans.case.pilot_rollers', 15), Z, ORIGIN, (s) => 0.6 * input(s) + 0.4 * output(s));

  const cluster = at('trans.case.cluster_gear');
  if (cluster) {
    spin(part('case', 'cluster_gear'), Z, cluster, counter);
    spin([...numbered('trans.case.cluster_rollers', 42), ...numbered('trans.case.cluster_roller_washer', 2)], Z, cluster, (s) => 0.57 * counter(s));
  }
  const reverse = at('trans.case.idler_gear');
  if (reverse) {
    spin(part('case', 'idler_gear'), Z, reverse, idler);
    spin([...numbered('trans.case.idler_rollers', 44), ...numbered('trans.case.idler_roller_washer', 2)], Z, reverse, (s) => 0.57 * idler(s));
    const slider = dim('trans.reverse_slider_teeth');
    const sleeve = dim('trans.sleeve_reverse_teeth');
    // The sliding gear finds the spaces between the sleeve's teeth as it reaches them.
    const step = (s: DriveState) => ramp(s.shift.rev, 0.2, 0.45) * meshing({ teeth: slider, angle: s.angles.idler }, { teeth: sleeve, angle: s.angles.output });
    spin(part('case', 'reverse_slider'), Z, reverse, (s) => idler(s) - step(s), (s, v) => v.set(0, 0, s.shift.rev * IN));
  }
  for (const pair of ['12', '34'] as const) spin(part('case', `sync_${pair}_sleeve`), Z, ORIGIN, output, (s, v) => v.set(0, 0, s.shift[`s${pair}`] * IN));
  // Eight threads on the drive to sixteen teeth.
  spin(part('case', 'speedo_driven'), X, 'self', (s) => s.angles.output / 2);

  // Rails, with their forks.
  for (const [rail, key] of [['12', 's12'], ['34', 's34'], ['rev', 'rev']] as const) slide(part('top', `rail_${rail}`, `fork_${rail}`), Z, (s) => s.shift[key] * IN);

  // Detents ride up out of one notch and into the next; off neutral, a rail pushes the interlock plugs into the other two.
  const sleeveTravel = dim('trans.layout.sleeve_travel');
  const sliderTravel = dim('trans.layout.slider_travel');
  const ride = (slid: number, travel: number) => 0.07 * Math.sin((Math.PI * slid) / travel) ** 2 * IN;
  const push = (slid: number) => 0.08 * ramp(Math.abs(slid), 0, 0.15) * IN;
  const top: Angle = (s) => ride(s.shift.s12, sleeveTravel);
  slide(part('top', 'detent_plug_top'), Y, top);
  slide(part('top', 'detent_plug_bottom'), Y, (s) => -ride(s.shift.rev, sliderTravel));
  slide(part('top', 'detent_plug_side'), X, (s) => ride(s.shift.s34, sleeveTravel));
  // The top spring is squeezed from below; its length as drawn:
  const plug = at('trans.top.detent_plug_top');
  const spring = at('trans.top.detent_spring_top');
  if (plug && spring) {
    const length = dim('trans.layout.case_top') * IN - plug.y - 0.12 * IN;
    add('trans.top.detent_spring_top', { offset: (s, v) => v.set(0, top(s), 0), scaleY: (s) => 1 - top(s) / length });
  }
  slide(part('top', 'interlock_plug_upper'), Y, (s) => push(s.shift.s34) + push(s.shift.rev) - push(s.shift.s12));
  slide(part('top', 'interlock_pin'), Y, (s) => push(s.shift.rev) - push(s.shift.s12));
  slide(part('top', 'interlock_plug_lower'), Y, (s) => push(s.shift.rev) - push(s.shift.s12) - push(s.shift.s34));
}

function shifter({ at, add, spin }: RigTools) {
  const arm = dim('trans.layout.cam_arm');
  const sliderTravel = dim('trans.layout.slider_travel');
  const levers: Record<'12' | '34' | 'rev', Angle> = {
    '12': (s) => sleeveTurn(s.shift.s12, arm),
    '34': (s) => sleeveTurn(s.shift.s34, arm),
    rev: (s) => reverseTurn(s.shift.rev, sliderTravel, arm),
  };
  const side = (p: Vector3): Point => [p.y / IN, p.z / IN];
  const throws: Angle[] = [];
  for (const kind of ['12', '34', 'rev'] as const) {
    const turn = levers[kind];
    spin(part('top', `cam_${kind}`, `lever_${kind}`), X, 'self', turn);
    const shaft = at(`trans.top.lever_${kind}`);
    const pin = at(`trans.shifter.rod_${kind}`);
    const cross = at(`trans.shifter.selector_${kind}`);
    const stud = at(`trans.shifter.rod_stud_${kind}`);
    if (!shaft || !pin || !cross || !stud) continue;
    const layout = { shaft: side(shaft), pin: side(pin), cross: side(cross), stud: side(stud) };
    const pose = (s: DriveState) => rodPose(layout, turn(s));
    const thrown: Angle = (s) => pose(s).selector;
    throws.push(thrown);
    for (const id of part('shifter', `rod_${kind}`, `rod_clip_${kind}`))
      add(id, {
        pivot: pin,
        turn: (s, q) => q.setFromAxisAngle(X, pose(s).rod),
        offset: (s, v) => {
          const [up, forward] = pose(s).pin;
          v.set(0, up * IN - pin.y, forward * IN - pin.z);
        },
      });
    spin(part('shifter', `selector_${kind}`, `rod_stud_${kind}`), X, cross, thrown);
  }

  // The lever swings with whichever selector it has hold of, and rocks sideways on the trunnion's pin, across the gates.
  const pivot = at('trans.shifter.trunnion');
  const knob = at('trans.shifter.knob');
  const handle = at('trans.shifter.t_handle');
  if (!pivot || !knob || !handle) return;
  const thrown: Angle = (s) => throws.reduce((sum, each) => sum + each(s), 0);
  const height = knob.y - pivot.y;
  const rocked = new Quaternion();
  const hold = (s: DriveState, q: Quaternion) => q.setFromAxisAngle(X, thrown(s)).multiply(rocked.setFromAxisAngle(Z, -Math.atan((s.shift.gate * IN) / height)));
  spin(part('shifter', 'selector_shaft', 'selector_snap_ring', 'pivot_pin_long', 'pivot_pin_short', 'trunnion'), X, pivot, thrown);
  for (const id of part('shifter', 'lever', 'knob')) add(id, { pivot, turn: hold });

  // Reverse is past a stop: the T-handle under the knob pulls the plunger up to clear it.
  const gate = dim('trans.layout.gate_spacing') / 2;
  const past = gate + dim('trans.layout.gate_reverse');
  const lift = dim('trans.layout.t_handle_lift') * IN;
  const upLever = knob.clone().sub(handle).normalize();
  // The plunger slides up its own guide on the lever's foot, which leans back 12° (gearbox/layout.py).
  const upFoot = new Vector3(0, Math.cos(12 * DEG), -Math.sin(12 * DEG));
  const turn = new Quaternion();
  for (const id of part('shifter', 't_handle', 'lockout_rod', 'lockout_plunger')) {
    // The rod, joining the two, splits the difference.
    const way = id.endsWith('plunger') ? upFoot : id.endsWith('rod') ? upFoot.clone().add(upLever).normalize() : upLever;
    add(id, {
      pivot,
      turn: hold,
      offset: (s, v) => v.copy(way).multiplyScalar(lift * ramp(s.shift.gate, gate + 0.05, (gate + past) / 2)).applyQuaternion(hold(s, turn)),
    });
  }
}

/** The turn that takes one pair of directions square to each other to another. */
function turnTo(a0: Vector3, b0: Vector3) {
  const rest = new Matrix4().makeBasis(a0, b0, new Vector3().crossVectors(a0, b0)).invert();
  const now = new Matrix4();
  const third = new Vector3();
  return (a: Vector3, b: Vector3, out: Quaternion) => out.setFromRotationMatrix(now.makeBasis(a, b, third.crossVectors(a, b)).multiply(rest));
}

function driveshaft({ at, add, spin }: RigTools) {
  const front = at('driveline.rear_joint_case');
  const rear = at('driveline.rear_joint_axle');
  if (!front || !rear) return;
  const output = turning('output');
  spin(['driveline.slip_yoke'], Z, ORIGIN, output);

  // Each joint's cross lies along the pins of both yokes it joins. The front yoke's pins lie across the car as drawn.
  const shaft = rear.clone().sub(front).normalize();
  const tilt = dim('car.layout.powertrain_angle') * DEG;
  const pinion = new Vector3(0, Math.sin(tilt), -Math.cos(tilt)); // rearward: the axle stands level
  const yoke = new Vector3();
  const shaftPins = new Vector3();
  const flangePins = new Vector3();
  const pose = (s: DriveState) => {
    yoke.copy(X).applyAxisAngle(Z, output(s));
    shaftPins.crossVectors(yoke, shaft).normalize();
    flangePins.crossVectors(pinion, shaftPins).normalize();
  };
  const pins0 = new Vector3().crossVectors(X, shaft).normalize();
  const flange0 = new Vector3().crossVectors(pinion, pins0).normalize();
  const frontCross = turnTo(X, pins0);
  const rearCross = turnTo(pins0, flange0);
  const tube = turnTo(pins0, shaft);
  const follow = (ids: string[], pivot: Vector3, turn: (q: Quaternion) => void) => {
    for (const id of ids)
      add(id, {
        pivot,
        turn: (s, q) => {
          pose(s);
          turn(q);
        },
      });
  };
  follow(['driveline.rear_joint_case', ...numbered('driveline.rear_joint_case_clips', 4)], front, (q) => frontCross(yoke, shaftPins, q));
  follow(['driveline.rear_shaft'], front, (q) => tube(shaftPins, shaft, q));
  follow(['driveline.rear_joint_axle', ...numbered('driveline.rear_joint_axle_clips', 2)], rear, (q) => rearCross(shaftPins, flangePins, q));
  // The U-bolts go round with the pinion's flange.
  spin(['driveline.u_bolt_1', 'driveline.u_bolt_2'], pinion.clone().negate(), rear, (s) => -s.angles.tcRear);
}

export function toploader(tools: RigTools) {
  clutch(tools);
  gears(tools);
  shifter(tools);
  driveshaft(tools);
}
