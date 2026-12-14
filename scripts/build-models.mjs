// Runs the Blender builders headlessly, then validates what they wrote.
//   npm run models                -> every asset that has a builder (status built | fixture)
//   npm run models -- 300_i6      -> just that asset
//   npm run models -- --save-blend pipeline_check
//   npm run models -- --out /some/folder 300_i6   -> written there, to look at before it replaces the released model
import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { findBlender } from './lib/find-blender.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const registry = JSON.parse(readFileSync(join(root, 'spec/assets.json'), 'utf8')).assets;

const args = process.argv.slice(2);
const outAt = args.indexOf('--out');
const out = outAt === -1 ? [] : args.splice(outAt, 2);
const flags = [...args.filter((arg) => arg.startsWith('--')), ...out];
const requested = args.filter((arg) => !arg.startsWith('--'));
const names = requested.length > 0 ? requested : registry.filter((asset) => asset.status !== 'planned').map((asset) => asset.name);

for (const name of names) {
  if (!registry.some((asset) => asset.name === name)) {
    console.error(`Unknown asset '${name}'. Known: ${registry.map((asset) => asset.name).join(', ')}`);
    process.exit(1);
  }
}

const blender = findBlender();
console.log(`blender: ${blender}`);
const build = spawnSync(
  blender,
  [
    '--background',
    '--factory-startup',
    '--python-exit-code',
    '1',
    '--python',
    join(root, 'blender/build.py'),
    '--',
    ...names.flatMap((name) => ['--asset', name]),
    ...flags,
  ],
  { cwd: root, encoding: 'utf8' },
);
const log = `${build.stdout ?? ''}${build.stderr ?? ''}`;
if (build.status !== 0) {
  console.error(log);
  console.error(`Blender exited with status ${build.status}`);
  process.exit(1);
}
for (const line of log.split('\n')) if (line.startsWith('[f150]')) console.log(line);

const check = spawnSync(process.execPath, [join(root, 'scripts/validate-models.mjs'), ...names, ...out], { cwd: root, stdio: 'inherit' });
process.exit(check.status ?? 1);
