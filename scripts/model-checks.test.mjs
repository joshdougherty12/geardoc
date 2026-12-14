import assert from 'node:assert/strict';
import { test } from 'node:test';
import { checkModel, expectedNodes } from './lib/model-checks.mjs';

const asset = { name: 'demo', roots: ['demo'], budget: { maxKB: 100, maxTriangles: 1000 } };
const groups = new Map([['demo.cover.bolt', { qty: 2 }]]);

function scene(overrides = {}) {
  const bolt = (seq) => ({
    name: `demo.cover.bolt.0${seq}`,
    mesh: 1,
    extras: { id: `demo.cover.bolt.0${seq}`, kind: 'fastener', label: `Bolt ${seq}`, group: 'demo.cover.bolt', seq },
  });
  return {
    extensionsUsed: ['KHR_draco_mesh_compression'],
    accessors: [{ count: 36 }, { count: 60 }],
    meshes: [{ primitives: [{ indices: 0, attributes: {} }] }, { primitives: [{ indices: 1, attributes: {} }] }],
    nodes: [
      { name: 'demo', children: [1], extras: { id: 'demo', kind: 'assembly', label: 'Demo' } },
      { name: 'demo.cover', mesh: 0, children: [2, 3], extras: { id: 'demo.cover', kind: 'part', label: 'Cover' } },
      bolt(1),
      bolt(2),
    ],
    ...overrides,
  };
}

test('accepts a scene that matches the spec', () => {
  const { errors, stats } = checkModel(scene(), asset, groups);
  assert.deepEqual(errors, []);
  assert.equal(stats.triangles, 12 + 20 + 20);
  assert.equal(stats.fasteners, 2);
});

test('reports a fastener count that disagrees with the spec', () => {
  const gltf = scene();
  gltf.nodes.pop();
  gltf.nodes[1].children = [2];
  const { errors } = checkModel(gltf, asset, groups);
  assert.ok(errors.some((error) => error.includes('spec says 2, model has 1')), errors.join('\n'));
});

test('reports fasteners whose group is missing from the spec', () => {
  const { errors } = checkModel(scene(), asset, new Map());
  assert.ok(errors.some((error) => error.includes('not in the spec')), errors.join('\n'));
});

test('reports a model built from an unverified quantity', () => {
  const { errors } = checkModel(scene(), asset, new Map([['demo.cover.bolt', { qty: null }]]));
  assert.ok(errors.some((error) => error.includes('quantity is unverified')), errors.join('\n'));
});

test('reports missing Draco, embedded images and untagged nodes', () => {
  const gltf = scene({ extensionsUsed: [], images: [{}] });
  gltf.nodes[1].extras = undefined;
  const { errors } = checkModel(gltf, asset, groups);
  assert.ok(errors.some((error) => error.includes('KHR_draco_mesh_compression')), errors.join('\n'));
  assert.ok(errors.some((error) => error.includes('image textures')), errors.join('\n'));
  assert.ok(errors.some((error) => error.includes('no id in its extras')), errors.join('\n'));
});

test('a threaded part must be tagged in the model and listed in the spec, both ways', () => {
  const withPlug = () => {
    const gltf = scene();
    gltf.nodes[1].children = [2, 3, 4];
    gltf.nodes.push({ name: 'demo.cover.plug', mesh: 1, extras: { id: 'demo.cover.plug', kind: 'part', label: 'Plug', threaded: true } });
    return gltf;
  };
  const listed = new Set(['demo.cover.plug']);

  const ok = checkModel(withPlug(), asset, groups, listed);
  assert.deepEqual(ok.errors, []);
  assert.equal(ok.stats.threadedParts, 1);

  const unlisted = checkModel(withPlug(), asset, groups, new Set());
  assert.ok(unlisted.errors.some((error) => error.includes('no Part ID row')), unlisted.errors.join('\n'));

  const untagged = withPlug();
  delete untagged.nodes[4].extras.threaded;
  const missing = checkModel(untagged, asset, groups, listed);
  assert.ok(missing.errors.some((error) => error.includes('does not tag it')), missing.errors.join('\n'));

  const onBolt = scene();
  onBolt.nodes[2].extras.threaded = true;
  const wrongKind = checkModel(onBolt, asset, groups, new Set(['demo.cover.bolt.01']));
  assert.ok(wrongKind.errors.some((error) => error.includes('cannot be tagged threaded')), wrongKind.errors.join('\n'));
});

// ---- checks against the part tree ------------------------------------------------------------

const partTree = [
  {
    id: 'demo',
    label: 'Demo',
    material: null,
    asset: 'demo',
    children: [
      { id: 'demo.cover', label: 'Cover', material: 'steel', children: [] },
      { id: 'demo.lead', label: 'Lead', material: 'rubber', kind: 'wire', wire: 'w.lead', children: [] },
      { id: 'demo.pin', label: 'Pin', material: 'steel', count: 2, children: [] },
      { id: 'demo.other', label: 'Elsewhere', material: 'steel', asset: 'another', children: [] },
    ],
  },
];
const tree = () => ({ nodes: expectedNodes(partTree, 'demo'), wires: new Set(['w.lead']) });

function fullScene() {
  const gltf = scene();
  gltf.nodes[0].children = [1, 4, 5, 6];
  gltf.nodes.push(
    { name: 'demo.lead', mesh: 1, extras: { id: 'demo.lead', kind: 'wire', label: 'Lead', wire: 'w.lead' } },
    { name: 'demo.pin.1', mesh: 1, extras: { id: 'demo.pin.1', kind: 'part', label: 'Pin 1' } },
    { name: 'demo.pin.2', mesh: 1, extras: { id: 'demo.pin.2', kind: 'part', label: 'Pin 2' } },
  );
  return gltf;
}

test('expectedNodes lists the asset\'s own lines and expands instanced parts', () => {
  const nodes = expectedNodes(partTree, 'demo');
  assert.deepEqual([...nodes.keys()], ['demo', 'demo.cover', 'demo.lead', 'demo.pin.1', 'demo.pin.2']);
  assert.equal(nodes.get('demo').kind, 'assembly');
  assert.equal(nodes.get('demo.lead').wire, 'w.lead');
  assert.equal(nodes.get('demo.pin.2').label, 'Pin 2');
  assert.equal(nodes.get('demo.pin.2').parent, 'demo');
});

test('accepts a model that matches its part tree node for node', () => {
  const { errors, stats } = checkModel(fullScene(), asset, groups, new Set(), tree());
  assert.deepEqual(errors, []);
  assert.equal(stats.wireNodes, 1);
});

test('reports part-tree lines that are missing, extra, mislabelled or under the wrong parent', () => {
  const missing = fullScene();
  missing.nodes.pop();
  missing.nodes[0].children = [1, 4, 5];
  assert.ok(checkModel(missing, asset, groups, new Set(), tree()).errors.some((error) => error.includes('1 part-tree lines are not in the model: demo.pin.2')));

  const extra = fullScene();
  extra.nodes[0].children.push(7);
  extra.nodes.push({ name: 'demo.stray', mesh: 1, extras: { id: 'demo.stray', kind: 'part', label: 'Stray' } });
  assert.ok(checkModel(extra, asset, groups, new Set(), tree()).errors.some((error) => error.includes("'demo.stray': not a line of this asset's part tree")));

  const relabelled = fullScene();
  relabelled.nodes[1].extras.label = 'Lid';
  relabelled.nodes[1].extras.kind = 'unit';
  const found = checkModel(relabelled, asset, groups, new Set(), tree()).errors;
  assert.ok(found.some((error) => error.includes("label is 'Lid', the part tree says 'Cover'")), found.join('\n'));
  assert.ok(found.some((error) => error.includes("kind is 'unit', the part tree says 'part'")), found.join('\n'));

  const moved = fullScene();
  moved.nodes[0].children = [1, 4, 5];
  moved.nodes[1].children = [2, 3, 6];
  assert.ok(checkModel(moved, asset, groups, new Set(), tree()).errors.some((error) => error.includes("'demo.pin.2': parent is 'demo.cover', the part tree says 'demo'")));
});

test('a counted fastener group has to be modelled, under the part it retains', () => {
  const none = fullScene();
  none.nodes[1].children = [];
  none.nodes[0].children = [1, 2, 3, 4, 5, 6];
  const errors = checkModel(none, asset, groups, new Set(), tree()).errors;
  assert.ok(errors.some((error) => error.includes("hangs under the part its group retains ('demo.cover')")), errors.join('\n'));

  const absent = fullScene();
  absent.nodes[1].children = [];
  absent.nodes[2] = { name: 'demo.pad', mesh: 1, extras: { id: 'demo.pad', kind: 'part', label: 'Pad' } };
  absent.nodes[3] = { name: 'demo.pad2', mesh: 1, extras: { id: 'demo.pad2', kind: 'part', label: 'Pad' } };
  const gone = checkModel(absent, asset, groups, new Set(), tree()).errors;
  assert.ok(gone.some((error) => error.includes("fastener group 'demo.cover.bolt' has a count of 2 in the spec but is not modelled")), gone.join('\n'));

  const uncounted = new Map([...groups, ['demo.cover.clip', { qty: null }]]);
  assert.equal(checkModel(fullScene(), asset, uncounted, new Set(), tree()).stats.uncountedGroups, 1);
});

test('a wire node must name the wire its part-tree line names', () => {
  const wrong = fullScene();
  wrong.nodes[4].extras.wire = 'w.other';
  const errors = checkModel(wrong, asset, groups, new Set(), tree()).errors;
  assert.ok(errors.some((error) => error.includes("names wire 'w.other', which is not in the spec's wire table")), errors.join('\n'));
  assert.ok(errors.some((error) => error.includes("wire is 'w.other', the part tree says 'w.lead'")), errors.join('\n'));

  const untagged = fullScene();
  delete untagged.nodes[4].extras.wire;
  assert.ok(checkModel(untagged, asset, groups, new Set(), tree()).errors.some((error) => error.includes("wire is 'none', the part tree says 'w.lead'")));

  const onPart = fullScene();
  onPart.nodes[1].extras.wire = 'w.lead';
  assert.ok(checkModel(onPart, asset, groups, new Set(), tree()).errors.some((error) => error.includes('only a wire can name a wire-table row')));
});
