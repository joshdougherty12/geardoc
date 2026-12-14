import { create } from 'zustand';
import { vehicle } from '../spec';
import type { Symptom, SymptomCheck } from '../registry/types';
import type { DriveFault } from '../sim/powertrain';
import { fits } from '../registry/build';
import type { Build } from '../registry/types';
import { useMeter } from './meter';
import { usePowertrain } from './powertrain';
import { useSim, type Workspace } from './store';

interface DiagnoseState {
  id: string | null;
  /** The check in hand, by its place in the list. */
  check: number | null;
  /** The bad part has been found, or asked for. */
  found: boolean;
  start: (id: string) => void;
  run: (index: number) => void;
  /** Names a part as the fault; true when it is. */
  accuse: (partId: string) => boolean;
  reveal: () => void;
  /** Back to a sound truck. */
  stop: () => void;
  /** Stops, and opens the job that puts it right. */
  repair: () => void;
}

export const symptomById = (id: string | null): Symptom | undefined => vehicle.symptoms.find((each) => each.id === id);

/** The symptoms this build can have. */
export function symptomsFor(build: Build): Symptom[] {
  return vehicle.symptoms.filter((symptom) => fits(vehicle, build, symptom.build));
}

const REST = { power: 'off', gear: 'N', range: '2H', hubs: 'FREE', clutchPressed: false, gas: 0, brake: false, faults: new Set<DriveFault>() } as const;

export const useDiagnose = create<DiagnoseState>()((set, get) => ({
  id: null,
  check: null,
  found: false,

  start: (id) => {
    const symptom = symptomById(id);
    if (!symptom) return;
    // Faults are looked for in slow motion, where the meter can follow the points and the parts can be seen.
    usePowertrain.getState().set({ ...REST, slow: true, faults: new Set(symptom.fault.drive) });
    useMeter.setState({ symptom: id, key: 'OFF', held: false, choices: {}, red: null, black: 'bat-', vac: null, armed: 'red' });
    useSim.setState({ selectedId: null, wiring: false, run: null });
    if (useSim.getState().workspace.kind !== 'truck') useSim.getState().setWorkspace({ kind: 'truck' });
    set({ id, check: null, found: false });
  },

  run: (index) => {
    const check: SymptomCheck | undefined = symptomById(get().id)?.checks[index];
    if (!check) return;
    set({ check: index });
    const place: Workspace = check.bench ? { kind: 'bench', root: check.bench } : { kind: 'truck' };
    const there = useSim.getState().workspace;
    if (there.kind !== place.kind || (there.kind === 'bench' && there.root !== check.bench)) useSim.getState().setWorkspace(place);
    const meter = useMeter.getState();
    const sim = useSim.getState();
    const drive = usePowertrain.getState();
    drive.set({
      gear: check.gear ?? 'N',
      range: check.range ?? '2H',
      hubs: check.hubs ?? 'FREE',
      clutchPressed: check.clutch ?? false,
    });
    drive.setCutaway(check.cutaway ?? false);
    for (const [circuit, choice] of Object.entries(check.choices ?? {})) meter.choose(circuit, choice);
    meter.setKey(check.run ? 'START' : (check.key ?? 'OFF'), check.key === 'START');
    if (check.mode) {
      useMeter.setState({ mode: check.mode, red: check.red ?? null, black: check.black ?? null, vac: check.vac ?? null });
      const point = vehicle.testPoints.find((each) => each.id === (check.mode === 'vac' ? check.vac : check.red));
      // Both leads in view: the circuit the two share.
      const other = vehicle.testPoints.find((each) => each.id === check.black);
      const circuit = point?.circuits.find((each) => !other || other.circuits.includes(each)) ?? point?.circuits[0];
      if (circuit) sim.trace([circuit]);
      const parts = [point?.part, check.mode === 'vac' ? undefined : other?.part].filter((id): id is string => !!id);
      if (parts.length > 0) sim.focusOn(parts);
    } else {
      sim.setWiring(false);
      if (check.show) sim.focusOn([...check.show]);
    }
    if (check.show) sim.select(check.show[0] ?? null);
    else sim.select(null);
  },

  accuse: (partId) => {
    const symptom = symptomById(get().id);
    const right = !!symptom?.culprits.some((each) => partId === each || partId.startsWith(`${each}.`));
    if (right) set({ found: true });
    else useSim.getState().notify('That part is good.', 'info');
    return right;
  },
  reveal: () => {
    const symptom = symptomById(get().id);
    if (!symptom) return;
    set({ found: true });
    const part = symptom.culprits[0];
    if (part) {
      const { workspace } = useSim.getState();
      if (workspace.kind === 'bench' && !part.startsWith(`${workspace.root}.`)) useSim.getState().setWorkspace({ kind: 'truck' });
      usePowertrain.getState().setCutaway(false);
      // Most are inside something else.
      useSim.setState({ wiring: false, xray: true });
      useSim.getState().select(part);
      useSim.getState().focusOn([part]);
    }
  },
  stop: () => {
    usePowertrain.getState().set({ ...REST });
    usePowertrain.getState().setCutaway(false);
    useMeter.setState({ symptom: null, key: 'OFF', held: false });
    useSim.setState({ wiring: false, xray: false, selectedId: null });
    if (useSim.getState().workspace.kind === 'bench') useSim.getState().setWorkspace({ kind: 'truck' });
    else useSim.getState().focusOn(null);
    set({ id: null, check: null, found: false });
  },
  repair: () => {
    const symptom = symptomById(get().id);
    get().stop();
    if (!symptom) return;
    useSim.getState().setPanel('jobs');
    useSim.getState().startJob(symptom.job);
  },
}));
