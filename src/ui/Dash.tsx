import { type PointerEvent as ReactPointerEvent, useId, useRef, useState } from 'react';
import { DEG, type Gear, type Range } from '../sim/powertrain';
import { drivetrain, usePowertrain } from '../state/powertrain';
import { Gauges } from './Gauges';

/** Ignition key: one press starts the engine, the next stops it. */
function Ignition() {
  const on = usePowertrain((state) => state.controls.power === 'run');
  const set = usePowertrain((state) => state.set);
  return (
    <div className="dash-item">
      <button type="button" className="ignition" data-on={on || undefined} onClick={() => set({ power: on ? 'off' : 'run' })}>
        <svg viewBox="0 0 48 48" aria-hidden="true">
          <circle className="ink" cx="24" cy="24" r="21" />
          <g className="ignition-key">
            <rect className="fill" x="20.5" y="7" width="7" height="34" rx="3.5" />
            <circle className="hole" cx="24" cy="12.5" r="2" />
          </g>
        </svg>
        <span>
          {on ? 'Stop' : 'Start'}
          <span className="visually-hidden"> the engine</span>
        </span>
      </button>
      <SlowMotion />
    </div>
  );
}

/** Slow motion: the engine is seen turning at 60 rpm at idle, and everything else as much slower. */
function SlowMotion() {
  const slow = usePowertrain((state) => state.controls.slow);
  const set = usePowertrain((state) => state.set);
  return (
    <label className="slow-mo" title="Shows the engine at 60 rpm at idle">
      <input type="checkbox" role="switch" checked={slow} onChange={(event) => set({ slow: event.target.checked })} {...{ switch: '' }} />
      Slow mo
    </label>
  );
}

/** A pedal that is down for as long as it is held, by finger, mouse, Space or Enter. */
function Pedal({ kind, label, down, hold }: { kind: 'clutch' | 'brake' | 'gas'; label: string; down: boolean; hold: (on: boolean) => void }) {
  const release = () => hold(false);
  return (
    <button
      type="button"
      className={`pedal pedal-${kind}`}
      data-down={down || undefined}
      onPointerDown={(event) => {
        if (event.button !== 0) return;
        event.currentTarget.setPointerCapture(event.pointerId);
        hold(true);
      }}
      onPointerUp={release}
      onPointerCancel={release}
      onLostPointerCapture={release}
      onKeyDown={(event) => {
        if (event.key !== ' ' && event.key !== 'Enter') return;
        event.preventDefault();
        if (!event.repeat) hold(true);
      }}
      onKeyUp={release}
      onBlur={release}
      // A long press must hold the pedal, not open a menu.
      onContextMenu={(event) => event.preventDefault()}
    >
      <span className="pedal-pad" aria-hidden="true" />
      <span>
        {label}
        <span className="visually-hidden"> pedal, hold to press</span>
      </span>
    </button>
  );
}

function Pedals() {
  const set = usePowertrain((state) => state.set);
  const clutch = usePowertrain((state) => state.controls.clutchPressed || state.telemetry.clutchDown);
  const brake = usePowertrain((state) => state.controls.brake);
  const gas = usePowertrain((state) => state.controls.gas > 0);
  return (
    <div className="dash-item pedals">
      <Pedal kind="clutch" label="Clutch" down={clutch} hold={(on) => set({ clutchPressed: on })} />
      <Pedal kind="brake" label="Brake" down={brake} hold={(on) => set({ brake: on })} />
      <Pedal kind="gas" label="Gas" down={gas} hold={(on) => set({ gas: on ? 1 : 0 })} />
    </div>
  );
}

interface Slot<T extends string> {
  id: T;
  name: string;
  /** Where the knob sits for it, and where its letter is drawn. */
  at: [number, number];
  text: [number, number];
}

/**
 * A shift lever seen from above: drag the knob along its slots, or tap where it should go.
 * Underneath it is a group of radio buttons, for the keyboard and screen readers.
 */
function Shifter<T extends string>(props: {
  legend: string;
  className: string;
  size: [number, number];
  path: string;
  slots: readonly Slot<T>[];
  /** The slot a point belongs to, and where the knob goes while dragged there. */
  pick: (x: number, y: number) => T;
  follow: (x: number, y: number) => [number, number];
  value: T;
  onChange: (value: T) => void;
}) {
  const { legend, className, size, path, slots, pick, follow, value, onChange } = props;
  const name = useId();
  const [drag, setDrag] = useState<[number, number] | null>(null);
  const [x, y] = drag ?? slots.find((slot) => slot.id === value)?.at ?? [0, 0];
  const move = (event: ReactPointerEvent<SVGSVGElement>) => {
    const box = event.currentTarget.getBoundingClientRect();
    const px = ((event.clientX - box.left) / box.width) * size[0];
    const py = ((event.clientY - box.top) / box.height) * size[1];
    setDrag(follow(px, py));
    const next = pick(px, py);
    if (next !== value) onChange(next);
  };
  return (
    <fieldset className={`dash-item shifter ${className}`}>
      <legend className="visually-hidden">{legend}</legend>
      {slots.map((slot) => (
        <input key={slot.id} type="radio" name={name} aria-label={slot.name} checked={slot.id === value} onChange={() => onChange(slot.id)} />
      ))}
      <svg
        viewBox={`0 0 ${size[0]} ${size[1]}`}
        aria-hidden="true"
        data-drag={drag ? true : undefined}
        onPointerDown={(event) => {
          if (event.button !== 0) return;
          event.currentTarget.setPointerCapture(event.pointerId);
          move(event);
        }}
        onPointerMove={(event) => {
          if (event.currentTarget.hasPointerCapture(event.pointerId)) move(event);
        }}
        onLostPointerCapture={() => setDrag(null)}
      >
        <path className="gate" d={path} />
        {slots.map((slot) => (
          <text key={slot.id} x={slot.text[0]} y={slot.text[1]} className={slot.id === value ? 'chosen' : undefined}>
            {slot.id}
          </text>
        ))}
        <circle className="knob" r="9" style={{ transform: `translate(${x}px, ${y}px)` }} />
      </svg>
    </fieldset>
  );
}

// The gears, where this vehicle's shift pattern has them. Three gates, left to right.
const COL = [22, 54, 86] as const;
const ROW = [26, 48, 70] as const;
const GEAR_NAMES: Record<Gear, string> = { R: 'Reverse', N: 'Neutral', '1': 'First', '2': 'Second', '3': 'Third', '4': 'Fourth' };
type Gate = 0 | 1 | 2;
const gates = [0, 1, 2] as const;
/** The gear at one end of a gate: 0 forward, 1 back. */
const gearAt = (gate: Gate, end: 0 | 1): Gear | null => drivetrain.pattern[gate]?.[end] ?? null;
/** Neutral is where the lever rests: in the gate of third and fourth. */
const REST = gates.find((gate) => gearAt(gate, 0) === '3') ?? 1;
const NEUTRAL: Slot<Gear> = { id: 'N', name: GEAR_NAMES.N, at: [COL[REST], ROW[1]], text: [104, ROW[1] + 4] };
const GEAR_SLOTS = [
  NEUTRAL,
  ...gates.flatMap((gate) =>
    ([0, 1] as const).flatMap((end): Slot<Gear>[] => {
      const id = gearAt(gate, end);
      return id ? [{ id, name: GEAR_NAMES[id], at: [COL[gate], ROW[end * 2] ?? ROW[1]], text: [COL[gate], end === 0 ? 12 : 91] }] : [];
    }),
  ),
].toSorted((a, b) => 'RN1234'.indexOf(a.id) - 'RN1234'.indexOf(b.id));
const GEAR_PATH = [
  ...gates.map((gate) => `M${COL[gate]} ${gearAt(gate, 0) ? ROW[0] : ROW[1]}V${gearAt(gate, 1) ? ROW[2] : ROW[1]}`),
  `M${COL[0]} ${ROW[1]}H${COL[2]}`,
].join('');
const gateAt = (x: number): Gate => (x < 38 ? 0 : x < 70 ? 1 : 2);
const clamp = (value: number, lo: number, hi: number) => Math.min(Math.max(value, lo), hi);
function pickGear(x: number, y: number): Gear {
  const gate = gateAt(x);
  return (y < 37 ? gearAt(gate, 0) : y > 59 ? gearAt(gate, 1) : null) ?? 'N';
}
function followGear(x: number, y: number): [number, number] {
  const gate = gateAt(x);
  if (Math.abs(y - ROW[1]) < 11 || !gearAt(gate, y < ROW[1] ? 0 : 1)) return [clamp(x, COL[0], COL[2]), ROW[1]];
  return [COL[gate], clamp(y, ROW[0], ROW[2])];
}

const RANGE_Y = { '2H': 14, '4H': 38, N: 62, '4L': 86 } as const;
const RANGE_SLOTS: Slot<Range>[] = (['2H', '4H', 'N', '4L'] as const).map((id) => ({
  id,
  name: { '2H': 'Two-wheel high', '4H': 'Four-wheel high', N: 'Neutral', '4L': 'Four-wheel low' }[id],
  at: [16, RANGE_Y[id]],
  text: [38, RANGE_Y[id] + 4],
}));
const RANGE_ORDER = ['2H', '4H', 'N', '4L'] as const;
const pickRange = (_x: number, y: number): Range => RANGE_ORDER[clamp(Math.round((y - 14) / 24), 0, 3)] ?? '2H';

function Levers() {
  const gear = usePowertrain((state) => state.controls.gear);
  const set = usePowertrain((state) => state.set);
  return (
    <>
      <Shifter
        legend="Gear"
        className="shifter-gear"
        size={[112, 96]}
        path={GEAR_PATH}
        slots={GEAR_SLOTS}
        pick={pickGear}
        follow={followGear}
        value={gear}
        onChange={(value) => set({ gear: value })}
      />
      {drivetrain.fourWheelDrive && <TransferCase />}
    </>
  );
}

function TransferCase() {
  const range = usePowertrain((state) => state.controls.range);
  const locked = usePowertrain((state) => state.controls.hubs === 'LOCK');
  const set = usePowertrain((state) => state.set);
  return (
    <>
      <Shifter
        legend="Transfer case"
        className="shifter-range"
        size={[56, 100]}
        path="M16 14V86"
        slots={RANGE_SLOTS}
        pick={pickRange}
        follow={(_x, y) => [16, clamp(y, 14, 86)]}
        value={range}
        onChange={(value) => set({ range: value })}
      />
      <button type="button" className="hubs" onClick={() => set({ hubs: locked ? 'FREE' : 'LOCK' })}>
        Hubs
        <strong>{locked ? 'Locked' : 'Free'}</strong>
      </button>
    </>
  );
}

const STEER_LOCK = drivetrain.steering.lock;
/** Air conditioning and speed control, on a vehicle that has them. */
function Switches() {
  const ac = usePowertrain((state) => state.controls.ac);
  const cruise = usePowertrain((state) => state.controls.cruise);
  const on = usePowertrain((state) => state.controls.power === 'run');
  const set = usePowertrain((state) => state.set);
  const hasCruise = drivetrain.speedControl === true;
  if (!drivetrain.airConditioning && !hasCruise) return null;
  return (
    <div className="dash-item switches">
      {drivetrain.airConditioning && (
        <button type="button" className="hubs" onClick={() => set({ ac: !ac })}>
          A/C
          <strong>{ac ? 'On' : 'Off'}</strong>
        </button>
      )}
      {hasCruise && (
        <button type="button" className="hubs" disabled={!on} onClick={() => set({ cruise: !cruise })}>
          Cruise
          <strong>{cruise ? 'Set' : 'Off'}</strong>
        </button>
      )}
    </div>
  );
}

/** How far the wheel turns for each degree the hand goes round: one lap of the hand is lock. */
const WHEEL_GAIN = 2;

/** Steering wheel: drag it round, or use the arrow keys. It stays where it is left; double-click to straighten up. */
function SteeringWheel() {
  const steer = usePowertrain((state) => state.controls.steer);
  const set = usePowertrain((state) => state.set);
  const last = useRef<number | null>(null);
  const turn = (to: number) => set({ steer: clamp(to, -STEER_LOCK, STEER_LOCK) });
  const degrees = Math.round(steer / DEG);
  const angle = (event: ReactPointerEvent<HTMLDivElement>) => {
    const box = event.currentTarget.getBoundingClientRect();
    return Math.atan2(event.clientY - (box.top + box.height / 2), event.clientX - (box.left + box.width / 2));
  };
  return (
    <div
      className="dash-item wheel"
      role="slider"
      tabIndex={0}
      aria-label="Steering wheel"
      aria-valuemin={-720}
      aria-valuemax={720}
      aria-valuenow={degrees}
      aria-valuetext={degrees === 0 ? 'Straight ahead' : `${Math.abs(degrees)} degrees ${degrees < 0 ? 'left' : 'right'}`}
      title="Drag to steer. Double-click to straighten up."
      onPointerDown={(event) => {
        if (event.button !== 0) return;
        event.currentTarget.setPointerCapture(event.pointerId);
        last.current = angle(event);
      }}
      onPointerMove={(event) => {
        if (last.current === null || !event.currentTarget.hasPointerCapture(event.pointerId)) return;
        const now = angle(event);
        const step = Math.atan2(Math.sin(now - last.current), Math.cos(now - last.current));
        last.current = now;
        turn(usePowertrain.getState().controls.steer + step * WHEEL_GAIN);
      }}
      onLostPointerCapture={() => {
        last.current = null;
      }}
      onDoubleClick={() => turn(0)}
      onKeyDown={(event) => {
        const step = { ArrowLeft: -30, ArrowDown: -30, ArrowRight: 30, ArrowUp: 30, PageDown: -180, PageUp: 180 }[event.key];
        if (step !== undefined) turn(steer + step * DEG);
        else if (event.key === 'Home') turn(-STEER_LOCK);
        else if (event.key === 'End') turn(STEER_LOCK);
        else if (event.key === 'Enter') turn(0);
        else return;
        event.preventDefault();
      }}
    >
      <svg viewBox="0 0 96 96" aria-hidden="true" style={{ transform: `rotate(${steer}rad)` }}>
        <circle className="rim" cx="48" cy="48" r="40" />
        <path className="spoke" d="M11 58 38 50M85 58 58 50" />
        <rect className="fill" x="35" y="39" width="26" height="20" rx="7" />
        <path className="mark" d="M48 5v6" />
      </svg>
    </div>
  );
}

/** What is turning, and how fast. */
function Readout() {
  const t = usePowertrain((state) => state.telemetry);
  const rpm = (value: number) => `${Math.round(Math.abs(value))} rpm`;
  const rows: [string, string][] = [
    ['Firing', `#${t.firing}`],
    ['No. 1', t.stroke],
    ['Rotor', `${t.rotor}°`],
    ['Ratio', t.gear === 'N' ? '–' : `${drivetrain.printed[t.gear].toFixed(2)}:1`],
    ['Driveshaft', rpm(t.driveshaftRpm)],
    ['Rear wheels', rpm(t.rearWheelRpm)],
  ];
  return (
    <dl className="readout">
      {rows.map(([name, value]) => (
        <div key={name}>
          <dt>{name}</dt>
          <dd>{value}</dd>
        </div>
      ))}
    </dl>
  );
}

/** Things that are not on a dashboard: holding the crank still and turning it by hand. */
function More() {
  const paused = usePowertrain((state) => state.controls.paused);
  const on = usePowertrain((state) => state.controls.power === 'run');
  const firing = usePowertrain((state) => state.telemetry.firing);
  const set = usePowertrain((state) => state.set);
  const step = usePowertrain((state) => state.step);
  const toTdc = usePowertrain((state) => state.toTdc);
  return (
    <details className="dash-more">
      <summary aria-label="More engine controls">⋯</summary>
      <div className="dash-menu">
        {drivetrain.readout ? <Readout /> : <p>Cylinder {firing} on power</p>}
        {on && (
          <button type="button" className="quiet" onClick={() => set({ paused: !paused })}>
            {paused ? 'Resume' : 'Pause'}
          </button>
        )}
        <button type="button" className="quiet" onClick={() => step()}>
          Turn 15°
        </button>
        <button type="button" className="quiet" onClick={toTdc}>
          No. 1 to TDC
        </button>
      </div>
    </details>
  );
}

/** The driving controls over the 3D view: steering wheel, key, pedals and levers. */
export function Dash() {
  const open = usePowertrain((state) => state.open);
  const setOpen = usePowertrain((state) => state.setOpen);
  const on = usePowertrain((state) => state.controls.power === 'run');
  const id = useId();
  return (
    <section className="dash" aria-label="Driving controls">
      {open && (
        <div id={id} className="dash-body">
          <SteeringWheel />
          <Gauges />
          <Ignition />
          <Pedals />
          <Levers />
          <Switches />
          <More />
        </div>
      )}
      <button type="button" className="dash-fold" aria-expanded={open} aria-controls={open ? id : undefined} onClick={() => setOpen(!open)}>
        {open ? (
          <>
            <span aria-hidden="true">▾</span>
            <span className="visually-hidden">Hide the driving controls</span>
          </>
        ) : (
          <>Drive{on ? ' · running' : ''}</>
        )}
      </button>
    </section>
  );
}
