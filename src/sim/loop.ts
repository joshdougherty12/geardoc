/**
 * The path of a chain or belt round two wheels of any size: a point off it, as a distance along the
 * loop and a distance out from it, and back again. Pure. In the plane of the loop, the first wheel's
 * centre at the origin and the second's on +u; the loop runs counter-clockwise, starting where it
 * leaves the first wheel.
 */

export interface Point {
  u: number;
  w: number;
  heading: number;
}

export interface Loop {
  length: number;
  /** A point to its place on the loop. */
  to(u: number, w: number): { along: number; out: number; heading: number };
  /** A place on the loop to a point, written into `to`. */
  at(along: number, out: number, to?: Point): Point;
}

export function loopAround(distance: number, first: number, second: number): Loop {
  // The straight runs' outward normals lean this far from +u, one each way.
  const lean = Math.acos((first - second) / distance);
  const run = distance * Math.sin(lean);
  const far = 2 * lean * second;
  const near = (2 * Math.PI - 2 * lean) * first;
  const length = 2 * run + far + near;
  const side = (sign: 1 | -1) => {
    const normal = sign * lean;
    const [nu, nw] = [Math.cos(normal), Math.sin(normal)];
    // The lower run goes out, the upper one comes back.
    const start: [number, number] = sign < 0 ? [first * nu, first * nw] : [distance + second * nu, second * nw];
    return { nu, nw, tu: -nw, tw: nu, start, heading: normal + Math.PI / 2 };
  };
  const lower = side(-1);
  const upper = side(1);
  const turn = (a: number) => ((a % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);

  return {
    length,
    to(u, w) {
      const b = Math.atan2(w, u - distance);
      if (Math.abs(b) <= lean) return { along: run + (b + lean) * second, out: Math.hypot(u - distance, w) - second, heading: b + Math.PI / 2 };
      const a = turn(Math.atan2(w, u));
      if (a >= lean && a <= 2 * Math.PI - lean) return { along: 2 * run + far + (a - lean) * first, out: Math.hypot(u, w) - first, heading: a + Math.PI / 2 };
      const line = w < 0 ? lower : upper;
      const [pu, pw] = [u - line.start[0], w - line.start[1]];
      return { along: (w < 0 ? 0 : run + far) + pu * line.tu + pw * line.tw, out: pu * line.nu + pw * line.nw, heading: line.heading };
    },
    at(along, out, to = { u: 0, w: 0, heading: 0 }) {
      let t = ((along % length) + length) % length;
      const straight = (line: typeof lower) => {
        to.u = line.start[0] + t * line.tu + out * line.nu;
        to.w = line.start[1] + t * line.tw + out * line.nw;
        to.heading = line.heading;
        return to;
      };
      const round = (centre: number, radius: number, angle: number) => {
        to.u = centre + (radius + out) * Math.cos(angle);
        to.w = (radius + out) * Math.sin(angle);
        to.heading = angle + Math.PI / 2;
        return to;
      };
      if (t < run) return straight(lower);
      t -= run;
      if (t < far) return round(distance, second, t / second - lean);
      t -= far;
      if (t < run) return straight(upper);
      t -= run;
      return round(0, first, lean + t / first);
    },
  };
}
