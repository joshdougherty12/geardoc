/**
 * The Toploader's shift linkage, seen from the car's left side. Pure: no three.js.
 *
 * Points are [up, forward], inches. A turn is positive from up toward the front, as a turn about the
 * app's X axis is.
 */

export type Point = readonly [number, number];

/** A point carried round a centre. */
export function turned(point: Point, centre: Point, turn: number): Point {
  const [u, f] = [point[0] - centre[0], point[1] - centre[1]];
  const [c, s] = [Math.cos(turn), Math.sin(turn)];
  return [centre[0] + u * c - f * s, centre[1] + u * s + f * c];
}

const angleOf = (from: Point, to: Point) => Math.atan2(to[1] - from[1], to[0] - from[0]);
const between = (a: Point, b: Point) => Math.hypot(b[0] - a[0], b[1] - a[1]);
const wrap = (angle: number) => Math.atan2(Math.sin(angle), Math.cos(angle));

/** How far a forward gears' shift shaft turns when its rail slides: the arm inside the case stands straight up. */
export const sleeveTurn = (slide: number, arm: number) => Math.asin(slide / arm);

/** The reverse shaft's arm hangs as far behind its shaft in neutral as it stands ahead of it in reverse. */
export function reverseTurn(slide: number, travel: number, arm: number): number {
  const start = travel / 2 / arm;
  return Math.asin(start - slide / arm) - Math.asin(start);
}

/** One of the three shift rods, as drawn in neutral: the lever on the gearbox and its rod pin, the shifter's cross-shaft and the rod's stud. */
export interface RodLayout {
  shaft: Point;
  pin: Point;
  cross: Point;
  stud: Point;
}

export interface RodPose {
  /** Where the rod's front pin is. */
  pin: Point;
  /** How far the rod has tipped. */
  rod: number;
  /** How far the selector lever on the cross-shaft has turned. */
  selector: number;
}

/** The rod keeps its length: given how far the gearbox's lever has turned, where that puts the rod and the selector. */
export function rodPose({ shaft, pin, cross, stud }: RodLayout, turn: number): RodPose {
  const length = between(pin, stud);
  const arm = between(cross, stud);
  const to = (at: Point) => {
    const reach = between(cross, at);
    return { line: angleOf(cross, at), spread: Math.acos((arm ** 2 + reach ** 2 - length ** 2) / (2 * arm * reach)) };
  };
  const rest = to(pin);
  const drawn = angleOf(cross, stud);
  const side = Math.sign(wrap(drawn - rest.line));
  const now = turned(pin, shaft, turn);
  const { line, spread } = to(now);
  const selector = wrap(line + side * spread - drawn);
  return { pin: now, rod: wrap(angleOf(now, turned(stud, cross, selector)) - angleOf(pin, stud)), selector };
}

/**
 * Turn that brings the reverse sliding gear's teeth between those round the 1-2 sleeve, however the two
 * have stopped. They are drawn in step; both angles count the same way round.
 */
export function meshing(slider: { teeth: number; angle: number }, sleeve: { teeth: number; angle: number }): number {
  return -wrap(slider.teeth * slider.angle + sleeve.teeth * sleeve.angle) / slider.teeth;
}

/** 0 up to `from`, 1 past `to`. */
export const ramp = (value: number, from: number, to: number) => Math.min(Math.max((value - from) / (to - from), 0), 1);
