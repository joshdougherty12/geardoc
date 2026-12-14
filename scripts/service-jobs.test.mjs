import assert from 'node:assert/strict';
import { test } from 'node:test';
import { expandIdList, expandPaired } from './lib/service-jobs.mjs';
import { parseVehicleSpec } from './lib/spec-parser.mjs';

const options = { materialKeys: ['cast_iron', 'steel_stamped'] };

const base = `
## Sources

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S1 | Shop manual | Factory | 1986 | https://example.org/manual |

## Truck

\`\`\`parttree
eng | Engine | - | asset:300_i6
  eng.cover | Valve cover | steel_stamped
  eng.gasket | Cover gasket | steel_stamped | gasket
  eng.head | Head | cast_iron
  eng.manifold | Manifold | cast_iron
  eng.starter | Starter | cast_iron | unit
  eng.pan | Oil pan | steel_stamped
  eng.top | Top end | -
    eng.top.{lh,rh} | {Left,Right} rocker | steel_stamped
    eng.top.pushrod | Pushrod | steel_stamped | x2
hood | Hood | steel_stamped
\`\`\`

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- |
| \`eng.cover.bolt\` | Cover bolts | 4 | 1/4-20 | 70–105 in-lb | any | A | S1 |
| \`eng.pan.screw\` | Pan screws | TBD | 1/4-20 | 10–12 ft-lb | any | A | S1 |
`;

const spec = (rows, jobs) => `${base}
### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
${rows}

${jobs}
`;

const job = (steps, extra = '') => `\`\`\`job
id: cover
title: Valve cover
search: valve cover, rocker cover
src: S1
basis: Valve cover
${extra}${steps}
\`\`\``;

test('parses jobs, blockers and the order they are written in', () => {
  const md = spec(
    '| `eng.cover` | `hood` | — | Hood first | B | S1 |\n| `eng.head` | `eng.cover eng.top.pushrod` | `eng.manifold` | Lifts with the manifold | B | S1 |',
    job('- remove hood | Hood off. | Hood on.\n- note | Drain. | Refill.\n- remove eng.cover.bolt eng.cover | Cover off.\n- remove eng.gasket | Gasket off. | New gasket.'),
  );
  const { data, errors, stats } = parseVehicleSpec(md, options);
  assert.deepEqual(errors, []);
  assert.equal(stats.jobs, 1);
  assert.equal(stats.blockers, 2);
  const [cover] = data.jobs;
  assert.deepEqual(cover.search, ['valve cover', 'rocker cover']);
  assert.deepEqual(cover.steps[2], { action: 'remove', ids: ['eng.cover.bolt', 'eng.cover'], text: 'Cover off.' });
  assert.equal(cover.steps[1].install, 'Refill.');
  assert.deepEqual(data.blockers['eng.head'].carries, ['eng.manifold']);
});

test('a job step out of order under the Shop Manual rules is an error', () => {
  const md = spec('| `eng.cover` | `hood` | — | Hood first | B | S1 |', job('- remove eng.cover.bolt eng.cover | Cover off.\n- remove hood | Hood off.'));
  const { errors } = parseVehicleSpec(md, options);
  assert.ok(errors.some((error) => error.includes("'hood' has to come off before 'eng.cover'")), errors.join('\n'));
});

test("a part's own fasteners must come off before it, unless their count is unverified", () => {
  const held = parseVehicleSpec(spec('', job('- remove eng.cover | Cover off.')), options);
  assert.ok(held.errors.some((error) => error.includes("still held by 'eng.cover.bolt'")));
  const unverified = parseVehicleSpec(spec('', job('- remove eng.pan | Pan off.')), options);
  assert.deepEqual(unverified.errors, []);
});

test('an assembly comes off as a unit only if it has a row', () => {
  const bare = parseVehicleSpec(spec('', job('- remove eng.top | Top end off.')), options);
  assert.ok(bare.errors.some((error) => error.includes("'eng.top' is an assembly")));
  const listed = parseVehicleSpec(spec('| `eng.top` | — | — | As a unit | C | S1 |', job('- remove eng.top | Top end off.')), options);
  assert.deepEqual(listed.errors, []);
});

test('parts carried away count as removed for later steps', () => {
  const md = spec(
    '| `eng.head` | — | `eng.manifold` | Lifts with the manifold | B | S1 |\n| `eng.gasket` | `eng.manifold` | — | Under it | B | S1 |',
    job('- remove eng.head | Head off.\n- remove eng.gasket | Gasket off.'),
  );
  assert.deepEqual(parseVehicleSpec(md, options).errors, []);
});

test('blockers after "in the truck:" do not count on the workbench', () => {
  const rows = '| `eng.pan` | `in the truck: eng.starter` | — | Starter out in the truck | B | S1 |';
  const truck = parseVehicleSpec(spec(rows, job('- remove eng.pan | Pan off.')), options);
  assert.ok(truck.errors.some((error) => error.includes("'eng.starter' has to come off before 'eng.pan'")));
  const bench = parseVehicleSpec(spec(rows, job('- remove eng.pan | Pan off.', 'bench: eng\n')), options);
  assert.deepEqual(bench.errors, []);
});

test('a loop in the parts in the way is an error', () => {
  const md = spec('| `eng.cover` | `eng.head` | — | a | B | S1 |\n| `eng.head` | `eng.cover` | — | b | B | S1 |', job('- note | Look.'));
  assert.ok(parseVehicleSpec(md, options).errors.some((error) => error.includes('loop')));
});

test('unknown ids, sources and after-jobs are errors', () => {
  const md = spec('| `eng.nothing` | `hood` | — | a | B | S9 |', job('- remove eng.ghost | Off.\n- after nowhere | First.'));
  const { errors } = parseVehicleSpec(md, options);
  assert.ok(errors.some((error) => error.includes("'eng.nothing' is neither")));
  assert.ok(errors.some((error) => error.includes("unknown source 'S9'")));
  assert.ok(errors.some((error) => error.includes("'eng.ghost' is neither")));
});

test('brace lists pair across a blocker row and expand freely elsewhere', () => {
  assert.deepEqual(expandIdList('eng.top.{lh,rh} hood, eng.cover'), ['eng.top.lh', 'eng.top.rh', 'hood', 'eng.cover']);
  assert.deepEqual(expandIdList('—'), []);
  const rows = expandPaired('eng.top.{lh,rh}', ['eng.top.{lh,rh}', 'hood eng.top.{lh,rh}.x', 'x_{1..2}']);
  assert.deepEqual(rows, [
    ['eng.top.lh', 'hood eng.top.lh.x', 'x_{1..2}'],
    ['eng.top.rh', 'hood eng.top.rh.x', 'x_{1..2}'],
  ]);
});

test('a job with an @ in its id becomes a left and a right job', () => {
  const block = job('- remove eng.top.@ | rocker').replace('id: cover', 'id: rocker_@').replace('title: Valve cover', 'title: Rocker');
  const { data, errors } = parseVehicleSpec(spec('', block), options);
  assert.deepEqual(errors, []);
  assert.deepEqual(
    data.jobs.map(({ id, title, steps }) => [id, title, steps[0].ids]),
    [
      ['rocker_lh', 'Rocker, left', ['eng.top.lh']],
      ['rocker_rh', 'Rocker, right', ['eng.top.rh']],
    ],
  );
});
