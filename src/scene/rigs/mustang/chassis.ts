// How the 1969 Mustang's chassis parts move: the brake push rod and the speed control's dump valve with the brake
// pedal; the clutch's upper rod, equalizer bar and release rod between the pedal and the fork; the speed control's
// bellows, rod and crank, and both ends of the throttle cable. The parking brake stays off and is left alone.
// The geometry is worked out in src/sim/mustang-chassis.ts.

import { Vector3 } from 'three';
import { chassisPose, type ChassisPose, type Line, mustangChassis, type Vec } from '../../../sim/mustang-chassis';
import { mustangDrivetrain } from '../../../sim/drivetrains/mustang';
import { type DriveState, servoOpening } from '../../../sim/powertrain';
import { dim } from '../../../state/powertrain';
import type { RigTools } from '../../motion';
import { IN, X, Z } from '../../pieces';

const G = mustangChassis(dim);
const drivetrain = mustangDrivetrain(dim);

/** The linkages as they stand: worked out once for each set of controls. */
const posed = { clutch: NaN, brake: NaN, throttle: NaN, cruise: NaN, servo: NaN };
let pose: ChassisPose = chassisPose(G, { clutch: 0, brake: 0, throttle: 0, cruise: 0 });
function poseOf(s: DriveState): ChassisPose {
  const { clutch, brake, throttle, cruise } = s.shift;
  const servo = cruise > 0 ? Math.round(servoOpening(drivetrain, s) * 200) / 200 : 0;
  if (clutch !== posed.clutch || brake !== posed.brake || throttle !== posed.throttle || cruise !== posed.cruise || servo !== posed.servo) {
    Object.assign(posed, { clutch, brake, throttle, cruise, servo });
    pose = chassisPose(G, posed);
  }
  return pose;
}

const metres = (v: Vec) => new Vector3(...v).multiplyScalar(IN);
const direction = (v: Vec, out = new Vector3()) => out.set(...v).normalize();

type Pick = (p: ChassisPose) => Line;

/**
 * A rigid piece that keeps to a line: what is drawn at `drawn.at` goes to the line's point now, and the drawn line
 * turns onto the one now. `point` moves the piece's reference elsewhere along the way (the nuts on the release rod).
 */
function follow({ add }: RigTools, ids: readonly string[], drawn: Line, now: Pick, under?: string) {
  const pivot = metres(drawn.at);
  const from = direction(drawn.line);
  const to = new Vector3();
  for (const id of ids)
    add(id, {
      pivot,
      turn: (s, q) => void q.setFromUnitVectors(from, direction(now(poseOf(s)).line, to)),
      offset: (s, v) => void v.set(...now(poseOf(s)).at).multiplyScalar(IN).sub(pivot),
      under,
    });
}

/** A spring drawn along its own length from `drawn.at`: it turns and stretches to reach the other end. */
function stretch({ add }: RigTools, id: string, drawn: Line, now: Pick) {
  const pivot = metres(drawn.at);
  const from = direction(drawn.line);
  const rest = Math.hypot(...drawn.line);
  const to = new Vector3();
  add(id, {
    pivot,
    turn: (s, q) => void q.setFromUnitVectors(from, direction(now(poseOf(s)).line, to)),
    offset: (s, v) => void v.set(...now(poseOf(s)).at).multiplyScalar(IN).sub(pivot),
    scaleY: (s) => Math.hypot(...now(poseOf(s)).line) / rest,
  });
}

/** The throttle cable's wire at one end: it swings about the housing's end and runs in or out of it. */
function core({ add }: RigTools, id: string, drawn: Line, now: (p: ChassisPose) => Line & { slide: number }) {
  const pivot = metres(drawn.at);
  const from = direction(drawn.line);
  const to = new Vector3();
  add(id, {
    pivot,
    turn: (s, q) => void q.setFromUnitVectors(from, direction(now(poseOf(s)).line, to)),
    offset: (s, v) => {
      const at = now(poseOf(s));
      direction(at.line, v).multiplyScalar(at.slide * IN);
    },
  });
}

function brakes(tools: RigTools) {
  const { spin, slide } = tools;
  const rest = chassisPose(G, { clutch: 0, brake: 0, throttle: 0, cruise: 0 });
  // The push rod hangs on the pedal's pin and pushes into the booster; its bushing turns with the pedal.
  follow(tools, ['brakes.push_rod'], rest.pushRod, (p) => p.pushRod);
  spin(['brakes.push_rod_bushing'], X, metres(G.brakePivot), (s) => poseOf(s).brake);
  // The dump valve sits behind the brake arm, which holds its plunger in at rest: the plunger follows the arm out.
  slide(['cruise.dump_plunger'], Z, (s) => poseOf(s).plunger * IN);
}

function clutch(tools: RigTools) {
  const { add, spin } = tools;
  const rest = chassisPose(G, { clutch: 0, brake: 0, throttle: 0, cruise: 0 });
  const bar = metres(G.barAxis);
  const barTurn = (s: DriveState) => poseOf(s).bar;
  // The bar and what turns with it: the long arm's bushing, and the clips on the bar's ends.
  spin(['clutch.equalizer', 'clutch.rod_bushing_lower', 'clutch.bar_clip_inner', 'clutch.bar_clip_outer'], X, bar, barTurn);
  spin(['clutch.rod_bushing_upper'], X, metres(G.clutchPivot), (s) => poseOf(s).clutch);
  // Upper rod: pedal pin to the long arm.
  follow(tools, ['clutch.upper_rod'], rest.upperRod, (p) => p.upperRod);
  // Release rod: from the swivel in the short arm to the fork's end, with the adapter on its end.
  follow(tools, ['clutch.lower_rod', 'clutch.adapter'], rest.lowerRod, (p) => p.lowerRod);
  // The nuts stay against the swivel's back.
  for (const [i, id] of (['clutch.lower_rod.nut.01', 'clutch.lower_rod.nut.02'] as const).entries())
    follow(tools, [id], { at: rest.nuts[i] as Vec, line: rest.lowerRod.line }, (p) => ({ at: p.nuts[i] as Vec, line: p.lowerRod.line }), 'clutch.lower_rod');
  // The swivel rides in the short arm's hole and turns in it to keep in line with the rod.
  const hole = metres(rest.hole);
  const lean = (line: Vec) => Math.atan2(line[2], line[1]);
  const lean0 = lean(rest.lowerRod.line);
  add('clutch.trunnion', {
    pivot: hole,
    turn: (s, q) => void q.setFromAxisAngle(X, lean(poseOf(s).lowerRod.line) - lean0),
    offset: (s, v) => void v.set(...poseOf(s).hole).multiplyScalar(IN).sub(hole),
  });
  stretch(tools, 'clutch.bar_spring', rest.barSpring, (p) => p.barSpring);
  stretch(tools, 'clutch.fork_spring', rest.forkSpring, (p) => p.forkSpring);
}

function speedControl(tools: RigTools) {
  const { add, spin } = tools;
  const rest = chassisPose(G, { clutch: 0, brake: 0, throttle: 0, cruise: 0 });
  spin(['cruise.crank'], X, metres(G.crankAxis), (s) => poseOf(s).crank);
  // The bellows is drawn along its own height from its base: it shortens from the top.
  add('cruise.servo', { scaleY: (s) => poseOf(s).bellows });
  follow(tools, ['cruise.servo_rod'], rest.servoRod, (p) => p.servoRod);
  core(tools, 'cruise.throttle_core_pedal', rest.pedalCore, (p) => p.pedalCore);
  core(tools, 'cruise.throttle_core_carb', rest.carbCore, (p) => p.carbCore);
}

export function chassis(tools: RigTools) {
  brakes(tools);
  clutch(tools);
  speedControl(tools);
}
