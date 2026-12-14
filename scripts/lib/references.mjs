// The engineering references: one per vehicle. Either one document, or a folder of them
// (one per system) that are read in name order as one.
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

export const root = join(dirname(fileURLToPath(import.meta.url)), '../..');

/** `source` is a document, or a folder of them. */
export const references = [
  { vehicle: '1986_ford_f150_4wd', source: 'docs/VEHICLE_SPEC.md' },
  { vehicle: '1969_ford_mustang_gt', source: 'docs/vehicles/1969_ford_mustang_gt' },
];

/** Where the spec generated from a vehicle's reference goes. */
export const generatedPath = (vehicle) => join(root, 'spec/generated', `${vehicle}.json`);

/** A vehicle's reference: its text, and where a line of that text came from. Null when none is written yet. */
export function readReference(reference) {
  const path = join(root, reference.source);
  if (!existsSync(path)) return null;
  const files = reference.source.endsWith('.md')
    ? [reference.source]
    : readdirSync(path)
        .filter((name) => /^\d.*\.md$/.test(name))
        .sort()
        .map((name) => `${reference.source}/${name}`);
  if (files.length === 0) return null;
  const lines = [];
  const from = [];
  for (const file of files) {
    from.push({ file, start: lines.length });
    lines.push(...readFileSync(join(root, file), 'utf8').split(/\r?\n/), '');
  }
  /** "line 12: …" as "docs/x.md:12: …". */
  const locate = (message) =>
    message.replace(/^line (\d+)/, (_all, number) => {
      const n = Number(number) - 1;
      const { file, start } = from.findLast((each) => each.start <= n) ?? from[0];
      return `${file}:${n - start + 1}`;
    });
  return { text: lines.join('\n'), files, locate };
}
