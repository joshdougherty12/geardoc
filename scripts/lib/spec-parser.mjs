// Parses docs/VEHICLE_SPEC.md into the machine-readable spec that the Blender
// builders and the web app consume. The markdown file stays the single source
// of truth; this parser only understands the few strict structures described in
// docs/ARCHITECTURE.md ("Spec tables"):
//
//   * tables whose first header cell is `Group ID`  -> fastener groups
//   * tables whose first header cell is `Wire ID`   -> wiring runs
//   * tables whose first header cell is `Dim ID`    -> dimensions
//   * tables whose first header cell is `Part ID`   -> threaded parts (plugs, filters, switches)
//   * tables whose first header cell is `Src`       -> source list
//   * ```parttree fenced blocks                     -> hierarchical part tree
//   * ```seq fenced blocks                          -> tightening sequences
//   * ```job fenced blocks                          -> service jobs (walkthroughs)
//   * tables whose first header cell is `Blocked part` -> parts in the way (Shop Manual rules)
//   * tables whose first header cell is `Connector`  -> connectors, and the module pinout
//   * tables whose first header cell is `Vac ID`     -> vacuum hoses
//   * tables whose first header cell is `Supply ID`  -> what a job needs: tools, fluids, sealants, parts
//
// Jobs and blockers are parsed and checked in service-jobs.mjs.
//
// Everything else in the document is prose for people and is ignored.
//
// Ids may carry brace lists so that mirrored or repeated hardware is written
// once: `faxle.{lh,rh}.caliper.pin` or `eng.rod_{1..6}.cap.nut`. A table row
// expands into one record per alternative; a part-tree line expands together
// with its whole subtree. Other cells either carry no brace list or one per
// brace list in the id, paired by position, so a label can read
// `{Left,Right} caliper`.

import { checkJobs, expandIdList, expandPaired, jobSides, parseBlockerRow, parseJobBlock } from './service-jobs.mjs';

export const ID_PATTERN = /^[a-z0-9_]+(\.[a-z0-9_]+)*$/;
export const STANDARD_TORQUE_FLAG = 'Standard Grade 5/8 fastener torque by diameter';
const ORDERS = new Set(['any', 'sequence', 'single']);
const CONFIDENCE = new Set(['A', 'B', 'C', 'U']);
const TBD = /^(tbd|\?|not found)$/i;
// A torque or note that opens with this word marks a value the sources do not agree on.
const DISPUTED = /^disputed\b/i;
const DISPUTE_INDEX_HEADING = /^#{1,6}\s+Values the sources dispute\s*$/i;
// Part-tree flags that set the exported node kind; anything else is a plain part or an assembly.
const PART_KINDS = new Set(['unit', 'gasket', 'hose', 'wire', 'connector']);
const SUPPLY_KINDS = new Set(['tool', 'fluid', 'sealant', 'part']);
const BRACE_ALL = /\{([^{}]+)\}/g;

function alternatives(body) {
  const range = body.match(/^(\d+)\.\.(\d+)$/);
  if (range) {
    const first = Number(range[1]);
    const last = Number(range[2]);
    return Array.from({ length: Math.max(0, last - first + 1) }, (_, index) => String(first + index));
  }
  return body.split(',').map((item) => item.trim());
}

const braceLists = (text) => [...text.matchAll(BRACE_ALL)].map((match) => ({ token: match[0], options: alternatives(match[1]) }));

/** Replace the first brace list in `text` with `value`. */
const fillFirst = (text, value) => text.replace(/\{([^{}]+)\}/, () => value);

/**
 * One expansion step over a record: the first brace list of `key` picks the
 * alternatives. A text with no brace list is copied; a text with as many brace
 * lists as the key has its first one substituted in step. Anything else is
 * ambiguous and throws.
 */
function expandOnce(key, texts) {
  const keyLists = braceLists(key);
  const lead = keyLists[0];
  const rows = lead.options.map(() => []);
  for (const text of texts) {
    const lists = braceLists(text);
    if (lists.length === 0) {
      rows.forEach((row) => row.push(text));
      continue;
    }
    if (lists.length !== keyLists.length) {
      throw new Error(`'${text}' has ${lists.length} brace list(s) but its id '${key}' has ${keyLists.length}`);
    }
    if (lists[0].options.length !== lead.options.length) {
      throw new Error(`'${lists[0].token}' does not have the same number of alternatives as '${lead.token}'`);
    }
    rows.forEach((row, index) => row.push(fillFirst(text, lists[0].options[index])));
  }
  return lead.options.map((option, index) => ({ key: fillFirst(key, option), texts: rows[index] }));
}

/**
 * Expand every brace list in `key` (an id). Returns one copy of `texts` per
 * combination, with the brace lists of each text substituted position by
 * position. Throws on an ambiguous record.
 */
export function expandBraces(key, texts) {
  if (braceLists(key).length === 0) return [texts];
  return expandOnce(key, texts).flatMap((step) => expandBraces(step.key, step.texts));
}

const indentOf = (raw) => raw.match(/^ */)[0].length;
const partFields = (raw) => raw.trim().split('|').map((field) => field.trim());

/**
 * Expand brace lists in a part-tree block. A line whose id has a brace list is
 * repeated together with the lines indented under it; each of those lines must
 * carry the same list first in its own id.
 */
function expandPartLines(entries) {
  const out = [];
  let i = 0;
  while (i < entries.length) {
    const entry = entries[i];
    const lead = braceLists(partFields(entry.raw)[0])[0];
    if (!lead) {
      out.push(entry);
      i += 1;
      continue;
    }
    const indent = indentOf(entry.raw);
    let j = i + 1;
    while (j < entries.length && indentOf(entries[j].raw) > indent) j += 1;
    const subtree = entries.slice(i, j).map((line) => {
      const fields = partFields(line.raw);
      const first = braceLists(fields[0])[0];
      if (!first || first.token !== lead.token) {
        throw new Error(`line ${line.lineNo + 1}: '${fields[0]}' sits under '${lead.token}' and must start with the same brace list`);
      }
      // Substitute the leading list of the id and, in step, of every other field.
      const steps = expandOnce(fields[0], fields);
      return steps.map((step) => ({ raw: `${' '.repeat(indentOf(line.raw))}${step.texts.join(' | ')}`, lineNo: line.lineNo }));
    });
    const expanded = [];
    for (let index = 0; index < lead.options.length; index += 1) {
      for (const copies of subtree) expanded.push(copies[index]);
    }
    out.push(...expandPartLines(expanded));
    i = j;
  }
  return out;
}

function cleanCell(text) {
  return text
    .replace(/<br\s*\/?>/gi, '; ')
    .replace(/\*\*/g, '')
    .replace(/`/g, '')
    .replace(/\\\|/g, '|')
    .trim();
}

function splitRow(line) {
  const cells = [];
  let current = '';
  const body = line.trim().replace(/^\|/, '').replace(/\|$/, '');
  for (let i = 0; i < body.length; i += 1) {
    const ch = body[i];
    if (ch === '\\' && body[i + 1] === '|') {
      current += '\\|';
      i += 1;
    } else if (ch === '|') {
      cells.push(current);
      current = '';
    } else {
      current += ch;
    }
  }
  cells.push(current);
  return cells.map(cleanCell);
}

const isTableLine = (line) => /^\s*\|.*\|\s*$/.test(line);
const isSeparator = (line) => /^\s*\|(\s*:?-{2,}:?\s*\|)+\s*$/.test(line);

function parseSrc(cell) {
  if (!cell || /^[-–—]$/.test(cell)) return [];
  return cell.split(/[,\s]+/).filter(Boolean);
}

/** Last "a–b unit" or "a unit" figure in a torque string, e.g. the final step. */
export function parseTorqueRange(text) {
  const pattern = /(\d+(?:\.\d+)?)(?:\s*[–-]\s*(\d+(?:\.\d+)?))?\s*(ft-lb|in-lb)/g;
  let match;
  let last = null;
  while ((match = pattern.exec(text)) !== null) last = match;
  if (!last) return undefined;
  const min = Number(last[1]);
  const max = last[2] === undefined ? min : Number(last[2]);
  return { min, max, unit: last[3] };
}

function parseDimension(text) {
  // Longer units first where one starts another; a unit must end where the word does.
  const match = text.match(/^(-?\d+(?:\.\d+)?)\s*(lb-ft|ft-lb|in-lb|sq ft|cu in|kg·m²|in|mm|ft|lb|deg|qt|pt|gal|L|teeth|rpm\/s|rpm|hp|mph|g|%)(?![\w-])/);
  return match ? { value: Number(match[1]), unit: match[2] } : undefined;
}

function columnIndex(header, ...names) {
  const lowered = header.map((cell) => cell.toLowerCase());
  for (const name of names) {
    const exact = lowered.indexOf(name);
    if (exact !== -1) return exact;
  }
  for (const name of names) {
    const prefix = lowered.findIndex((cell) => cell.startsWith(name));
    if (prefix !== -1) return prefix;
  }
  return -1;
}

export function parseVehicleSpec(markdown, options = {}) {
  const materialKeys = options.materialKeys ? new Set(options.materialKeys) : null;
  const wireKeys = options.wireKeys ? new Set(options.wireKeys) : null;
  const errors = [];
  const warnings = [];
  // Ids, as written in the row (brace lists unexpanded), of every row marked Disputed.
  const disputedRows = new Set();
  const fasteners = [];
  const wires = [];
  const dimensions = [];
  const threadedParts = [];
  const sources = [];
  const sequences = {};
  const partIndex = new Map();
  const partRoots = [];
  const jobs = [];
  const blockers = new Map();
  const connectors = [];
  const modulePinout = [];
  const vacuumLines = [];
  const supplies = [];

  const lines = markdown.split(/\r?\n/);
  const headings = [];
  const at = (n) => `line ${n + 1}`;

  const section = () => headings.filter(Boolean).join(' > ');

  function addPartLine(raw, lineNo, stack) {
    const indent = raw.match(/^ */)[0].length;
    if (indent % 2 !== 0) {
      errors.push(`${at(lineNo)}: part tree indentation must be multiples of 2 spaces`);
      return;
    }
    const depth = indent / 2;
    const fields = raw.trim().split('|').map((field) => field.trim());
    const id = fields[0];
    if (!ID_PATTERN.test(id)) {
      errors.push(`${at(lineNo)}: bad part id '${id}'`);
      return;
    }
    if (depth > stack.length) {
      errors.push(`${at(lineNo)}: '${id}' is indented deeper than its parent`);
      return;
    }
    stack.length = depth;
    let node = partIndex.get(id);
    if (node) {
      // Re-opening an existing node (to add children from another section) is
      // only allowed at the top of a block and without redefining it.
      if (depth !== 0 || fields.length > 1) {
        errors.push(`${at(lineNo)}: duplicate part id '${id}'`);
        return;
      }
    } else {
      const label = fields[1];
      if (!label) {
        errors.push(`${at(lineNo)}: part '${id}' needs a label`);
        return;
      }
      const material = fields[2] && fields[2] !== '-' ? fields[2] : null;
      if (material && materialKeys && !materialKeys.has(material)) {
        errors.push(`${at(lineNo)}: part '${id}' uses unknown material '${material}'`);
      }
      const flags = fields[3] ? fields[3].split(/\s+/).filter(Boolean) : [];
      node = { id, label, material, children: [] };
      for (const flag of flags) {
        const count = flag.match(/^x(\d+)$/);
        const asset = flag.match(/^asset:(\w+)$/);
        const wireRef = flag.match(/^wire:([a-z0-9_.]+)$/);
        if (count) node.count = Number(count[1]);
        else if (asset) node.asset = asset[1];
        else if (PART_KINDS.has(flag)) node.kind = flag;
        else if (flag === 'threaded') node.threaded = true;
        else if (wireRef) node.wire = wireRef[1];
        else errors.push(`${at(lineNo)}: part '${id}' has unknown flag '${flag}'`);
      }
      partIndex.set(id, node);
      if (depth === 0) partRoots.push(node);
      else stack[depth - 1].children.push(node);
    }
    stack[depth] = node;
  }

  function addSequence(block, lineNo) {
    const record = {};
    for (const raw of block) {
      const match = raw.match(/^\s*(\w+)\s*:\s*(.*)$/);
      if (match) record[match[1].toLowerCase()] = match[2].trim();
    }
    if (!record.group) {
      errors.push(`${at(lineNo)}: seq block needs a 'group:' line`);
      return;
    }
    const numbers = (text) => text.split(/[,\s]+/).filter(Boolean).map(Number);
    const entry = { positions: record.positions ?? '', tighten: numbers(record.tighten ?? '') };
    if (record.loosen) entry.loosen = numbers(record.loosen);
    if (record.steps) entry.steps = record.steps.split('|').map((step) => step.trim());
    if (entry.tighten.some((n) => !Number.isInteger(n))) {
      errors.push(`${at(lineNo)}: seq '${record.group}' has a non-numeric position`);
    }
    let groupIds;
    try {
      groupIds = expandBraces(record.group, [record.group]).map(([groupId]) => groupId);
    } catch (error) {
      errors.push(`${at(lineNo)}: ${error.message}`);
      return;
    }
    for (const groupId of groupIds) {
      if (sequences[groupId]) errors.push(`${at(lineNo)}: duplicate seq for '${groupId}'`);
      sequences[groupId] = entry;
    }
  }

  function addTable(header, rawRows, lineNo) {
    const kind = header[0]?.toLowerCase();
    // Brace lists in the id column expand to one row each; `offsets` keeps the
    // source line of every expanded row for error messages.
    const expandable = kind === 'group id' || kind === 'wire id' || kind === 'dim id' || kind === 'part id';
    const rows = [];
    const offsets = [];
    rawRows.forEach((cells, offset) => {
      let copies = [cells];
      if (expandable) {
        try {
          copies = expandBraces(cells[0] ?? '', cells);
        } catch (error) {
          errors.push(`${at(lineNo + 2 + offset)}: ${error.message}`);
        }
      }
      if (kind === 'blocked part') copies = expandPaired(cells[0] ?? '', cells);
      for (const copy of copies) {
        rows.push(copy);
        offsets.push(offset);
      }
    });
    if (kind === 'group id') {
      const col = {
        label: columnIndex(header, 'fastener'),
        qty: columnIndex(header, 'qty'),
        size: columnIndex(header, 'size'),
        torque: columnIndex(header, 'torque'),
        order: columnIndex(header, 'order'),
        conf: columnIndex(header, 'conf'),
        src: columnIndex(header, 'src'),
        notes: columnIndex(header, 'notes'),
      };
      for (const [name, index] of Object.entries(col)) {
        if (index === -1 && name !== 'notes') errors.push(`${at(lineNo)}: fastener table is missing a '${name}' column`);
      }
      rows.forEach((cells, index) => {
        const where = at(lineNo + 2 + offsets[index]);
        const id = cells[0];
        const qtyText = cells[col.qty] ?? '';
        const torque = cells[col.torque] ?? '';
        const group = {
          id,
          label: cells[col.label] ?? '',
          section: section(),
          qty: /^\d+$/.test(qtyText) ? Number(qtyText) : null,
          size: cells[col.size] ?? '',
          torque,
          torqueStandard: torque.includes(STANDARD_TORQUE_FLAG),
          order: (cells[col.order] ?? '').toLowerCase(),
          conf: cells[col.conf] ?? '',
          src: parseSrc(cells[col.src] ?? ''),
        };
        const range = parseTorqueRange(torque);
        if (range) group.torqueRange = range;
        if (col.notes !== -1 && cells[col.notes]) group.notes = cells[col.notes];
        if (DISPUTED.test(torque) || DISPUTED.test(group.notes ?? '')) {
          group.disputed = true;
          disputedRows.add(rawRows[offsets[index]][0]);
        }
        if (!ID_PATTERN.test(id)) errors.push(`${where}: bad fastener group id '${id}'`);
        if (group.qty === null && !TBD.test(qtyText)) errors.push(`${where}: '${id}' qty '${qtyText}' is not a whole number or TBD`);
        if (group.qty === 0) errors.push(`${where}: '${id}' qty is 0`);
        if (!group.label) errors.push(`${where}: '${id}' needs a fastener description`);
        if (!torque) errors.push(`${where}: '${id}' needs a torque entry (use the standard-torque flag if unpublished)`);
        if (!ORDERS.has(group.order)) errors.push(`${where}: '${id}' order must be any, sequence or single`);
        if (!CONFIDENCE.has(group.conf)) errors.push(`${where}: '${id}' conf must be A, B, C or U`);
        fasteners.push(group);
      });
    } else if (kind === 'wire id') {
      const col = {
        circuit: columnIndex(header, 'circuit'),
        from: columnIndex(header, 'from'),
        to: columnIndex(header, 'to'),
        color: columnIndex(header, 'color', 'colour'),
        ckt: columnIndex(header, 'ckt'),
        fn: columnIndex(header, 'function'),
        conf: columnIndex(header, 'conf'),
        src: columnIndex(header, 'src'),
      };
      rows.forEach((cells, index) => {
        const where = at(lineNo + 2 + offsets[index]);
        const id = cells[0];
        const wire = {
          id,
          circuit: cells[col.circuit] ?? '',
          from: cells[col.from] ?? '',
          to: cells[col.to] ?? '',
          color: cells[col.color] ?? '',
          cktNo: cells[col.ckt] ?? '',
          function: cells[col.fn] ?? '',
          conf: cells[col.conf] ?? '',
          src: parseSrc(cells[col.src] ?? ''),
        };
        if (!ID_PATTERN.test(id)) errors.push(`${where}: bad wire id '${id}'`);
        if (!CONFIDENCE.has(wire.conf)) errors.push(`${where}: '${id}' conf must be A, B, C or U`);
        const code = wire.color.match(/^([A-Z]{1,2})(?:\/([A-Z]{1,2}))?/);
        if (!code) {
          errors.push(`${where}: '${id}' colour '${wire.color}' must start with a Ford code such as R/LG`);
        } else {
          wire.base = code[1];
          if (code[2]) wire.stripe = code[2];
          for (const part of [code[1], code[2]].filter(Boolean)) {
            if (wireKeys && !wireKeys.has(part)) errors.push(`${where}: '${id}' uses unknown wire colour code '${part}'`);
          }
        }
        wires.push(wire);
      });
    } else if (kind === 'dim id') {
      const col = {
        label: columnIndex(header, 'dimension'),
        value: columnIndex(header, 'value'),
        conf: columnIndex(header, 'conf'),
        src: columnIndex(header, 'src'),
      };
      rows.forEach((cells, index) => {
        const where = at(lineNo + 2 + offsets[index]);
        const id = cells[0];
        const text = cells[col.value] ?? '';
        const dim = {
          id,
          label: cells[col.label] ?? '',
          text,
          conf: cells[col.conf] ?? '',
          src: parseSrc(cells[col.src] ?? ''),
        };
        const parsed = parseDimension(text);
        if (parsed) Object.assign(dim, parsed);
        if (!ID_PATTERN.test(id)) errors.push(`${where}: bad dimension id '${id}'`);
        if (!CONFIDENCE.has(dim.conf)) errors.push(`${where}: '${id}' conf must be A, B, C or U`);
        dimensions.push(dim);
      });
    } else if (kind === 'part id') {
      const col = {
        size: columnIndex(header, 'thread', 'size'),
        torque: columnIndex(header, 'torque'),
        conf: columnIndex(header, 'conf'),
        src: columnIndex(header, 'src'),
        notes: columnIndex(header, 'notes'),
      };
      for (const [name, index] of Object.entries(col)) {
        if (index === -1 && name !== 'notes') errors.push(`${at(lineNo)}: threaded part table is missing a '${name}' column`);
      }
      rows.forEach((cells, index) => {
        const where = at(lineNo + 2 + offsets[index]);
        const id = cells[0];
        const torque = cells[col.torque] ?? '';
        const part = {
          id,
          section: section(),
          size: cells[col.size] ?? '',
          torque,
          torqueStandard: torque.includes(STANDARD_TORQUE_FLAG),
          conf: cells[col.conf] ?? '',
          src: parseSrc(cells[col.src] ?? ''),
        };
        const range = parseTorqueRange(torque);
        if (range) part.torqueRange = range;
        if (col.notes !== -1 && cells[col.notes]) part.notes = cells[col.notes];
        if (DISPUTED.test(torque) || DISPUTED.test(part.notes ?? '')) {
          part.disputed = true;
          disputedRows.add(rawRows[offsets[index]][0]);
        }
        if (!ID_PATTERN.test(id)) errors.push(`${where}: bad part id '${id}'`);
        if (!torque) errors.push(`${where}: '${id}' needs a torque entry (use the standard-torque flag if unpublished)`);
        if (!CONFIDENCE.has(part.conf)) errors.push(`${where}: '${id}' conf must be A, B, C or U`);
        threadedParts.push(part);
      });
    } else if (kind === 'blocked part') {
      const col = {
        first: columnIndex(header, 'comes off first'),
        carries: columnIndex(header, 'comes off with it'),
        why: columnIndex(header, 'why'),
        conf: columnIndex(header, 'conf'),
        src: columnIndex(header, 'src'),
      };
      for (const name of ['first', 'why', 'conf', 'src']) {
        if (col[name] === -1) errors.push(`${at(lineNo)}: "Blocked part" table is missing a '${name}' column`);
      }
      rows.forEach((cells, index) => {
        const where = at(lineNo + 2 + offsets[index]);
        let row;
        try {
          row = parseBlockerRow(cells, col);
        } catch (error) {
          errors.push(`${where}: ${error.message}`);
          return;
        }
        if (!ID_PATTERN.test(row.id)) errors.push(`${where}: bad id '${row.id}'`);
        if (blockers.has(row.id)) errors.push(`${where}: '${row.id}' has two rows under "Parts in the way"`);
        blockers.set(row.id, row);
      });
    } else if (kind === 'connector' && header[1]?.toLowerCase() === 'location') {
      const col = {
        location: columnIndex(header, 'location'),
        body: columnIndex(header, 'body'),
        circuits: columnIndex(header, 'circuits'),
        conf: columnIndex(header, 'conf'),
        src: columnIndex(header, 'src'),
      };
      rows.forEach((cells) => {
        connectors.push({
          ids: cells[0].split(/[\s,]+/).filter(Boolean),
          location: cells[col.location] ?? '',
          body: cells[col.body] ?? '',
          circuits: cells[col.circuits] ?? '',
          conf: cells[col.conf] ?? '',
          src: parseSrc(cells[col.src] ?? ''),
        });
      });
    } else if (kind === 'connector' && header[1]?.toLowerCase() === 'module wire') {
      const col = {
        moduleWire: columnIndex(header, 'module wire'),
        harnessWire: columnIndex(header, 'mates with'),
        circuit: columnIndex(header, 'circuit'),
        goesTo: columnIndex(header, 'goes to'),
        fn: columnIndex(header, 'function'),
      };
      rows.forEach((cells) => {
        modulePinout.push({
          connector: cells[0].split(/\s/)[0],
          moduleWire: cells[col.moduleWire] ?? '',
          harnessWire: cells[col.harnessWire] ?? '',
          circuit: cells[col.circuit] ?? '',
          goesTo: cells[col.goesTo] ?? '',
          function: cells[col.fn] ?? '',
        });
      });
    } else if (kind === 'vac id') {
      const col = {
        from: columnIndex(header, 'from'),
        to: columnIndex(header, 'to'),
        bore: columnIndex(header, 'inside'),
        conf: columnIndex(header, 'conf'),
        src: columnIndex(header, 'src'),
      };
      rows.forEach((cells) => {
        vacuumLines.push({
          id: cells[0],
          from: cells[col.from] ?? '',
          to: cells[col.to] ?? '',
          bore: cells[col.bore] ?? '',
          conf: cells[col.conf] ?? '',
          src: parseSrc(cells[col.src] ?? ''),
        });
      });
    } else if (kind === 'supply id') {
      const col = {
        when: columnIndex(header, 'when'),
        kind: columnIndex(header, 'kind'),
        item: columnIndex(header, 'item'),
        conf: columnIndex(header, 'conf'),
        src: columnIndex(header, 'src'),
      };
      rows.forEach((cells, index) => {
        const where = at(lineNo + 2 + offsets[index]);
        const row = {
          id: cells[0],
          when: [],
          kind: cells[col.kind] ?? '',
          item: cells[col.item] ?? '',
          conf: cells[col.conf] ?? '',
          src: parseSrc(cells[col.src] ?? ''),
        };
        try {
          row.when = expandIdList(cells[col.when] ?? '');
        } catch (error) {
          errors.push(`${where}: ${error.message}`);
        }
        if (!SUPPLY_KINDS.has(row.kind)) errors.push(`${where}: '${row.id}' kind must be one of ${[...SUPPLY_KINDS].join(', ')}`);
        if (row.when.length === 0 || !row.item) errors.push(`${where}: '${row.id}' needs what it is for and an item`);
        supplies.push(row);
      });
    } else if (kind === 'src') {
      const col = {
        title: columnIndex(header, 'source'),
        type: columnIndex(header, 'type'),
        years: columnIndex(header, 'years', 'covers'),
        url: columnIndex(header, 'url'),
      };
      rows.forEach((cells, index) => {
        const where = at(lineNo + 2 + offsets[index]);
        const id = cells[0];
        const urlCell = cells[col.url] ?? '';
        const url = urlCell.match(/https?:\/\/[^\s)>\]]+/)?.[0] ?? '';
        if (!/^S\d+$/.test(id)) errors.push(`${where}: source id '${id}' must look like S12`);
        sources.push({ id, title: cells[col.title] ?? '', type: cells[col.type] ?? '', years: cells[col.years] ?? '', url });
      });
    }
  }

  for (let i = 0; i < lines.length; i += 1) {
    const line = lines[i];
    const heading = line.match(/^(#{1,6})\s+(.*)$/);
    if (heading) {
      const level = heading[1].length;
      headings.length = level;
      headings[level - 1] = level === 1 ? '' : heading[2].trim();
      continue;
    }
    const fence = line.match(/^```(\w+)?\s*$/);
    if (fence) {
      const start = i;
      const block = [];
      i += 1;
      while (i < lines.length && !/^```\s*$/.test(lines[i])) {
        block.push(lines[i]);
        i += 1;
      }
      if (fence[1] === 'parttree') {
        const stack = [];
        const entries = block
          .map((raw, offset) => ({ raw, lineNo: start + 1 + offset }))
          .filter((entry) => entry.raw.trim() && !entry.raw.trim().startsWith('#'));
        let expanded = [];
        try {
          expanded = expandPartLines(entries);
        } catch (error) {
          errors.push(`${at(start)}: part tree block skipped: ${error.message}`);
        }
        for (const entry of expanded) addPartLine(entry.raw, entry.lineNo, stack);
      } else if (fence[1] === 'seq') {
        addSequence(block, start);
      } else if (fence[1] === 'job') {
        for (const side of jobSides(block)) {
          const parsed = parseJobBlock(side, start, section());
          errors.push(...parsed.errors);
          jobs.push(parsed.job);
        }
      }
      continue;
    }
    if (isTableLine(line) && i + 1 < lines.length && isSeparator(lines[i + 1])) {
      const header = splitRow(line);
      const rows = [];
      let j = i + 2;
      while (j < lines.length && isTableLine(lines[j])) {
        rows.push(splitRow(lines[j]));
        j += 1;
      }
      addTable(header, rows, i);
      i = j - 1;
    }
  }

  // ---- cross-checks -------------------------------------------------------
  const seen = new Map();
  const unique = (kind, id) => {
    const key = `${kind}:${id}`;
    if (seen.has(key)) errors.push(`duplicate ${kind} id '${id}'`);
    seen.set(key, true);
  };
  const sourceIds = new Set(sources.map((source) => source.id));
  sources.forEach((source) => unique('source', source.id));
  const checkSrc = (owner, list) => {
    for (const id of list) if (!sourceIds.has(id)) errors.push(`'${owner}' cites unknown source '${id}'`);
  };

  for (const group of fasteners) {
    unique('fastener group', group.id);
    checkSrc(group.id, group.src);
    if (partIndex.has(group.id)) errors.push(`'${group.id}' is both a part and a fastener group`);
    const parent = group.id.includes('.') ? group.id.slice(0, group.id.lastIndexOf('.')) : null;
    if (partIndex.size > 0 && (!parent || !partIndex.has(parent))) {
      errors.push(`fastener group '${group.id}': parent part '${parent}' is not in the part tree`);
    } else if (parent && partIndex.get(parent)?.count) {
      errors.push(`fastener group '${group.id}': parent '${parent}' is an instanced part (x${partIndex.get(parent).count}); give each instance its own id with a brace list`);
    }
    if (group.conf !== 'U' && group.src.length === 0) errors.push(`'${group.id}' is rated ${group.conf} but cites no source`);
    const sequence = sequences[group.id];
    if (group.order === 'sequence') {
      if (!sequence) {
        errors.push(`'${group.id}' is order-dependent but has no seq block`);
      } else if (group.qty !== null) {
        const sorted = [...sequence.tighten].sort((a, b) => a - b);
        const complete = sorted.length === group.qty && sorted.every((value, index) => value === index + 1);
        if (!complete) errors.push(`seq '${group.id}': tighten must list each position 1-${group.qty} exactly once`);
        if (sequence.loosen) {
          const loosen = [...sequence.loosen].sort((a, b) => a - b);
          if (loosen.length !== group.qty || !loosen.every((value, index) => value === index + 1)) {
            errors.push(`seq '${group.id}': loosen must list each position 1-${group.qty} exactly once`);
          }
        }
      }
    } else if (sequence) {
      errors.push(`'${group.id}' has a seq block but its order is '${group.order}'`);
    }
    if (group.qty === null) warnings.push(`quantity not verified: ${group.id}`);
  }
  for (const id of Object.keys(sequences)) {
    if (!fasteners.some((group) => group.id === id)) errors.push(`seq block for unknown fastener group '${id}'`);
  }
  for (const part of threadedParts) {
    unique('threaded part', part.id);
    checkSrc(part.id, part.src);
    const node = partIndex.get(part.id);
    if (!node) errors.push(`threaded part '${part.id}' is not in the part tree`);
    else if (!node.threaded) errors.push(`'${part.id}' has a threaded-part row but is not flagged 'threaded' in the part tree`);
    if (part.conf !== 'U' && part.src.length === 0) errors.push(`'${part.id}' is rated ${part.conf} but cites no source`);
  }
  const torqued = new Set(threadedParts.map((part) => part.id));
  for (const [id, node] of partIndex) {
    if (node.threaded && !torqued.has(id)) errors.push(`part '${id}' is flagged 'threaded' but has no row in a Part ID table`);
    if (node.threaded && node.children.length > 0) errors.push(`part '${id}' is flagged 'threaded' but has children`);
  }
  for (const wire of wires) {
    unique('wire', wire.id);
    checkSrc(wire.id, wire.src);
  }
  // A part-tree line may name the wire-table row it is a length of (`wire:<Wire ID>`).
  const wireIds = new Set(wires.map((wire) => wire.id));
  for (const [id, node] of partIndex) {
    if (node.wire === undefined) continue;
    if (node.kind !== 'wire') errors.push(`part '${id}' names wire '${node.wire}' but is not of kind 'wire'`);
    if (!wireIds.has(node.wire)) errors.push(`part '${id}' names wire '${node.wire}', which is not in a Wire ID table`);
  }
  for (const dim of dimensions) {
    unique('dimension', dim.id);
    checkSrc(dim.id, dim.src);
  }

  for (const line of vacuumLines) {
    unique('vacuum line', line.id);
    checkSrc(line.id, line.src);
    if (!CONFIDENCE.has(line.conf)) errors.push(`vacuum line '${line.id}' conf must be A, B, C or U`);
    if (partIndex.size > 0 && !partIndex.has(line.id)) errors.push(`vacuum line '${line.id}' is not in the part tree`);
  }
  const groupIds = new Set(fasteners.map((group) => group.id));
  for (const row of supplies) {
    unique('supply', row.id);
    checkSrc(row.id, row.src);
    if (!CONFIDENCE.has(row.conf)) errors.push(`supply '${row.id}' conf must be A, B, C or U`);
    for (const id of row.when) {
      if (partIndex.size > 0 && !partIndex.has(id) && !groupIds.has(id)) errors.push(`supply '${row.id}': '${id}' is neither a part nor a fastener group`);
    }
  }

  for (const row of connectors) checkSrc(`connector ${row.ids.join(', ')}`, row.src);
  if (partIndex.size > 0) errors.push(...checkJobs({ jobs, blockers, partRoots, fasteners, sourceIds }));

  // The open-items index of disputed values has to name every row marked
  // Disputed, and nothing else, so it cannot drift from the tables.
  const indexStart = lines.findIndex((line) => DISPUTE_INDEX_HEADING.test(line));
  if (indexStart !== -1) {
    let indexEnd = lines.findIndex((line, n) => n > indexStart && /^#{1,6}\s/.test(line));
    if (indexEnd === -1) indexEnd = lines.length;
    const listed = new Set();
    for (const line of lines.slice(indexStart + 1, indexEnd)) {
      const match = line.match(/^\|\s*`([^`]+)`/);
      if (match) listed.add(match[1]);
    }
    for (const id of disputedRows) {
      if (!listed.has(id)) errors.push(`'${id}' is marked Disputed but is not listed under "Values the sources dispute"`);
    }
    for (const id of listed) {
      if (!disputedRows.has(id)) errors.push(`'${id}' is listed under "Values the sources dispute" but its row is not marked Disputed`);
    }
  }

  return {
    data: {
      fasteners,
      sequences,
      partTree: partRoots,
      threadedParts,
      wires,
      dimensions,
      sources,
      jobs,
      blockers: Object.fromEntries(
        [...blockers].map(([id, row]) => [id, { first: row.first, truck: row.truck, carries: row.carries, why: row.why, conf: row.conf, src: row.src }]),
      ),
      connectors,
      modulePinout,
      vacuumLines,
      supplies,
    },
    errors,
    warnings,
    stats: {
      fastenerGroups: fasteners.length,
      fastenersTotal: fasteners.reduce((sum, group) => sum + (group.qty ?? 0), 0),
      unverifiedQuantities: fasteners.filter((group) => group.qty === null).length,
      standardTorque: fasteners.filter((group) => group.torqueStandard).length,
      disputed: fasteners.filter((group) => group.disputed).length + threadedParts.filter((part) => part.disputed).length,
      byConfidence: Object.fromEntries(
        [...CONFIDENCE].map((level) => [level, fasteners.filter((group) => group.conf === level).length]),
      ),
      parts: partIndex.size,
      threadedParts: threadedParts.length,
      wires: wires.length,
      dimensions: dimensions.length,
      sources: sources.length,
      sequences: Object.keys(sequences).length,
      jobs: jobs.length,
      blockers: blockers.size,
    },
  };
}
