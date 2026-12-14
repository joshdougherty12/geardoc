import { type RefObject, useEffect, useMemo, useRef } from 'react';
import type { DriveState } from '../sim/powertrain';
import { roadMph } from '../sim/road';
import { current, drivetrain, usePowertrain, watch } from '../state/powertrain';

/** A dial's needle sweeps from 120° left of straight up to 120° right of it. */
const SWEEP = 120;
const C = 32;

const angleOf = (value: number, top: number) => -SWEEP + (2 * SWEEP * Math.min(Math.max(value, 0), top)) / top;
const at = (degrees: number, r: number): [number, number] => [C + r * Math.sin((degrees * Math.PI) / 180), C - r * Math.cos((degrees * Math.PI) / 180)];

function arc(from: number, to: number, r: number): string {
  const [x0, y0] = at(from, r);
  const [x1, y1] = at(to, r);
  return `M${x0.toFixed(2)} ${y0.toFixed(2)}A${r} ${r} 0 ${to - from > 180 ? 1 : 0} 1 ${x1.toFixed(2)} ${y1.toFixed(2)}`;
}

const { road } = drivetrain;
/** The tachometer reads a thousand past the red line. */
const TACH_TOP = (Math.ceil(road.redline / 1000) + 1) * 1000;

/** The speedometer reads as fast as top gear goes at the red line, in twenties. */
function speedTop(mods: ReadonlySet<string>): number {
  const top = { ...current().shift, s12: 0, rev: 0, s34: drivetrain.travel.fourth, tc: 0, clutch: 0 };
  const k = drivetrain.speeds(top, { faults: new Set(), mods });
  return Math.max(Math.ceil(roadMph(road, road.redline * Math.abs(k.rearCarrier)) / 20) * 20, 40);
}

interface DialProps {
  label: string;
  unit: string;
  top: number;
  step: number;
  /** Numbers every this many steps, and how they are written. */
  every: number;
  write: (value: number) => string;
  red?: number;
  needle: RefObject<SVGGElement | null>;
  value: RefObject<HTMLSpanElement | null>;
}

function Dial({ label, unit, top, step, every, write, red, needle, value }: DialProps) {
  const ticks = Array.from({ length: Math.round(top / step) + 1 }, (_, i) => i * step);
  return (
    <div className="gauge">
      <svg viewBox="0 2 64 48" aria-hidden="true">
        <path className="gauge-face" d={arc(-SWEEP, SWEEP, 28)} />
        {red !== undefined && <path className="gauge-red" d={arc(angleOf(red, top), SWEEP, 27)} />}
        {ticks.map((tick, i) => {
          const a = angleOf(tick, top);
          const major = i % every === 0;
          const [x0, y0] = at(a, 28);
          const [x1, y1] = at(a, major ? 23.5 : 25.5);
          const [tx, ty] = at(a, 18);
          return (
            <g key={tick}>
              <line className="gauge-tick" x1={x0} y1={y0} x2={x1} y2={y1} />
              {major && (
                <text className="gauge-number" x={tx} y={ty + 2.5}>
                  {write(tick)}
                </text>
              )}
            </g>
          );
        })}
        <g ref={needle} className="gauge-needle" style={{ transform: `rotate(${-SWEEP}deg)` }}>
          <line x1={C} y1={C + 4} x2={C} y2={C - 25} />
        </g>
        <circle className="gauge-hub" cx={C} cy={C} r="2.25" />
      </svg>
      <span className="gauge-value">
        <span className="visually-hidden">{label} </span>
        <span ref={value}>0</span> <small>{unit}</small>
      </span>
    </div>
  );
}

/** A small tachometer and speedometer: the real engine's speed, and the road speed its gears and tires make of it. */
export function Gauges() {
  const tachNeedle = useRef<SVGGElement>(null);
  const tachValue = useRef<HTMLSpanElement>(null);
  const speedNeedle = useRef<SVGGElement>(null);
  const speedValue = useRef<HTMLSpanElement>(null);
  const mods = usePowertrain((state) => state.controls.mods);
  const top = useMemo(() => speedTop(mods), [mods]);
  // The needle is moved outside React, so it reads the scale from here.
  const speedoTop = useRef(top);
  speedoTop.current = top;

  useEffect(() => {
    let written = 0;
    const show = (s: DriveState) => {
      const mph = Math.abs(roadMph(road, s.wheel));
      tachNeedle.current?.style.setProperty('transform', `rotate(${angleOf(s.rpm, TACH_TOP)}deg)`);
      speedNeedle.current?.style.setProperty('transform', `rotate(${angleOf(mph, speedoTop.current)}deg)`);
      // The figures change ten times a second at most, so they can be read.
      const now = performance.now();
      if (now - written < 100) return;
      written = now;
      if (tachValue.current) tachValue.current.textContent = String(Math.round(s.rpm / 10) * 10);
      if (speedValue.current) speedValue.current.textContent = String(Math.round(mph));
    };
    return watch(show);
  }, []);

  return (
    <div className="dash-item gauges" role="group" aria-label="Gauges">
      <Dial label="Engine speed" unit="rpm" top={TACH_TOP} step={500} every={2} write={(v) => String(v / 1000)} red={road.redline} needle={tachNeedle} value={tachValue} />
      <Dial label="Road speed" unit="mph" top={top} step={10} every={top > 100 ? 4 : 2} write={String} needle={speedNeedle} value={speedValue} />
    </div>
  );
}
