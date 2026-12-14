import { lazy, Suspense, useEffect, useId, useState, useSyncExternalStore } from 'react';
import { benches, jobById, vehicle } from './spec';
import { useBench } from './state/bench';
import { useDiagnose } from './state/diagnose';
import { useGarage } from './state/garage';
import { useMeter } from './state/meter';
import { usePowertrain } from './state/powertrain';
import { useSim } from './state/store';
import { Dash } from './ui/Dash';
import { Diagnose } from './ui/Diagnose';
import { Exam } from './ui/Exam';
import { Garage } from './ui/Garage';
import { Hud } from './ui/Hud';
import { Inspector } from './ui/Inspector';
import { JobSearch } from './ui/JobSearch';
import { Meter } from './ui/Meter';
import { Notice } from './ui/Notice';
import { PrepList } from './ui/PrepList';
import { ProjectStatus } from './ui/ProjectStatus';
import { RemovedParts } from './ui/RemovedParts';
import { tabId, Tabs } from './ui/Tabs';
import { Trace } from './ui/Trace';
import { Walkthrough } from './ui/Walkthrough';

// three.js is most of the bundle; loading it separately lets the page shell paint first.
const Viewer = lazy(() => import('./scene/Viewer').then((module) => ({ default: module.Viewer })));
const BoltMapSheet = lazy(() => import('./ui/BoltMap').then((module) => ({ default: module.BoltMapSheet })));

const TITLE = `GearDoc · ${vehicle.name}`;

/**
 * Reads the address once at start: `?job=head_gasket&dir=on`, `?bench=eng.carb`,
 * `?rules=freeform`, `?xray=1`, `?wiring=ignition`. A link to a job opens it.
 */
function readAddress() {
  const params = new URLSearchParams(window.location.search);
  const sim = useSim.getState();
  const bench = params.get('bench');
  if (bench && benches.some((entry) => entry.root === bench)) sim.setWorkspace({ kind: 'bench', root: bench });
  const rules = params.get('rules');
  if (rules === 'freeform' || rules === 'exam') useSim.setState({ ruleMode: rules });
  if (params.get('xray') === '1') sim.setXray(true);
  const wiring = params.get('wiring');
  if (wiring !== null) {
    const known = wiring.split(',').filter((name) => vehicle.circuits.some((circuit) => circuit.id === name));
    sim.setPanel('trace');
    if (known.length > 0) sim.trace(known);
  }
  const job = params.get('job');
  if (job && jobById(job)) sim.startJob(job, params.get('dir') === 'on' ? 'on' : 'off');
  useSim.setState({ notice: null });
}

/** Keeps the address and the tab title on the job being worked, so a walkthrough can be linked to. */
function useAddressSync() {
  useEffect(() => {
    readAddress();
    const write = () => {
      const { run, workspace, ruleMode } = useSim.getState();
      const params = new URLSearchParams(window.location.search);
      const job = jobById(run?.jobId);
      for (const key of ['job', 'dir', 'bench', 'rules']) params.delete(key);
      if (job && run) {
        params.set('job', job.id);
        if (run.direction === 'on') params.set('dir', 'on');
      } else if (workspace.kind === 'bench') params.set('bench', workspace.root);
      if (ruleMode !== 'shop') params.set('rules', ruleMode);
      const query = params.toString();
      const url = `${window.location.pathname}${query ? `?${query}` : ''}${window.location.hash}`;
      if (url !== `${window.location.pathname}${window.location.search}${window.location.hash}`) {
        // A sandboxed frame (an embedded preview) may refuse to change the address; the app works without it.
        try {
          window.history.replaceState(null, '', url);
        } catch {
          /* address stays as it is */
        }
      }
      document.title = job ? `${job.title} · ${TITLE}` : TITLE;
    };
    write();
    return useSim.subscribe((state, previous) => {
      if (state.run !== previous.run || state.workspace !== previous.workspace || state.ruleMode !== previous.ruleMode) write();
    });
  }, []);
}

const wideQuery = '(min-width: 56rem)';
function useWide(): boolean {
  return useSyncExternalStore(
    (notify) => {
      const query = window.matchMedia(wideQuery);
      query.addEventListener('change', notify);
      return () => query.removeEventListener('change', notify);
    },
    () => window.matchMedia(wideQuery).matches,
  );
}

export function App() {
  useAddressSync();
  const workspace = useSim((state) => state.workspace);
  const ruleMode = useSim((state) => state.ruleMode);
  const run = useSim((state) => state.run);
  const wiring = useSim((state) => state.wiring);
  const panel = useSim((state) => state.panel);
  const measuring = useDiagnose((state) => state.check !== null);
  const sheet = useBench((state) => state.sheet);
  const wide = useWide();
  const [open, setOpen] = useState(true);
  const bodyId = useId();
  const bench = workspace.kind === 'bench' ? benches.find((entry) => entry.root === workspace.root) : undefined;
  const job = ruleMode === 'exam' ? <Exam /> : <Walkthrough />;
  const place = bench ? `Workbench: ${bench.label}` : `Whole ${vehicle.noun} in the shop bay`;

  return (
    <div className="app">
      <div className="layout" data-panel={wide && !open ? 'hidden' : undefined}>
        <header className="topbar">
          <h1>GearDoc</h1>
          <p>{bench ? place : vehicle.name}</p>
          {wide && (
            <button type="button" className="panel-toggle" aria-expanded={open} aria-controls={bodyId} onClick={() => setOpen(!open)}>
              {open ? 'Hide panel' : 'Show panel'}
            </button>
          )}
        </header>
        <main className="stage">
          <Suspense fallback={<div className="viewer viewer-loading">Loading 3D view…</div>}>
            <Viewer label={`Interactive 3D view: ${place}`} />
          </Suspense>
          <Hud />
          {/* With the panel folded away, the job in hand stays on as a small card. */}
          {!open && run && (
            <div className="job-float">
              {job}
            </div>
          )}
          {/* On a phone the meter is in the open panel instead, off the little that shows of the view. */}
          {!run && wiring && (panel === 'trace' || measuring) && (wide || !open) && <Meter />}
          <div className="stage-foot">
            <Notice />
            <Dash />
          </div>
        </main>
        <aside className="panel" aria-label="Service panel">
          {!wide && (
            <div className="sheet-bar">
              {run ? <p className="sheet-title">{ruleMode === 'exam' ? 'Shop Exam' : 'Job'}</p> : <Tabs onOpen={() => setOpen(true)} />}
              <button type="button" className="quiet" aria-expanded={open} aria-controls={bodyId} onClick={() => setOpen(!open)}>
                {open ? 'Hide' : 'Show'}
                <span className="visually-hidden"> panel</span>
              </button>
            </div>
          )}
          {wide && !run && <Tabs onOpen={() => {}} />}
          <div id={bodyId} className="panel-body" hidden={!open} {...(run ? {} : { role: 'tabpanel', 'aria-labelledby': tabId(panel) })}>
            {/* A job on the go has the panel to itself. */}
            {run && open && job}
            <Inspector />
            {!run && panel === 'jobs' && <JobSearch />}
            {!run && panel === 'trace' && <Trace meter={!wide && wiring} />}
            {!run && panel === 'diagnose' && <Diagnose />}
            {!run && panel === 'garage' && <Garage />}
            {(run ? ruleMode !== 'exam' : panel === 'jobs') && <RemovedParts />}
            {!run && panel === 'jobs' && <ProjectStatus />}
          </div>
        </aside>
      </div>
      {sheet?.kind === 'prep' && <PrepList jobs={sheet.jobs} />}
      {sheet?.kind === 'bolts' && (
        <Suspense fallback={null}>
          <BoltMapSheet title={sheet.title} groups={sheet.groups} />
        </Suspense>
      )}
    </div>
  );
}

// For scripted checks of the built app (headless browser): the state stores, and the 3D view's
// nodes once it has loaded. Read-only use intended.
declare global {
  interface Window {
    geardoc?: {
      useSim: typeof useSim;
      usePowertrain: typeof usePowertrain;
      useGarage: typeof useGarage;
      useMeter: typeof useMeter;
      useDiagnose: typeof useDiagnose;
      registry?: unknown;
      view?: unknown;
    };
  }
}
window.geardoc = { useSim, usePowertrain, useGarage, useMeter, useDiagnose };
