/**
 * The Mustang's steering: the steering wheel's angle to the worm and ball nut, the Pitman and idler arms,
 * the center link between them, the tie rods, both spindles and the assist cylinder. Pure: no three.js, no React.
 *
 * Inches, in the front end model's own frame: +x the car's left, +y up, +z forward, the origin midway
 * between the two front wheels' mounting faces. Positions are the reference's drawing values
 * (docs/vehicles/1969_ford_mustang_gt/60-front-end.md), given there as X, Y to the rear, Z up.
 *
 * The Pitman arm on the left and the idler arm on the right are alike and turn on parallel axes, so the
 * center link stays parallel to itself: every point of it, and of the valve on its end, moves by `link`.
 */

import { DEG } from './powertrain.ts';

export type Vec = readonly [number, number, number];
export type Side = 'lh' | 'rh';

export interface MustangSteering {
  /** Turns of the steering wheel to one of the Pitman arm. */
  ratio: number;
  /** The ball nut's travel for one turn of the wheel. */
  lead: number;
  /** Along the worm, toward the driver, and up the sector shaft: unit vectors. */
  column: Vec;
  sector: Vec;
  /** A point on the worm's axis; where the sector shaft's and the idler's axes cross the link's plane of swing. */
  worm: Vec;
  pitmanPivot: Vec;
  idlerPivot: Vec;
  /** The valve's ball stud, in the Pitman arm's end, straight ahead. */
  valveBall: Vec;
  /** Left side; the right is the mirror image. Tie rod's balls, and the steering axis's two ball joints. */
  tieInner: Vec;
  tieOuter: Vec;
  lowerBall: Vec;
  upperBall: Vec;
  /** Assist cylinder's ball on the link, and its rod's end in the bracket. */
  cylinderBall: Vec;
  rodEnd: Vec;
}

export interface MustangSteeringPose {
  /** The Pitman and idler arms about `sector`, radians: positive on a right turn, when their front ends go to the car's left. */
  arm: number;
  /** The worm and the coupling about `column`, radians. */
  worm: number;
  /** The ball nut along `column`, inches. */
  nut: number;
  /** The center link, inches. */
  link: Vec;
  /** The spindles about their own steering axes (upward), radians: positive to the left. */
  spindle: Record<Side, number>;
  /** The tie rods' balls. */
  tieInner: Record<Side, Vec>;
  tieOuter: Record<Side, Vec>;
  /** The assist cylinder's ball, and how much further than straight ahead its rod stands out. */
  cylinderBall: Vec;
  rodOut: number;
}

export function mustangSteering(dim: (id: string) => number): MustangSteering {
  const point = (x: number, rear: number, up: number): Vec => [x, up, -rear];
  const s = (name: string) => dim(`steering.layout.${name}`);
  const f = (name: string) => dim(`faxle.layout.${name}`);
  const slope = s('slope') * DEG;
  return {
    ratio: dim('steering.wheel_turn') / dim('steering.pitman_turn'),
    lead: s('worm_lead'),
    column: [0, Math.sin(slope), -Math.cos(slope)],
    sector: [0, Math.cos(slope), Math.sin(slope)],
    worm: point(s('worm_x'), s('worm_y'), s('worm_z')),
    pitmanPivot: point(s('ball_x'), s('sector_y'), s('sector_z')),
    idlerPivot: point(s('idler_x'), s('sector_y'), s('sector_z')),
    valveBall: point(s('ball_x'), s('ball_y'), s('ball_z')),
    tieInner: point(s('tie_inner_x'), s('tie_inner_y'), s('tie_inner_z')),
    tieOuter: point(s('stud_x'), s('stud_y'), s('stud_z')),
    lowerBall: point(f('lower_ball_x'), 0, f('lower_ball_z')),
    upperBall: point(f('upper_ball_x'), f('upper_ball_y'), f('upper_ball_z')),
    cylinderBall: point(s('cylinder_stud_x'), s('cylinder_stud_y'), s('cylinder_stud_z')),
    rodEnd: point(s('rod_end_x'), s('rod_end_y'), s('rod_end_z')),
  };
}

const plus = (a: Vec, b: Vec): Vec => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
const minus = (a: Vec, b: Vec): Vec => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const length = (a: Vec) => Math.hypot(a[0], a[1], a[2]);
const distance = (a: Vec, b: Vec) => length(minus(a, b));

/** A left-side point on the side asked for. */
export const onSide = (p: Vec, side: Side): Vec => (side === 'lh' ? p : [-p[0], p[1], p[2]]);

/** `v` turned about the unit axis `k`. */
export function turn(v: Vec, k: Vec, angle: number): Vec {
  const c = Math.cos(angle);
  const s = Math.sin(angle);
  const dot = (v[0] * k[0] + v[1] * k[1] + v[2] * k[2]) * (1 - c);
  return [
    v[0] * c + (k[1] * v[2] - k[2] * v[1]) * s + k[0] * dot,
    v[1] * c + (k[2] * v[0] - k[0] * v[2]) * s + k[1] * dot,
    v[2] * c + (k[0] * v[1] - k[1] * v[0]) * s + k[2] * dot,
  ];
}

/** The steering axis: a unit vector, upward, from the lower ball joint to the upper. */
export function steeringAxis(g: MustangSteering, side: Side): Vec {
  const v = minus(onSide(g.upperBall, side), onSide(g.lowerBall, side));
  const n = length(v);
  return [v[0] / n, v[1] / n, v[2] / n];
}

/** A point of the spindle, with the spindle turned. */
export function turned(g: MustangSteering, side: Side, point: Vec, angle: number): Vec {
  const at = onSide(g.lowerBall, side);
  return plus(turn(minus(point, at), steeringAxis(g, side), angle), at);
}

/** Spindle angle that keeps the tie rod its own length, with its inner ball at `inner`. */
function solve(g: MustangSteering, side: Side, inner: Vec, guess: number): number {
  const stud = onSide(g.tieOuter, side);
  const rod = distance(onSide(g.tieInner, side), stud);
  const miss = (angle: number) => distance(turned(g, side, stud, angle), inner) - rod;
  let a = guess;
  for (let i = 0; i < 12; i++) {
    const f = miss(a);
    if (Math.abs(f) < 1e-9) break;
    const slope = (miss(a + 1e-5) - f) / 1e-5;
    if (Math.abs(slope) < 1e-9) break;
    a -= Math.max(-0.2, Math.min(0.2, f / slope));
  }
  return a;
}

/** The steering for a steering wheel turned `wheel` radians to the right of straight ahead. */
export function mustangSteeringPose(g: MustangSteering, wheel: number): MustangSteeringPose {
  const arm = wheel / g.ratio;
  const reach = minus(g.valveBall, g.pitmanPivot);
  const link = minus(turn(reach, g.sector, arm), reach);
  const inner = { lh: plus(g.tieInner, link), rh: plus(onSide(g.tieInner, 'rh'), link) };
  const spindle = { lh: solve(g, 'lh', inner.lh, -arm * 0.8), rh: solve(g, 'rh', inner.rh, -arm * 0.8) };
  const cylinderBall = plus(g.cylinderBall, link);
  return {
    arm,
    worm: -wheel,
    nut: (g.lead * wheel) / (2 * Math.PI),
    link,
    spindle,
    tieInner: inner,
    tieOuter: { lh: turned(g, 'lh', g.tieOuter, spindle.lh), rh: turned(g, 'rh', onSide(g.tieOuter, 'rh'), spindle.rh) },
    cylinderBall,
    rodOut: distance(cylinderBall, g.rodEnd) - distance(g.cylinderBall, g.rodEnd),
  };
}
