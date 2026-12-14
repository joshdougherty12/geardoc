import { type PointerEvent as ReactPointerEvent, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import { KEYS } from '../sim/electrics';
import { useGarage } from '../state/garage';
import { keyNow, meterFace, type MeterMode, testPoint, useMeter } from '../state/meter';
import { usePowertrain } from '../state/powertrain';
import { useSim } from '../state/store';

/** What the meter reads, kept up with the simulation. */
export function useFace() {
  usePowertrain((state) => state.telemetry);
  usePowertrain((state) => state.controls);
  useSim((state) => state.removed);
  useGarage((state) => state.absent);
  useMeter();
  return meterFace();
}

const REACH = 48;

/** The test point nearest a place on the screen, if one is close enough. */
function nearest(x: number, y: number): string | undefined {
  let best: string | undefined;
  let distance = REACH;
  for (const point of document.querySelectorAll<HTMLElement>('.test-point')) {
    const box = point.getBoundingClientRect();
    const away = Math.hypot(box.left + box.width / 2 - x, box.top + box.height / 2 - y);
    if (away < distance) {
      distance = away;
      best = point.dataset.point;
    }
  }
  return best;
}

/** A meter lead: drag its tip onto a test point, or tap it and then the point. */
function LeadButton({ lead, name }: { lead: 'red' | 'black' | 'vac'; name: string }) {
  const on = useMeter((state) => state[lead]);
  const armed = useMeter((state) => lead === 'vac' || state.armed === lead);
  const arm = useMeter((state) => state.arm);
  const touch = useMeter((state) => state.touch);
  const from = useRef<{ x: number; y: number } | null>(null);
  const [tip, setTip] = useState<{ x: number; y: number } | null>(null);
  const drop = (event: ReactPointerEvent) => {
    if (!from.current) return;
    from.current = null;
    if (tip) {
      const point = nearest(event.clientX, event.clientY);
      if (point) touch(point, lead);
    }
    setTip(null);
  };
  return (
    <button
      type="button"
      className={`lead lead-${lead}`}
      aria-pressed={armed}
      onClick={() => lead !== 'vac' && arm(lead)}
      onPointerDown={(event) => {
        if (event.button !== 0) return;
        event.currentTarget.setPointerCapture(event.pointerId);
        from.current = { x: event.clientX, y: event.clientY };
      }}
      onPointerMove={(event) => {
        const start = from.current;
        if (!start || (!tip && Math.hypot(event.clientX - start.x, event.clientY - start.y) < 6)) return;
        setTip({ x: event.clientX, y: event.clientY });
      }}
      onPointerUp={drop}
      onPointerCancel={() => {
        from.current = null;
        setTip(null);
      }}
    >
      <span className="lead-dot" aria-hidden="true" />
      <span className="visually-hidden">{name}: </span>
      {testPoint(on)?.label ?? 'Tap a point'}
      {tip && createPortal(<span className={`lead-tip lead-tip-${lead}`} aria-hidden="true" style={{ left: tip.x, top: tip.y }} />, document.body)}
    </button>
  );
}

const MODES: { id: MeterMode; label: string; name: string }[] = [
  { id: 'V', label: 'V', name: 'Volts DC' },
  { id: 'Ω', label: 'Ω', name: 'Ohms' },
  { id: 'vac', label: 'Vac', name: 'Vacuum' },
];

/** A multimeter and a vacuum gauge in one, over the 3D view. */
export function Meter() {
  const face = useFace();
  const mode = useMeter((state) => state.mode);
  const setMode = useMeter((state) => state.setMode);
  const setKey = useMeter((state) => state.setKey);
  const key = keyNow();
  return (
    <section className={`meter meter-${mode === 'vac' ? 'vac' : 'volt'}`} aria-label="Meter">
      <output className="meter-face">
        {face?.figure ?? '—'} <small>{face?.unit ?? (mode === 'vac' ? 'in-Hg' : mode)}</small>
      </output>
      <div className="meter-row" role="group" aria-label="Meter setting">
        {MODES.map((each) => (
          <button key={each.id} type="button" aria-pressed={mode === each.id} onClick={() => setMode(each.id)}>
            <span aria-hidden="true">{each.label}</span>
            <span className="visually-hidden">{each.name}</span>
          </button>
        ))}
      </div>
      {mode === 'vac' ? (
        <LeadButton lead="vac" name="Gauge hose" />
      ) : (
        <>
          <LeadButton lead="red" name="Red lead" />
          <LeadButton lead="black" name="Black lead" />
        </>
      )}
      <div className="meter-row" role="group" aria-label="Ignition key">
        {KEYS.map((each) => (
          <button key={each} type="button" aria-pressed={key === each} onClick={() => setKey(each)}>
            {each}
          </button>
        ))}
      </div>
    </section>
  );
}
