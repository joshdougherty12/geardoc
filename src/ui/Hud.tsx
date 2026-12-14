import { useId } from 'react';
import { benches, vehicle } from '../spec';
import { openPanel } from './Tabs';
import { usePowertrain } from '../state/powertrain';
import { useSim } from '../state/store';

/** Mode controls over the 3D view: where, which rules, and how the view is drawn. */
export function Hud() {
  const workspace = useSim((state) => state.workspace);
  const setWorkspace = useSim((state) => state.setWorkspace);
  const ruleMode = useSim((state) => state.ruleMode);
  const setRuleMode = useSim((state) => state.setRuleMode);
  const tool = useSim((state) => state.tool);
  const setTool = useSim((state) => state.setTool);
  const xray = useSim((state) => state.xray);
  const setXray = useSim((state) => state.setXray);
  const cutaway = usePowertrain((state) => state.cutaway);
  const setCutaway = usePowertrain((state) => state.setCutaway);
  const wiring = useSim((state) => state.wiring);
  const explode = useSim((state) => state.explode);
  const setExplode = useSim((state) => state.setExplode);
  const focusOn = useSim((state) => state.focusOn);
  const id = useId();
  const place = workspace.kind === 'truck' ? 'truck' : `bench:${workspace.root}`;

  return (
    // A labelled group, not role="toolbar": it holds a select, radios and a slider, which use the
    // arrow keys themselves, so each control keeps its own tab stop.
    <div className="hud" role="group" aria-label="View controls">
      <div className="hud-group">
        <label htmlFor={`${id}-place`}>View</label>
        <select
          id={`${id}-place`}
          value={place}
          onChange={(event) => {
            const value = event.target.value;
            setWorkspace(value === 'truck' ? { kind: 'truck' } : { kind: 'bench', root: value.slice('bench:'.length) });
          }}
        >
          <option value="truck">Whole {vehicle.noun}</option>
          <optgroup label="On the workbench">
            {benches.map((bench) => (
              <option key={bench.root} value={`bench:${bench.root}`}>
                {bench.label}
              </option>
            ))}
          </optgroup>
        </select>
      </div>

      <fieldset className="segmented">
        <legend>Rules</legend>
        <input type="radio" id={`${id}-shop`} name={`${id}-rules`} checked={ruleMode === 'shop'} onChange={() => setRuleMode('shop')} />
        <label htmlFor={`${id}-shop`}>Shop Manual</label>
        <input
          type="radio"
          id={`${id}-free`}
          name={`${id}-rules`}
          checked={ruleMode === 'freeform'}
          onChange={() => setRuleMode('freeform')}
        />
        <label htmlFor={`${id}-free`}>Freeform</label>
        <input type="radio" id={`${id}-exam`} name={`${id}-rules`} checked={ruleMode === 'exam'} onChange={() => setRuleMode('exam')} />
        <label htmlFor={`${id}-exam`}>Exam</label>
      </fieldset>

      {ruleMode === 'freeform' && (
        <fieldset className="segmented">
          <legend>Tap</legend>
          <input type="radio" id={`${id}-remove`} name={`${id}-tool`} checked={tool === 'remove'} onChange={() => setTool('remove')} />
          <label htmlFor={`${id}-remove`}>Removes</label>
          <input type="radio" id={`${id}-inspect`} name={`${id}-tool`} checked={tool === 'inspect'} onChange={() => setTool('inspect')} />
          <label htmlFor={`${id}-inspect`}>Inspects</label>
        </fieldset>
      )}

      <div className="hud-group">
        <button type="button" className="toggle" aria-pressed={xray} onClick={() => setXray(!xray)}>
          X-ray
        </button>
        <button type="button" className="toggle" aria-pressed={cutaway} onClick={() => setCutaway(!cutaway)}>
          Cutaway
        </button>
        <button type="button" className="toggle" aria-pressed={wiring} onClick={() => openPanel(wiring ? 'jobs' : 'trace')}>
          Trace
        </button>
        <button type="button" className="toggle" onClick={() => focusOn([])}>
          Frame all
        </button>
      </div>

      {ruleMode === 'freeform' && (
        <div className="hud-group">
          <label htmlFor={`${id}-explode`}>Explode</label>
          <input
            id={`${id}-explode`}
            type="range"
            min={0}
            max={100}
            step={5}
            value={Math.round(explode * 100)}
            aria-valuetext={`${Math.round(explode * 100)} percent`}
            onChange={(event) => setExplode(Number(event.target.value) / 100)}
          />
        </div>
      )}
    </div>
  );
}
