// Validates built GLBs against the spec: every part-tree line present with its kind, label and parent,
// fastener counts, threaded parts, wires, budgets.
//   npm run models:check            -> every asset whose status is not `planned`
//   npm run models:check -- 300_i6  -> just that asset
//   npm run models:check -- 300_i6 --out /some/folder  -> the one in that folder
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { readGlb } from './lib/glb.mjs';
import { checkModel, expectedNodes } from './lib/model-checks.mjs';
import { generatedPath } from './lib/references.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const readJson = (path) => JSON.parse(readFileSync(path, 'utf8'));

const registry = readJson(join(root, 'spec/assets.json')).assets;
const fixtureDir = join(root, 'spec/fixtures');
const fixtures = readdirSync(fixtureDir)
  .filter((name) => name.endsWith('.json'))
  .map((name) => join(fixtureDir, name));

/** What a vehicle's reference says, with the test fixtures. Two vehicles may use the same ids. */
function readSpec(vehicle) {
  const spec = { groups: new Map(), threadedIds: new Set(), wireIds: new Set(), partTree: [] };
  for (const file of [generatedPath(vehicle), ...fixtures].filter((path) => existsSync(path))) {
    const data = readJson(file);
    for (const group of data.fasteners ?? []) spec.groups.set(group.id, group);
    for (const part of data.threadedParts ?? []) spec.threadedIds.add(part.id);
    for (const wire of data.wires ?? []) spec.wireIds.add(wire.id);
    spec.partTree.push(...(data.partTree ?? []));
  }
  return spec;
}
const specs = new Map();

const args = process.argv.slice(2);
const outAt = args.indexOf('--out');
const [, models = join(root, 'public/models')] = outAt === -1 ? [] : args.splice(outAt, 2);
const requested = args.filter((arg) => !arg.startsWith('--'));
const assets = registry.filter((asset) => (requested.length > 0 ? requested.includes(asset.name) : asset.status !== 'planned'));

let failed = false;
for (const asset of assets) {
  const path = join(models, `${asset.name}.glb`);
  if (!existsSync(path)) {
    console.error(`FAIL ${asset.name}: ${path} does not exist (run \`npm run models\`)`);
    failed = true;
    continue;
  }
  const glb = readGlb(path);
  const vehicle = asset.vehicle ?? '1986_ford_f150_4wd';
  if (!specs.has(vehicle)) specs.set(vehicle, readSpec(vehicle));
  const { groups, threadedIds, wireIds, partTree } = specs.get(vehicle);
  // A vehicle's asset is checked line for line against its part tree. The test fixture has no part tree.
  const expected = expectedNodes(partTree, asset.name);
  const tree = expected.size > 0 ? { nodes: expected, wires: wireIds } : null;
  const { errors, stats } = checkModel(glb.json, asset, groups, threadedIds, tree);
  if (!tree && asset.status !== 'fixture') errors.push(`no part-tree line in the spec belongs to asset '${asset.name}'`);
  const kb = glb.byteLength / 1024;
  if (kb > asset.budget.maxKB) errors.push(`file is ${kb.toFixed(0)} kB, budget is ${asset.budget.maxKB} kB`);
  if (stats.triangles > asset.budget.maxTriangles) {
    errors.push(`${stats.triangles} triangles drawn, budget is ${asset.budget.maxTriangles}`);
  }
  const summary =
    `${kb.toFixed(1)} kB, ${stats.nodes} nodes, ${stats.meshes} meshes for ${stats.meshNodes} mesh nodes, ` +
    `${stats.materials} materials, ${stats.triangles} tris, ${stats.fasteners} fasteners in ${stats.fastenerGroups} groups, ` +
    `${stats.threadedParts} threaded parts, ${stats.wireNodes} wires; ${stats.uncountedGroups} groups left out because the spec has no count for them`;
  if (errors.length > 0) {
    failed = true;
    console.error(`FAIL ${asset.name}: ${summary}`);
    for (const error of errors) console.error(`  - ${error}`);
  } else {
    console.log(`ok   ${asset.name}: ${summary}`);
  }
}
if (assets.length === 0) console.log('no built assets to check');
process.exit(failed ? 1 : 0);
