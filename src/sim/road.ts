/**
 * The vehicle on the road, kept simple. The tachometer and the speedometer are exact: engine speed
 * through the gears and the tire. How fast the engine revs and how fast the vehicle gathers speed are
 * educated guesses, set by a few figures in each vehicle's reference ("On the road"); no power,
 * torque or weight goes in. Pure and deterministic, like src/sim/powertrain.ts.
 */

/** One vehicle's figures. */
export interface RoadSpec {
  /** Engine speeds, rpm: on the starter, at idle, and the most it is run to. */
  cranking: number;
  idle: number;
  redline: number;
  /** Tire diameter, inches. */
  tire: number;
  /** How fast the engine revs with nothing to pull, rpm a second: up with the gas floored, and down off it. */
  revUp: number;
  revDown: number;
  /** How hard it pulls flat out in top gear low in the rev range, g. A lower gear pulls harder by its ratio. */
  pull: number;
  /** Engine turns to one turn of the driven wheels in top gear, with the standard axle. */
  top: number;
  /** Air drag, m/s² for each (m/s)² of speed: set so the vehicle tops out at its top speed in top gear. */
  drag: number;
}

const G = 9.80665; // m/s²
const IN = 0.0254; // m
export const RAD = (2 * Math.PI) / 60; // rad/s per rpm
export const MPH = 0.44704; // m/s

// Educated guesses, the same for both vehicles.
/** Tires rolling on the road, g. */
const ROLLING = 0.015;
/** The most the tires push before they spin, g. */
const GRIP = 0.6;
/** The brake pedal pushed hard, g. */
const BRAKING = 0.7;
/** Share of the red line where the engine's pull starts to fall away. */
const KNEE = 0.5;
/** The clutch holds this many times the engine's full pull. */
const CLUTCH = 1.5;
/** Share of full pull the idle setting gives at idle, and how much more for each share of idle the engine is pulled below it. */
const IDLE_PULL = 0.12;
const IDLE_GAIN = 10;
/** Share of the red line a driver holds the engine at while the clutch slips, moving off flat out. */
const LAUNCH = 0.55;
/** Fuel is cut over the last stretch below the red line, rpm. */
const RED_BAND = 150;
/** How quickly the engine eases onto the speed it is heading for, per second. */
const SETTLE = 8;
/** The starter's own lag, seconds. */
const STARTER_LAG = 0.15;
/** Never more than this much time in one step, seconds. */
const STEP = 1 / 480;

const clamp = (value: number, low: number, high: number) => Math.min(Math.max(value, low), high);

export const tireRadius = (spec: RoadSpec) => (spec.tire / 2) * IN;
/** Road speed, mph, for the driven wheels' rpm. */
export const roadMph = (spec: RoadSpec, wheelRpm: number) => (wheelRpm * RAD * tireRadius(spec)) / MPH;

/** The engine is burning: the throttle (0..1), and the speed its idle setting holds, rpm. */
export interface Fire {
  throttle: number;
  idle: number;
}

/** What the engine is doing in this step. */
export interface EngineDemand {
  /** Null when nothing is burning. */
  fire: Fire | null;
  /** The starter is turning it, rpm. */
  starter: number | null;
}

/** The link to the road: absent in neutral. */
export interface Link {
  /** Turns of the gearbox input for one of the driven wheels, signed: negative in reverse. */
  ratio: number;
  /** The clutch's grip, 0 out .. 1 in. */
  engaged: number;
  /** While the clutch slips, the driver's left foot keeps the engine from being pulled below this, rpm. Null: it does not. */
  keep: number | null;
}

export interface Motion {
  /** Engine speed, rpm. */
  rpm: number;
  /** Vehicle speed, m/s, positive forward. */
  v: number;
  /** Average engine speed over the step, rad/s, for turning the parts; and the gearbox input's, when it is tied to the road. */
  engine: number;
  input: number | null;
}

/** The engine speed a driver holds while the clutch slips: idle off the gas, more with it down. */
export const launchSpeed = (spec: RoadSpec, throttle: number) => spec.idle + (LAUNCH * spec.redline - spec.idle) * throttle;

/** What the engine gives, as a share of its full pull: negative when it holds the vehicle back. */
function pullShare(spec: RoadSpec, rpm: number, fire: Fire | null): number {
  const back = 0.1 + (0.15 * Math.max(rpm, 0)) / spec.redline;
  if (!fire) return -back;
  const hold = IDLE_PULL * clamp(1 + (IDLE_GAIN * (fire.idle - rpm)) / fire.idle, 0, 3);
  const u = Math.max(fire.throttle, hold) * clamp((spec.redline - rpm) / RED_BAND, 0, 1);
  const flat = Math.min(1, (KNEE * spec.redline) / Math.max(rpm, 1));
  return u * flat - (1 - u) * back;
}

/** How fast the engine's speed changes with nothing to pull, rpm a second. */
function freeRate(spec: RoadSpec, rpm: number, demand: EngineDemand): number {
  if (demand.starter !== null) return (demand.starter - rpm) / STARTER_LAG;
  if (!demand.fire) return -spec.revDown;
  const heading = demand.fire.idle + (spec.redline - demand.fire.idle) * demand.fire.throttle;
  return clamp((Math.min(heading, spec.redline) - rpm) * SETTLE, -spec.revDown, spec.revUp);
}

/** Adds a change of speed that only holds the vehicle back: it can stop it, never set it going the other way. */
const holdBack = (speed: number, change: number) => (Math.sign(speed + change) === Math.sign(speed) ? speed + change : 0);

/**
 * Moves the engine and the vehicle on by `seconds`. The engine and the gearbox input are joined by
 * the clutch: locked while it holds what the engine gives, slipping otherwise. The brake and the
 * road only ever slow the vehicle; neither sets it going backward.
 */
export function drive(spec: RoadSpec, rpm: number, v: number, demand: EngineDemand, link: Link | null, brake: number, seconds: number): Motion {
  const r = tireRadius(spec);
  // The push on the vehicle, m/s², for each unit of ratio at the engine's full pull.
  const perRatio = (G * spec.pull) / spec.top;
  const tied = link !== null && link.ratio !== 0;
  const cranking = demand.starter !== null;
  const inputRpm = (speed: number) => (speed / r / RAD) * (link?.ratio ?? 0);
  const push = (ratio: number, share: number) => clamp(perRatio * ratio * share, -GRIP * G, GRIP * G);
  let n = rpm;
  let speed = v;
  let engineSum = 0;
  let inputSum = 0;
  const steps = Math.max(1, Math.ceil(seconds / STEP));
  const h = seconds / steps;
  for (let i = 0; i < steps; i++) {
    // The road and the brake take this much speed off.
    const slow = (G * ROLLING + spec.drag * speed * speed + brake * BRAKING * G) * h;
    const free = freeRate(spec, n, demand);
    if (!tied || !link) {
      n = Math.max(0, n + free * h);
    } else {
      const m = inputRpm(speed);
      const share = pullShare(spec, n, cranking ? null : demand.fire);
      const hold = CLUTCH * link.engaged;
      let together = false;
      if (!cranking && Math.abs(n - m) < 5 && Math.abs(share) <= hold) {
        // Locked: the engine and the vehicle turn as one.
        const change = push(link.ratio, share) * h;
        speed = share < 0 ? holdBack(speed, change) : speed + change;
        together = true;
      } else {
        // Slipping: the clutch drags the faster side down and the slower up. Moving off, the left foot
        // eases it as the engine is pulled down toward what it keeps, and lets it in as the vehicle catches up.
        const toward = Math.sign(n - m);
        const keep = link.keep;
        let ease = 1;
        if (keep !== null && toward > 0) {
          const foot = clamp((n - 0.5 * keep) / (0.5 * keep), 0, 1);
          ease = foot + (1 - foot) * clamp((m / keep - 0.3) / 0.5, 0, 1);
        }
        const carried = hold * ease * toward;
        const nNext = cranking ? n + free * h : n + (free - spec.revUp * carried) * h;
        const change = push(link.ratio, carried) * h;
        const next = carried < 0 ? holdBack(speed, change) : speed + change;
        if (!cranking && toward !== 0 && Math.sign(nNext - inputRpm(next)) !== toward) together = true;
        else n = Math.max(0, nNext);
        speed = next;
      }
      speed = Math.sign(speed) * Math.max(Math.abs(speed) - slow, 0);
      if (together) n = Math.max(0, inputRpm(speed));
      inputSum += inputRpm(speed) * RAD;
    }
    if (!tied) speed = Math.sign(speed) * Math.max(Math.abs(speed) - slow, 0);
    engineSum += n * RAD;
  }
  return { rpm: n, v: speed, engine: engineSum / steps, input: tied ? inputSum / steps : null };
}

/** A vehicle's figures from its reference: the `road.` rows, its idle, and its top gear's overall ratio. */
export function roadSpec(dim: (id: string) => number, from: { idle: string; top: number }): RoadSpec {
  const tire = dim('road.tire_diameter');
  const redline = dim('road.redline');
  const pull = dim('road.pull');
  // At its top speed in top gear the engine's pull just matches the road's.
  const v = dim('road.top_speed') * MPH;
  const rpm = (v / ((tire / 2) * IN) / RAD) * from.top;
  const flat = Math.min(1, (KNEE * redline) / rpm);
  return {
    cranking: dim('road.cranking'),
    idle: dim(from.idle),
    redline,
    tire,
    revUp: dim('road.rev_up'),
    revDown: dim('road.rev_down'),
    pull,
    top: from.top,
    drag: Math.max(G * (pull * flat - ROLLING), 0) / (v * v),
  };
}
