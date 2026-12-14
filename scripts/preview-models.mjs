// Renders inspection images of a built model with Blender, for checking geometry by eye.
//   npm run models:preview -- 300_i6
//   npm run models:preview -- 300_i6 --views fl,rr --hide eng.air_cleaner --out /tmp/preview
// Every option after the asset name is passed to blender/preview.py, which documents them.
import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { findBlender } from './lib/find-blender.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const registry = JSON.parse(readFileSync(join(root, 'spec/assets.json'), 'utf8')).assets;

const [name, ...options] = process.argv.slice(2);
const whole = ['truck', 'mustang']; // every asset of the vehicle, in place
if (!name || name.startsWith('--') || !(whole.includes(name) || registry.some((asset) => asset.name === name))) {
  console.error(`Usage: npm run models:preview -- <asset> [options]. Assets: ${registry.map((asset) => asset.name).join(', ')}`);
  process.exit(1);
}

const run = spawnSync(
  findBlender(),
  ['--background', '--factory-startup', '--python-exit-code', '1', '--python', join(root, 'blender/preview.py'), '--', '--asset', name, ...options],
  { cwd: root, encoding: 'utf8' },
);
const log = `${run.stdout ?? ''}${run.stderr ?? ''}`;
if (run.status !== 0) {
  console.error(log);
  console.error(`Blender exited with status ${run.status}`);
  process.exit(1);
}
for (const line of log.split('\n')) if (line.startsWith('[f150]')) console.log(line);
