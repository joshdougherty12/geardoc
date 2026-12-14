// Rewrites the list under "### Values the sources dispute" in docs/VEHICLE_SPEC.md
// from the rows that are marked Disputed. `npm run spec` fails when the two differ.
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const path = join(dirname(fileURLToPath(import.meta.url)), '..', 'docs/VEHICLE_SPEC.md');
const lines = readFileSync(path, 'utf8').split(/\r?\n/);
const cells = (line) => line.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map((cell) => cell.trim());
const disputed = (text) => /^disputed\b/i.test(text ?? '');

// Labels of parts, keyed by the id as written in the part tree.
const partLabels = new Map();
let inTree = false;
for (const line of lines) {
  if (line.startsWith('```')) inTree = line.startsWith('```parttree');
  else if (inTree && line.includes('|')) {
    const [id, label] = line.split('|').map((cell) => cell.trim());
    partLabels.set(id, label);
  }
}

const rows = [];
let section = '';
for (let i = 0; i < lines.length; i += 1) {
  const heading = lines[i].match(/^## (.*)$/);
  if (heading) section = heading[1].replace(/\s*[(:].*$/, '');
  const header = cells(lines[i]).map((cell) => cell.toLowerCase());
  if (!lines[i].startsWith('|') || (header[0] !== 'group id' && header[0] !== 'part id')) continue;
  const torqueAt = header.findIndex((cell) => cell.startsWith('torque'));
  const notesAt = header.findIndex((cell) => cell.startsWith('notes'));
  for (i += 2; i < lines.length && lines[i].startsWith('|'); i += 1) {
    const row = cells(lines[i]);
    if (!disputed(row[torqueAt]) && !disputed(row[notesAt])) continue;
    const id = row[0].replaceAll('`', '');
    rows.push({ id, label: header[0] === 'group id' ? row[1] : (partLabels.get(id) ?? ''), section });
  }
  i -= 1;
}

const start = lines.findIndex((line) => /^#{1,6}\s+Values the sources dispute\s*$/i.test(line));
if (start === -1) throw new Error('docs/VEHICLE_SPEC.md has no "Values the sources dispute" heading');
let end = lines.findIndex((line, n) => n > start && /^#{1,6}\s/.test(line));
if (end === -1) end = lines.length;
const body = [
  '',
  `${rows.length} rows are marked "Disputed". Each one says, where it stands, who prints what and which value the row uses. This list is written by \`npm run spec:disputes\`, and \`npm run spec\` fails if it and the rows differ.`,
  '',
  '| Row | Item | Section |',
  '| --- | --- | --- |',
  ...rows.map((row) => `| \`${row.id}\` | ${row.label} | ${row.section} |`),
  '',
];
lines.splice(start + 1, end - start - 1, ...body);
writeFileSync(path, lines.join('\n'));
console.log(`dispute index: ${rows.length} rows`);
