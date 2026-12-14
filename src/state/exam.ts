import { create } from 'zustand';
import { specIndex, vehicleSpec } from '../spec';
import { isModelled, memberIds, nodeIds, resolve } from '../sim/model';
import { isGone } from '../sim/shop';
import { guideSteps, shortLabel, shortTorque } from '../sim/walkthrough';
import { jobById } from '../spec';
import { useGarage } from './garage';
import { useSim, worldOf } from './store';

export interface Mistake {
  kind: 'order' | 'extra' | 'torque' | 'missed';
  text: string;
  /** How many mistakes it counts as, when more than one. */
  times?: number;
}

interface Question {
  group: string;
  label: string;
  options: string[];
  answer: string;
}

interface ExamState {
  jobId: string | null;
  phase: 'off' | 'on' | 'done';
  mistakes: Mistake[];
  /** Torque questions answered, and how many right. */
  asked: number;
  right: number;
  question: Question | null;
  /** The order-dependent group being put in one bolt at a time. */
  ordering: string | null;
  begin: (jobId: string) => void;
  /** Put a group of fasteners, or a part, back on. */
  fit: (id: string) => void;
  answer: (torque: string) => void;
  finish: () => void;
  leave: () => void;
}

/** Node ids a job takes off, in this build. */
export function jobNodes(jobId: string): string[] {
  const job = jobById(jobId);
  if (!job) return [];
  const steps = guideSteps(specIndex, job, 'off', useGarage.getState().absent).filter((step) => step.action === 'remove');
  return [...new Set(steps.flatMap((step) => step.ids).filter((id) => isModelled(specIndex, id)).flatMap((id) => nodeIds(specIndex, id)))];
}

/** A printed torque to choose from, with three that belong to other bolts. */
function ask(groupId: string): Question | null {
  const group = vehicleSpec.fasteners.find((each) => each.id === groupId);
  if (!group || group.torqueStandard || /^no /i.test(group.torque)) return null;
  const answer = shortTorque(group.torque);
  const others = [...new Set(vehicleSpec.fasteners.filter((each) => !each.torqueStandard && !/^no /i.test(each.torque)).map((each) => shortTorque(each.torque)))].filter(
    (torque) => torque !== answer,
  );
  // The same question gets the same answers each time, in an order that gives nothing away.
  let seed = [...groupId].reduce((sum, letter) => (sum * 31 + letter.charCodeAt(0)) >>> 0, 7);
  const options = [answer];
  while (options.length < 4 && others.length > 0) {
    seed = (seed * 1103515245 + 12345) >>> 0;
    options.push(others.splice(seed % others.length, 1)[0] as string);
  }
  options.sort();
  return { group: groupId, label: shortLabel(group.label), options, answer };
}

const answered = new Set<string>();

export const useExam = create<ExamState>()((set, get) => ({
  jobId: null,
  phase: 'off',
  mistakes: [],
  asked: 0,
  right: 0,
  question: null,
  ordering: null,

  begin: (jobId) => {
    answered.clear();
    const sim = useSim.getState();
    sim.startJob(jobId);
    useSim.setState({ removed: new Set(), carriedBy: new Map(), notice: null, selectedId: null });
    set({ jobId, phase: 'off', mistakes: [], asked: 0, right: 0, question: null, ordering: null });
  },
  fit: (id) => {
    const ref = resolve(specIndex, id);
    if (ref?.kind === 'group' && !answered.has(id)) {
      const question = ask(id);
      if (question) {
        set({ question });
        return;
      }
    }
    if (ref?.kind === 'group' && ref.group.order === 'sequence' && memberIds(ref.group).length > 1) {
      set({ ordering: id });
      useSim.getState().focusOn(memberIds(ref.group));
      return;
    }
    set({ ordering: null });
    useSim.getState().tryInstall([id]);
  },
  answer: (torque) => {
    const { question, mistakes, asked, right } = get();
    if (!question) return;
    answered.add(question.group);
    const ok = torque === question.answer;
    set({
      question: null,
      asked: asked + 1,
      right: right + (ok ? 1 : 0),
      mistakes: ok ? mistakes : [...mistakes, { kind: 'torque', text: `${question.label}: ${question.answer}, not ${torque}.` }],
    });
    get().fit(question.group);
  },
  finish: () => {
    const { jobId, phase, mistakes } = get();
    if (!jobId) return;
    const world = worldOf(useSim.getState());
    const nodes = jobNodes(jobId);
    const count = (ids: string[], words: string): Mistake[] => {
      const bolts = ids.filter((id) => resolve(specIndex, id)?.kind === 'member').length;
      const parts = ids.length - bolts;
      const say = [bolts && `${bolts} fastener${bolts > 1 ? 's' : ''}`, parts && `${parts} part${parts > 1 ? 's' : ''}`].filter(Boolean).join(' and ');
      const things = new Set(ids.map((id) => {
        const ref = resolve(specIndex, id);
        return ref?.kind === 'member' ? ref.group.id : id;
      }));
      return say ? [{ kind: 'missed', text: `${say} ${words}.`, times: things.size }] : [];
    };
    if (phase === 'off') {
      const left = count(nodes.filter((id) => !isGone(specIndex, world, id)), 'left on');
      set({ phase: 'on', mistakes: [...mistakes, ...left] });
      useSim.setState({ selectedId: null, notice: null });
      return;
    }
    const out = count([...world.removed], 'left out');
    set({ phase: 'done', ordering: null, question: null, mistakes: [...mistakes, ...out] });
  },
  leave: () => {
    set({ jobId: null, phase: 'off', mistakes: [], question: null, ordering: null });
    useSim.getState().endJob();
  },
}));

/** Out of 100: five off for each mistake, and for each part or set of bolts missed. */
export const score = (mistakes: readonly Mistake[]) => Math.max(100 - 5 * mistakes.reduce((sum, each) => sum + (each.times ?? 1), 0), 0);

// What goes wrong while an exam is on is marked as it happens.
useSim.subscribe((state, before) => {
  const exam = useExam.getState();
  if (!exam.jobId || exam.phase === 'done' || state.ruleMode !== 'exam') return;
  if (state.run?.jobId !== exam.jobId) {
    // The job was closed, or another one opened.
    useExam.setState({ jobId: null, question: null, ordering: null });
    return;
  }
  const add: Mistake[] = [];
  if (state.notice && state.notice !== before.notice && state.notice.tone === 'blocked') add.push({ kind: 'order', text: state.notice.text.replace(/^Blocked: /, '') });
  if (state.removed !== before.removed && exam.phase === 'off') {
    const wanted = new Set(jobNodes(exam.jobId));
    const extra = [...state.removed].filter((id) => {
      if (before.removed.has(id) || state.carriedBy.has(id)) return false;
      for (let up = id; up; up = up.includes('.') ? up.slice(0, up.lastIndexOf('.')) : '') if (wanted.has(up)) return false;
      return true;
    });
    const named = new Set(extra.map((id) => {
      const ref = resolve(specIndex, id);
      return ref?.kind === 'member' ? shortLabel(ref.group.label) : (specIndex.parts.get(id)?.label ?? id);
    }));
    for (const name of named) add.push({ kind: 'extra', text: `${name}: did not need to come off.` });
  }
  if (exam.ordering && state.removed !== before.removed) {
    const ref = resolve(specIndex, exam.ordering);
    if (ref?.kind === 'group' && memberIds(ref.group).every((id) => !state.removed.has(id))) useExam.setState({ ordering: null });
  }
  if (add.length > 0) useExam.setState((each) => ({ mistakes: [...each.mistakes, ...add] }));
});
