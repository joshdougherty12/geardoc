import { useEffect, useMemo } from 'react';
import { jobById, specIndex } from '../spec';
import { mappable } from '../sim/boltmap';
import { groupParent, nodeIds } from '../sim/model';
import { firstOpen, isReversible, orderedGroup, stepDone, stepTargets, torqueLines, unmodelled } from '../sim/walkthrough';
import { useBench } from '../state/bench';
import { runSteps, useSim, worldOf } from '../state/store';
import { Torque } from './SpecDetails';

/** The job in hand: the step, its torque on the way back together, and one button that does it. */
export function Walkthrough() {
  const run = useSim((state) => state.run);
  const removed = useSim((state) => state.removed);
  const workspace = useSim((state) => state.workspace);
  const gotoStep = useSim((state) => state.gotoStep);
  const nextStep = useSim((state) => state.nextStep);
  const setDirection = useSim((state) => state.setDirection);
  const endJob = useSim((state) => state.endJob);
  const focusOn = useSim((state) => state.focusOn);

  const openSheet = useBench((state) => state.open);

  const job = jobById(run?.jobId);
  const steps = useMemo(() => runSteps(run), [run?.jobId, run?.direction]);
  const index = run?.step ?? 0;
  const step = steps[index];

  // Frame what the step works on whenever the step changes.
  useEffect(() => {
    if (!step) return;
    const world = worldOf({ removed, workspace });
    const targets = stepTargets(specIndex, world, step);
    let ids = targets.length > 0 ? targets : step.ids.flatMap((id) => nodeIds(specIndex, id));
    // Fasteners the model does not draw: frame the part they hold.
    if (ids.length === 0) ids = unmodelled(specIndex, step).map(groupParent).filter((id) => specIndex.parts.has(id));
    // A job that opens with something to do by hand starts from the whole view.
    if (ids.length > 0 || index === 0) focusOn(ids.length > 0 ? ids : null);
    // Only on a new step: not on every part that comes off.
  }, [run?.jobId, run?.direction, index]);

  // The step got done by tapping the parts themselves: move on.
  useEffect(() => {
    if (!run || !step) return;
    const world = worldOf({ removed, workspace });
    if (stepDone(specIndex, world, step, run.acked)) gotoStep(firstOpen(specIndex, world, steps, run.acked, index + 1));
  }, [removed]);

  if (!run || !job) return null;
  const close = () => {
    endJob();
    // The card and its button are gone: carry on from the job list.
    requestAnimationFrame(() => document.getElementById('jobs-title')?.focus());
  };
  const reversible = isReversible(job);
  const torques = step ? torqueLines(specIndex, step) : [];
  const ordered = step?.action === 'install' && orderedGroup(specIndex, step);
  const bolts = step?.action === 'remove' ? mappable(specIndex, step.ids) : [];
  const reassemble = !step && reversible && run.direction === 'off';

  return (
    <section className="card job" aria-labelledby="job-title">
      <div className="card-head">
        <h2 id="job-title">{job.title}</h2>
        <button type="button" className="quiet close" aria-label="Close job" onClick={close}>
          ×
        </button>
      </div>
      <progress aria-label="Job progress" max={steps.length} value={index} />
      <div className="job-step" aria-live="polite">
        <p className="job-text">{step ? step.text : reassemble ? 'Everything is off.' : 'Job done.'}</p>
        {torques.length > 0 && (
          <ul className="torques" role="list">
            {torques.map((line) => (
              <li key={`${line.label} ${line.torque}`}>
                <span>{line.label}</span> <Torque torque={line.torque} standard={line.standard} />
              </li>
            ))}
          </ul>
        )}
        {ordered && <p className="job-note">Tighten in the numbered order.</p>}
        {step?.note && <p className="job-note">{step.note}</p>}
      </div>
      <button type="button" className="next" onClick={step ? nextStep : reassemble ? () => setDirection('on') : close}>
        {step ? 'Next' : reassemble ? 'Reassemble' : 'Done'}
      </button>
      {reversible && (
        <div className="job-links">
          <button type="button" className="link" onClick={() => openSheet({ kind: 'prep', jobs: [job.id] })}>
            Shop list
          </button>
          {bolts.length > 0 && (
            <button type="button" className="link" onClick={() => openSheet({ kind: 'bolts', title: step?.text.replace(/^Remove (the )?/, '') ?? job.title, groups: bolts })}>
              Bolt map
            </button>
          )}
        </div>
      )}
    </section>
  );
}
