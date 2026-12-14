// Service jobs and "parts in the way": the parts of docs/VEHICLE_SPEC.md that
// drive the app's walkthroughs and its Shop Manual rules.
//
//   * ```job fenced blocks                       -> jobs (step-by-step walkthroughs)
//   * tables whose first header is `Blocked part` -> what has to come off before a part,
//                                                   and what comes off with it
//
// Both name parts and fastener groups by id, so a torque figure or a count is
// never written twice: a walkthrough shows the fastener row's own torque and
// tightening sequence on its reassembly steps.

import { expandBraces, ID_PATTERN } from './spec-parser.mjs';

export const STEP_ACTIONS = new Set(['remove', 'note', 'show', 'after']);
const JOB_ID = /^[a-z0-9_]+$/;

/** Every alternative of every brace list in a space- or comma-separated id list. */
export function expandIdList(text) {
  // Split on spaces, and on commas that are not inside a brace list.
  return (text.match(/(?:\{[^{}]*\}|[^\s,{}])+/g) ?? [])
    .filter((token) => !/^[-–—]$/.test(token))
    .flatMap((token) => expandBraces(token, [token]).map(([id]) => id));
}

const SIDES = [
  ['lh', 'left'],
  ['rh', 'right'],
];

/**
 * A job whose id holds an `@` is written once for both sides: it becomes a left and a right job,
 * with `lh` or `rh` for every `@` and the side added to the title.
 */
export function jobSides(block) {
  if (!block.some((line) => /^\s*id\s*:.*@/.test(line))) return [block];
  return SIDES.map(([side, name]) =>
    block.map((line) => {
      const filled = line.replaceAll('@', side);
      return /^\s*title\s*:/.test(line) ? `${filled.trimEnd()}, ${name}` : filled;
    }),
  );
}

/**
 * One ```job block. Header lines are `key: value` (id, title, search, src, basis,
 * bench, build); step lines start with `- ` and read `action ids | text | reassembly note`.
 * The text of a `remove` or `after` step is the name of what comes off ("air cleaner"):
 * the app writes "Remove air cleaner" and "Install air cleaner" from it.
 */
export function parseJobBlock(block, lineNo, section) {
  const errors = [];
  const at = (offset) => `line ${lineNo + 2 + offset}`;
  const job = { id: '', title: '', search: [], src: [], basis: '', section, steps: [] };
  block.forEach((raw, offset) => {
    const line = raw.trim();
    if (!line || line.startsWith('#')) return;
    if (line.startsWith('- ')) {
      const fields = line.slice(2).split('|').map((field) => field.trim());
      const head = fields[0].split(/\s+/);
      const action = head[0];
      if (!STEP_ACTIONS.has(action)) {
        errors.push(`${at(offset)}: job step action '${action}' must be one of ${[...STEP_ACTIONS].join(', ')}`);
        return;
      }
      let ids = [];
      try {
        ids = expandIdList(head.slice(1).join(' '));
      } catch (error) {
        errors.push(`${at(offset)}: ${error.message}`);
        return;
      }
      const step = { action, ids, text: fields[1] ?? '' };
      if (fields[2]) step.install = fields[2];
      if (!step.text) errors.push(`${at(offset)}: job step needs a text after '|'`);
      if ((action === 'remove' || action === 'show' || action === 'after') && ids.length === 0) {
        errors.push(`${at(offset)}: '${action}' step names nothing`);
      }
      if (action === 'note' && ids.length > 0) errors.push(`${at(offset)}: a 'note' step names no ids`);
      if (action === 'after' && ids.length !== 1) errors.push(`${at(offset)}: an 'after' step names one job`);
      for (const id of ids) if (action !== 'after' && !ID_PATTERN.test(id)) errors.push(`${at(offset)}: bad id '${id}'`);
      job.steps.push(step);
      return;
    }
    const match = line.match(/^(\w+)\s*:\s*(.*)$/);
    if (!match) {
      errors.push(`${at(offset)}: job line must be 'key: value' or a '- ' step`);
      return;
    }
    const [, key, value] = match;
    if (key === 'id') job.id = value;
    else if (key === 'title') job.title = value;
    else if (key === 'search') job.search = value.split(',').map((term) => term.trim().toLowerCase()).filter(Boolean);
    else if (key === 'src') job.src = value.split(/[\s,]+/).filter(Boolean);
    else if (key === 'basis') job.basis = value;
    else if (key === 'bench') job.bench = value;
    else if (key === 'build') job.build = value.split(/[\s,]+/).filter(Boolean);
    else errors.push(`${at(offset)}: unknown job key '${key}'`);
  });
  if (!JOB_ID.test(job.id)) errors.push(`line ${lineNo + 1}: job needs an 'id:' of lowercase letters, digits and underscores`);
  if (!job.title) errors.push(`line ${lineNo + 1}: job '${job.id}' needs a 'title:'`);
  if (!job.basis) errors.push(`line ${lineNo + 1}: job '${job.id}' needs a 'basis:' naming the procedure it follows`);
  if (job.steps.length === 0) errors.push(`line ${lineNo + 1}: job '${job.id}' has no steps`);
  return { job, errors };
}

const BRACE = /\{[^{}]+\}/;

/**
 * Expand a "Parts in the way" row: each brace list in the blocked part's id picks
 * the alternatives, and the same list written anywhere in the other cells takes
 * the same alternative (`faxle.{lh,rh}.hub_rotor` needs `faxle.{lh,rh}.caliper`).
 * Other brace lists in the cells are left for `expandIdList`.
 */
export function expandPaired(key, cells) {
  const lead = key.match(BRACE)?.[0];
  if (!lead) return [cells];
  const values = expandBraces(lead, [lead]).map(([value]) => value);
  return values.flatMap((value) => {
    const filled = cells.map((cell, i) => (i === 0 ? cell.replace(lead, value) : cell.split(lead).join(value)));
    return expandPaired(filled[0], filled);
  });
}

/**
 * Rows of a `Blocked part | Comes off first | Comes off with it | Why | Conf | Src` table.
 * In "Comes off first", ids after `in the truck:` count only in the truck, not on the workbench.
 */
export function parseBlockerRow(cells, col) {
  const [always, truck = ''] = (cells[col.first] ?? '').split(/in the truck:/i);
  return {
    id: cells[0],
    first: expandIdList(always),
    truck: expandIdList(truck),
    carries: col.carries === -1 ? [] : expandIdList(cells[col.carries] ?? ''),
    why: cells[col.why] ?? '',
    conf: cells[col.conf] ?? '',
    src: (cells[col.src] ?? '').split(/[\s,]+/).filter((token) => /^S\d+$/.test(token)),
  };
}

/** Lookups over the part tree and the fastener groups that the checks and the simulation share. */
export function makeIndex(partRoots, fasteners) {
  const parts = new Map();
  const parent = new Map();
  const walk = (node, up) => {
    parts.set(node.id, node);
    if (up) parent.set(node.id, up);
    for (const child of node.children) walk(child, node.id);
  };
  for (const root of partRoots) walk(root, null);
  const groups = new Map(fasteners.map((group) => [group.id, group]));
  const groupParent = (id) => id.slice(0, id.lastIndexOf('.'));
  const retaining = new Map();
  for (const group of fasteners) {
    const owner = groupParent(group.id);
    if (!retaining.has(owner)) retaining.set(owner, []);
    retaining.get(owner).push(group);
  }
  const ancestors = (id) => {
    const out = [];
    for (let up = parent.get(id); up; up = parent.get(up)) out.push(up);
    return out;
  };
  /** True when `id` (part or group) is `root` or sits under it. */
  const within = (id, root) => {
    const part = groups.has(id) ? groupParent(id) : id;
    return part === root || ancestors(part).includes(root);
  };
  return { parts, parent, groups, groupParent, retaining, ancestors, within };
}

/**
 * Removes a job's parts in order under the Shop Manual rules, the way the app
 * does, and reports every step that the rules would refuse. A job that passes
 * can always be finished in Shop Manual mode.
 */
export function simulateJob(job, { index, blockers, jobs }, removed = new Set(), seen = new Set()) {
  const problems = [];
  if (seen.has(job.id)) return [`job '${job.id}' depends on itself through 'after' steps`];
  seen.add(job.id);
  const bench = job.bench ?? null;
  const gone = (id) => {
    if (index.groups.has(id)) {
      const group = index.groups.get(id);
      return group.qty === null || removed.has(id) || gone(index.groupParent(id));
    }
    return removed.has(id) || index.ancestors(id).some((up) => removed.has(up));
  };
  const counts = (id) => !bench || index.within(id, bench);
  job.steps.forEach((step, number) => {
    const where = `job '${job.id}' step ${number + 1}`;
    if (step.action === 'after') {
      const before = jobs.get(step.ids[0]);
      if (!before) problems.push(`${where}: no job '${step.ids[0]}'`);
      else problems.push(...simulateJob(before, { index, blockers, jobs }, removed, new Set(seen)));
      return;
    }
    if (step.action !== 'remove') return;
    for (const id of step.ids) {
      if (gone(id)) continue;
      const isGroup = index.groups.has(id);
      const node = index.parts.get(id);
      if (!isGroup && node && node.children.length > 0 && !node.count && !blockers.has(id)) {
        problems.push(`${where}: '${id}' is an assembly with no row under "Parts in the way", so the rules will not lift it as a unit`);
      }
      const holding = isGroup ? [] : (index.retaining.get(id) ?? []).filter((group) => group.qty !== null && !gone(group.id));
      for (const group of holding) problems.push(`${where}: '${id}' is still held by '${group.id}'`);
      const row = blockers.get(id);
      for (const first of [...(row?.first ?? []), ...(bench ? [] : (row?.truck ?? []))]) {
        if (counts(first) && !gone(first)) problems.push(`${where}: '${first}' has to come off before '${id}'`);
      }
      removed.add(id);
      for (const carried of blockers.get(id)?.carries ?? []) removed.add(carried);
    }
  });
  return problems;
}

/** Cross-checks of jobs and blockers against the part tree, fastener groups and sources. */
export function checkJobs({ jobs, blockers, partRoots, fasteners, sourceIds }) {
  const errors = [];
  const index = makeIndex(partRoots, fasteners);
  const known = (id) => index.parts.has(id) || index.groups.has(id);
  const byId = new Map();
  for (const job of jobs) {
    if (byId.has(job.id)) errors.push(`duplicate job id '${job.id}'`);
    byId.set(job.id, job);
    for (const id of job.src) if (!sourceIds.has(id)) errors.push(`job '${job.id}' cites unknown source '${id}'`);
    if (job.bench && !index.parts.has(job.bench)) errors.push(`job '${job.id}': bench '${job.bench}' is not in the part tree`);
    job.steps.forEach((step, number) => {
      if (step.action === 'after') return;
      for (const id of step.ids) {
        if (!known(id)) errors.push(`job '${job.id}' step ${number + 1}: '${id}' is neither a part nor a fastener group`);
        else if (job.bench && !index.within(id, job.bench)) errors.push(`job '${job.id}' step ${number + 1}: '${id}' is not on the bench '${job.bench}'`);
      }
    });
  }
  for (const [id, row] of blockers) {
    if (!known(id)) errors.push(`"Parts in the way": '${id}' is neither a part nor a fastener group`);
    for (const other of [...row.first, ...row.truck, ...row.carries]) {
      if (!known(other)) errors.push(`"Parts in the way" row '${id}': '${other}' is neither a part nor a fastener group`);
      if (other === id) errors.push(`"Parts in the way" row '${id}' names itself`);
    }
    for (const carried of row.carries) if (index.groups.has(carried)) errors.push(`"Parts in the way" row '${id}': only parts come off with it, not '${carried}'`);
    for (const source of row.src) if (!sourceIds.has(source)) errors.push(`"Parts in the way" row '${id}' cites unknown source '${source}'`);
    if (!['A', 'B', 'C', 'U'].includes(row.conf)) errors.push(`"Parts in the way" row '${id}': conf must be A, B, C or U`);
    if (!row.why) errors.push(`"Parts in the way" row '${id}' needs a reason`);
  }
  // A cycle would leave both parts blocked for ever.
  const state = new Map();
  const visit = (id, path) => {
    if (state.get(id) === 'done') return;
    if (state.get(id) === 'open') {
      errors.push(`"Parts in the way" has a loop: ${[...path, id].join(' -> ')}`);
      return;
    }
    state.set(id, 'open');
    const row = blockers.get(id);
    for (const next of [...(row?.first ?? []), ...(row?.truck ?? [])]) visit(next, [...path, id]);
    state.set(id, 'done');
  };
  for (const id of blockers.keys()) visit(id, []);
  if (errors.length === 0) {
    for (const job of jobs) errors.push(...simulateJob(job, { index, blockers, jobs: byId }));
  }
  return errors;
}
