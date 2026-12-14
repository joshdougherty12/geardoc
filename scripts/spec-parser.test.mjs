import assert from 'node:assert/strict';
import { test } from 'node:test';
import { parseTorqueRange, parseVehicleSpec, STANDARD_TORQUE_FLAG } from './lib/spec-parser.mjs';

const options = { materialKeys: ['cast_iron', 'steel_stamped'], wireKeys: ['R', 'LG', 'W', 'BK'] };

const good = `
# Spec

## Sources

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S1 | Shop manual | Factory | 1986 | https://example.org/manual |

## Engine

\`\`\`parttree
eng | Engine | - | asset:300_i6
  eng.head | Cylinder head | cast_iron
  eng.cover | Cover | steel_stamped | unit
  eng.cap | Main cap | cast_iron | x7
\`\`\`

### Fasteners

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- |
| \`eng.head.bolt\` | Head bolts | 4 | 1/2-13 hex (3/4 in) | 50–55, then 70–85 ft-lb | sequence | A | S1 |
| \`eng.cover.bolt\` | Cover bolts | TBD | 1/4-20 hex (7/16 in) | ${STANDARD_TORQUE_FLAG} | any | U | — |

\`\`\`seq
group: eng.head.bolt
positions: 1-4 front to rear
tighten: 2, 3, 1, 4
steps: 50–55 ft-lb | 70–85 ft-lb
\`\`\`

## Wiring

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| \`ign.run_feed\` | Ignition | Switch | Module | R/LG | 16 | Run feed | A | S1 |

## Dimensions

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| \`chassis.wheelbase\` | Wheelbase | 116.8 in | A | S1 |
`;

test('parses every structured block of a well-formed spec', () => {
  const { data, errors, warnings, stats } = parseVehicleSpec(good, options);
  assert.deepEqual(errors, []);
  assert.equal(stats.fastenerGroups, 2);
  assert.equal(stats.fastenersTotal, 4);
  assert.equal(stats.parts, 4);

  const head = data.fasteners[0];
  assert.equal(head.id, 'eng.head.bolt');
  assert.equal(head.qty, 4);
  assert.equal(head.section, 'Engine > Fasteners');
  assert.deepEqual(head.torqueRange, { min: 70, max: 85, unit: 'ft-lb' });
  assert.deepEqual(head.src, ['S1']);
  assert.deepEqual(data.sequences['eng.head.bolt'].tighten, [2, 3, 1, 4]);
  assert.deepEqual(data.sequences['eng.head.bolt'].steps, ['50–55 ft-lb', '70–85 ft-lb']);

  const cover = data.fasteners[1];
  assert.equal(cover.qty, null);
  assert.equal(cover.torqueStandard, true);
  assert.deepEqual(warnings, ['quantity not verified: eng.cover.bolt']);

  const engine = data.partTree[0];
  assert.equal(engine.asset, '300_i6');
  assert.equal(engine.children[2].count, 7);
  assert.equal(engine.children[1].kind, 'unit');
  assert.equal(engine.children[0].kind, undefined);
  assert.equal(data.wires[0].base, 'R');
  assert.equal(data.wires[0].stripe, 'LG');
  assert.deepEqual({ value: data.dimensions[0].value, unit: data.dimensions[0].unit }, { value: 116.8, unit: 'in' });
  assert.equal(data.sources[0].url, 'https://example.org/manual');
});

test('rejects a sequence that is not a permutation of the positions', () => {
  const { errors } = parseVehicleSpec(good.replace('tighten: 2, 3, 1, 4', 'tighten: 2, 3, 1, 1'), options);
  assert.ok(errors.some((error) => error.includes('each position 1-4 exactly once')), errors.join('\n'));
});

test('rejects a fastener group whose parent part is missing', () => {
  const { errors } = parseVehicleSpec(good.replace('`eng.cover.bolt`', '`eng.lid.bolt`'), options);
  assert.ok(errors.some((error) => error.includes("parent part 'eng.lid'")), errors.join('\n'));
});

test('rejects unknown sources, materials and wire colours', () => {
  const broken = good.replace('| A | S1 |\n| `eng.cover', '| A | S9 |\n| `eng.cover').replace('steel_stamped', 'unobtanium').replace('R/LG', 'R/ZZ');
  const { errors } = parseVehicleSpec(broken, options);
  assert.ok(errors.some((error) => error.includes("unknown source 'S9'")), errors.join('\n'));
  assert.ok(errors.some((error) => error.includes("unknown material 'unobtanium'")), errors.join('\n'));
  assert.ok(errors.some((error) => error.includes("unknown wire colour code 'ZZ'")), errors.join('\n'));
});

test('a sourced confidence rating must cite a source', () => {
  const { errors } = parseVehicleSpec(good.replace('| any | U | — |', '| any | B | — |'), options);
  assert.ok(errors.some((error) => error.includes('rated B but cites no source')), errors.join('\n'));
});

test('reads the final step of a multi-step torque', () => {
  assert.deepEqual(parseTorqueRange('15–20 ft-lb'), { min: 15, max: 20, unit: 'ft-lb' });
  assert.deepEqual(parseTorqueRange('Step 1 50-55; final 70-85 ft-lb'), { min: 70, max: 85, unit: 'ft-lb' });
  assert.deepEqual(parseTorqueRange('48 in-lb'), { min: 48, max: 48, unit: 'in-lb' });
  assert.equal(parseTorqueRange(STANDARD_TORQUE_FLAG), undefined);
});

test('brace lists expand mirrored parts, fastener rows and sequences', () => {
  const doc = `
| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S1 | Shop manual | Factory | 1986 | https://example.org/manual |

\`\`\`parttree
axle | Axle | -
  axle.{lh,rh} | {Left,Right} wheel end | -
    axle.{lh,rh}.hub | {Left,Right} hub | cast_iron
    axle.{lh,rh}.stud_{1..3} | {Left,Right} stud {1..3} | steel_stamped
    axle.{lh,rh}.pad_{front,rear} | {Left,Right} pad, {front,rear} | steel_stamped
  axle.cover | Cover | steel_stamped
\`\`\`

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- |
| \`axle.{lh,rh}.hub.nut\` | {Left,Right} hub nuts | 4 | 1/2-20 | 90–110 ft-lb | sequence | A | S1 |

\`\`\`seq
group: axle.{lh,rh}.hub.nut
positions: clockwise from the top
tighten: 1, 3, 2, 4
\`\`\`
`;
  const { data, errors } = parseVehicleSpec(doc, options);
  assert.deepEqual(errors, []);
  const axle = data.partTree[0];
  assert.deepEqual(axle.children.map((node) => node.id), ['axle.lh', 'axle.rh', 'axle.cover']);
  assert.equal(axle.children[1].label, 'Right wheel end');
  assert.deepEqual(
    axle.children[1].children.map((node) => node.id),
    ['axle.rh.hub', 'axle.rh.stud_1', 'axle.rh.stud_2', 'axle.rh.stud_3', 'axle.rh.pad_front', 'axle.rh.pad_rear'],
  );
  assert.equal(axle.children[1].children[3].label, 'Right stud 3');
  assert.equal(axle.children[0].children[4].label, 'Left pad, front');
  assert.equal(axle.children[1].children[5].label, 'Right pad, rear');
  assert.deepEqual(data.fasteners.map((group) => group.id), ['axle.lh.hub.nut', 'axle.rh.hub.nut']);
  assert.equal(data.fasteners[1].label, 'Right hub nuts');
  assert.deepEqual(Object.keys(data.sequences), ['axle.lh.hub.nut', 'axle.rh.hub.nut']);
});

test('a fastener group may not hang off an instanced part', () => {
  const doc = `
\`\`\`parttree
eng | Engine | -
  eng.cap | Main cap | cast_iron | x7
\`\`\`

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- |
| \`eng.cap.bolt\` | Main cap bolts | 14 | 1/2-13 | 60–70 ft-lb | any | U | — |
`;
  const { errors } = parseVehicleSpec(doc, options);
  assert.equal(errors.length, 1);
  assert.match(errors[0], /instanced part/);
});

test('an ambiguous brace list is an error, not a silent mispairing', () => {
  const doc = `
\`\`\`parttree
axle | Axle | -
  axle.{lh,rh} | {Left,Right} wheel end | -
    axle.{lh,rh}.pad_{front,rear} | Pad, {front,rear} | steel_stamped
\`\`\`
`;
  const { errors } = parseVehicleSpec(doc, options);
  assert.equal(errors.length, 1);
  assert.match(errors[0], /brace list/);
});

test('threaded parts carry their own thread and torque', () => {
  const doc = `
| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S1 | Shop manual | Factory | 1986 | https://example.org/manual |

\`\`\`parttree
eng | Engine | -
  eng.plug_{1..2} | Spark plug {1..2} | steel_stamped | threaded
  eng.drain_plug | Drain plug | steel_stamped | threaded
  eng.pan | Oil pan | steel_stamped
\`\`\`

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| \`eng.plug_{1..2}\` | Not published | 10–15 ft-lb | A | S1 | Plug {1..2} |
| \`eng.drain_plug\` | Not published | 15–25 ft-lb | A | S1 | |
`;
  const { data, errors, stats } = parseVehicleSpec(doc, options);
  assert.deepEqual(errors, []);
  assert.deepEqual(data.threadedParts.map((part) => part.id), ['eng.plug_1', 'eng.plug_2', 'eng.drain_plug']);
  assert.deepEqual(data.threadedParts[0].torqueRange, { min: 10, max: 15, unit: 'ft-lb' });
  assert.equal(data.threadedParts[1].notes, 'Plug 2');
  assert.equal(data.threadedParts[1].disputed, undefined);
  assert.equal(data.partTree[0].children[0].threaded, true);
  assert.equal(data.partTree[0].children[3].threaded, undefined);
  assert.equal(stats.threadedParts, 3);

  const missingRow = parseVehicleSpec(doc.replace(/\| `eng\.drain_plug` .*\n/, ''), options);
  assert.ok(missingRow.errors.some((error) => error.includes("'eng.drain_plug' is flagged 'threaded' but has no row")), missingRow.errors.join('\n'));

  const notFlagged = parseVehicleSpec(doc.replace('`eng.drain_plug` |', '`eng.pan` |'), options);
  assert.ok(notFlagged.errors.some((error) => error.includes("'eng.pan' has a threaded-part row but is not flagged")), notFlagged.errors.join('\n'));
});

test('a torque or note that opens with Disputed is flagged, and an unresolved one carries no range', () => {
  const doc = `
| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S1 | Shop manual | Factory | 1986 | https://example.org/manual |

\`\`\`parttree
trans | Transmission | -
  trans.case | Case | cast_iron
  trans.cover | Cover | cast_iron
\`\`\`

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| \`trans.case.bolt\` | Case bolts | 4 | 9/16-12 | Disputed, both in ft-lb: 35–50 (figure) or 70–110 (table) | any | B | S1 | |
| \`trans.cover.bolt\` | Cover bolts | 8 | 3/8-16 | 12–18 ft-lb | any | B | S1 | Disputed: an older chart prints 9–12. |
`;
  const { data, errors, stats } = parseVehicleSpec(doc, options);
  assert.deepEqual(errors, []);
  assert.equal(data.fasteners[0].disputed, true);
  assert.equal(data.fasteners[0].torqueRange, undefined);
  assert.equal(data.fasteners[1].disputed, true);
  assert.deepEqual(data.fasteners[1].torqueRange, { min: 12, max: 18, unit: 'ft-lb' });
  assert.equal(stats.disputed, 2);
});

test('the index of disputed values must list exactly the rows marked Disputed', () => {
  const doc = (index) => `
| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S1 | Shop manual | Factory | 1986 | https://example.org/manual |

\`\`\`parttree
faxle | Front axle | -
  faxle.{lh,rh} | {Left,Right} wheel end | -
    faxle.{lh,rh}.shock | Shock absorber | cast_iron
\`\`\`

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| \`faxle.{lh,rh}.shock.upper_nut\` | {Left,Right} shock upper nut | 1 | 3/8-24 | 25 ft-lb | single | B | S1 | Disputed: 25–35 in one manual, 15–25 in another. |
| \`faxle.{lh,rh}.shock.lower_bolt\` | {Left,Right} shock lower bolt | 1 | 1/2-13 | 40–60 ft-lb | single | B | S1 | |

### Values the sources dispute

| Row | Item | Section |
| --- | --- | --- |
${index}

### Next heading
`;
  const good = parseVehicleSpec(doc('| `faxle.{lh,rh}.shock.upper_nut` | Shock upper nut | Front axle |'), options);
  assert.deepEqual(good.errors, []);
  assert.equal(good.stats.disputed, 2);

  const missing = parseVehicleSpec(doc('| — | — | — |'), options);
  assert.ok(missing.errors.some((error) => error.includes("'faxle.{lh,rh}.shock.upper_nut' is marked Disputed but is not listed")), missing.errors.join('\n'));

  const stale = parseVehicleSpec(
    doc('| `faxle.{lh,rh}.shock.upper_nut` | Shock upper nut | Front axle |\n| `faxle.{lh,rh}.shock.lower_bolt` | Shock lower bolt | Front axle |'),
    options,
  );
  assert.ok(stale.errors.some((error) => error.includes("'faxle.{lh,rh}.shock.lower_bolt' is listed under")), stale.errors.join('\n'));
});

test('a wire part names a row of the wire table, and only a wire may', () => {
  const tree = (line) => good.replace('  eng.cap | Main cap | cast_iron | x7', `  eng.cap | Main cap | cast_iron | x7\n${line}`);

  const ok = parseVehicleSpec(tree('  eng.feed | Run feed, engine end | cast_iron | wire wire:ign.run_feed'), options);
  assert.deepEqual(ok.errors, []);
  const node = ok.data.partTree[0].children.find((child) => child.id === 'eng.feed');
  assert.equal(node.wire, 'ign.run_feed');
  assert.equal(node.kind, 'wire');

  const unknown = parseVehicleSpec(tree('  eng.feed | Run feed, engine end | cast_iron | wire wire:ign.nowhere'), options);
  assert.ok(unknown.errors.some((error) => error.includes("not in a Wire ID table")), unknown.errors.join('\n'));

  const notWire = parseVehicleSpec(tree('  eng.feed | Run feed, engine end | cast_iron | wire:ign.run_feed'), options);
  assert.ok(notWire.errors.some((error) => error.includes("is not of kind 'wire'")), notWire.errors.join('\n'));
});
