/**
 * The F-150's steering linkage: the steering wheel's angle to the Pitman arm, the drag link, the tie rod and
 * both knuckles. Pure: no three.js, no React.
 *
 * Inches, in the front axle's own frame: +x the truck's left, +y up, +z forward, the origin on the
 * wheel spindles' line midway between them. The drag link runs from the Pitman arm to the right
 * knuckle; the tie rod runs from a joint in the drag link to the left knuckle. The positions are
 * the axle model's drawing values (blender/assets/front_axle/layout.py), all estimates except the
 * king pin angle, the axle width and the Pitman arm's length.
 */

import { DEG } from './powertrain.ts';

export type Vec = readonly [number, number, number];

export interface SteeringGeometry {
  /** Turns of the steering wheel to one of the Pitman arm. */
  ratio: number;
  pitmanLength: number;
  /** Ball stud at the Pitman arm's end, straight ahead. */
  pitmanStud: Vec;
  /** Joint in the drag link that carries the tie rod, and the tie rod's inner ball below it. */
  eye: Vec;
  tieInner: Vec;
  /** Ball studs on the knuckles' steering arms, straight ahead. */
  studLeft: Vec;
  studRight: Vec;
  /** The king pins: each passes through a point on the spindles' line, leaning inboard going up. */
  kingpinX: number;
  kingpinLean: number;
}

export interface SteeringPose {
  /** Turns about a vertical axis, radians, positive to the left (counter-clockwise from above). */
  pitman: number;
  /** Turns of the knuckles about their king pins, radians, positive to the left. */
  left: number;
  right: number;
  /** Where the links' ends are. */
  pitmanStud: Vec;
  tieInner: Vec;
  studLeft: Vec;
  studRight: Vec;
}

export function steeringGeometry(dim: (id: string) => number, ratio: number): SteeringGeometry {
  const half = dim('faxle.width') / 2;
  const pitmanStud: Vec = [13.2, 2.75, 8.0];
  const studX = half - 5.4;
  const studRight: Vec = [-studX, 1.75, 6.6];
  const t = (pitmanStud[0] - 3.0) / (pitmanStud[0] - studRight[0]);
  const eye = mix(pitmanStud, studRight, t);
  return {
    ratio,
    pitmanLength: dim('steering.pitman_arm_length'),
    pitmanStud,
    eye,
    tieInner: [eye[0], eye[1] - 1.0, eye[2]],
    studLeft: [studX, 1.75, 6.6],
    studRight,
    kingpinX: half - dim('faxle.layout.joint_offset'),
    kingpinLean: dim('faxle.kingpin_angle') * DEG,
  };
}

const mix = (a: Vec, b: Vec, t: number): Vec => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const distance = (a: Vec, b: Vec) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);

/** Unit king pin axis, upward: leaning toward the truck's middle. */
export function kingpin(g: SteeringGeometry, side: 'left' | 'right'): Vec {
  const s = side === 'left' ? 1 : -1;
  return [-s * Math.sin(g.kingpinLean), Math.cos(g.kingpinLean), 0];
}

/** A point turned with its knuckle. */
export function turned(g: SteeringGeometry, side: 'left' | 'right', point: Vec, angle: number): Vec {
  const k = kingpin(g, side);
  const ox = side === 'left' ? g.kingpinX : -g.kingpinX;
  const v: Vec = [point[0] - ox, point[1], point[2]];
  const c = Math.cos(angle);
  const s = Math.sin(angle);
  const dot = (v[0] * k[0] + v[1] * k[1] + v[2] * k[2]) * (1 - c);
  return [
    ox + v[0] * c + (k[1] * v[2] - k[2] * v[1]) * s + k[0] * dot,
    v[1] * c + (k[2] * v[0] - k[0] * v[2]) * s + k[1] * dot,
    v[2] * c + (k[0] * v[1] - k[1] * v[0]) * s + k[2] * dot,
  ];
}

/** Knuckle angle that keeps the link from `end` to the knuckle's stud at its own length. */
function solve(g: SteeringGeometry, side: 'left' | 'right', stud: Vec, end: Vec, length: number, guess: number): number {
  const miss = (angle: number) => distance(turned(g, side, stud, angle), end) - length;
  let a = guess;
  for (let i = 0; i < 8; i++) {
    const f = miss(a);
    if (Math.abs(f) < 1e-9) break;
    const slope = (miss(a + 1e-5) - f) / 1e-5;
    if (Math.abs(slope) < 1e-9) break;
    a -= Math.max(-0.2, Math.min(0.2, f / slope));
  }
  return a;
}

/** The linkage for a steering wheel turned `wheel` radians to the right of straight ahead. */
export function steeringPose(g: SteeringGeometry, wheel: number): SteeringPose {
  // The arm points rearward, so swinging it counter-clockwise (seen from above) carries its end to the right.
  const pitman = wheel / g.ratio;
  const L = g.pitmanLength;
  const pitmanStud: Vec = [g.pitmanStud[0] - L * Math.sin(pitman), g.pitmanStud[1], g.pitmanStud[2] + L * (1 - Math.cos(pitman))];
  const right = solve(g, 'right', g.studRight, pitmanStud, distance(g.pitmanStud, g.studRight), -pitman * 0.9);
  const studRight = turned(g, 'right', g.studRight, right);
  const eye = mix(pitmanStud, studRight, distance(g.pitmanStud, g.eye) / distance(g.pitmanStud, g.studRight));
  // The tie rod's ball hangs under the drag link; the link stays so nearly level that it hangs straight.
  const tieInner: Vec = [eye[0] + (g.tieInner[0] - g.eye[0]), eye[1] + (g.tieInner[1] - g.eye[1]), eye[2] + (g.tieInner[2] - g.eye[2])];
  const left = solve(g, 'left', g.studLeft, tieInner, distance(g.tieInner, g.studLeft), right);
  return { pitman, left, right, pitmanStud, tieInner, studLeft: turned(g, 'left', g.studLeft, left), studRight };
}
