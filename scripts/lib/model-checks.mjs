// Checks one GLB scene graph against the spec. Pure function so it can be unit-tested.
import { countTriangles, parentMap } from './glb.mjs';
import { ID_PATTERN } from './spec-parser.mjs';

const KINDS = new Set(['assembly', 'part', 'gasket', 'fastener', 'unit', 'wire', 'connector', 'hose']);

/**
 * The nodes one asset must contain, worked out from the spec's part tree: every
 * line that belongs to the asset, with `xN` lines expanded to `.1` ... `.N`.
 *
 * @param {object[]} partTree  `partTree` from the generated spec
 * @param {string} assetName
 * @returns {Map<string, {label: string, kind: string, parent: string|null, wire?: string}>}
 */
export function expectedNodes(partTree, assetName) {
  const expected = new Map();
  const walk = (node, parent, inherited) => {
    const asset = node.asset ?? inherited;
    const isAssembly = !node.material && !node.kind;
    if (asset === assetName) {
      const kind = isAssembly ? 'assembly' : (node.kind ?? 'part');
      if (node.count) {
        for (let n = 1; n <= node.count; n += 1) {
          expected.set(`${node.id}.${n}`, { label: `${node.label} ${n}`, kind, parent, wire: node.wire });
        }
      } else {
        expected.set(node.id, { label: node.label, kind, parent, wire: node.wire });
      }
    }
    for (const child of node.children ?? []) walk(child, node.id, asset);
  };
  for (const root of partTree) walk(root, null, undefined);
  return expected;
}

/**
 * @param {object} gltf    parsed glTF JSON
 * @param {object} asset   entry from spec/assets.json
 * @param {Map<string, {qty: number|null}>} groups  fastener groups by id
 * @param {Set<string>} [threadedIds]  ids of the parts the spec lists as threaded
 * @param {{nodes: Map<string, object>, wires: Set<string>}|null} [tree]  what the part tree
 *   says the asset holds (see `expectedNodes`) and the ids in the wire table. When given,
 *   the model must match the tree node for node.
 * @returns {{errors: string[], stats: object}}
 */
export function checkModel(gltf, asset, groups, threadedIds = new Set(), tree = null) {
  const errors = [];
  const nodes = gltf.nodes ?? [];
  const parents = parentMap(gltf);
  const byId = new Map();
  const members = new Map();
  let threadedParts = 0;
  let wireNodes = 0;
  const idOf = (index) => nodes[index]?.extras?.id;

  nodes.forEach((node, index) => {
    const extras = node.extras;
    if (!extras || extras.id === undefined) {
      errors.push(`node '${node.name}' has no id in its extras`);
      return;
    }
    const { id, kind } = extras;
    if (!ID_PATTERN.test(id)) errors.push(`'${id}': bad id format`);
    if (node.name !== id) errors.push(`node name '${node.name}' differs from its id '${id}'`);
    if (byId.has(id)) errors.push(`duplicate node id '${id}'`);
    byId.set(id, index);
    if (!KINDS.has(kind)) errors.push(`'${id}': unknown kind '${kind}'`);
    if (!extras.label) errors.push(`'${id}': missing label`);
    if (kind === 'assembly' && node.mesh !== undefined) errors.push(`'${id}': assemblies must not carry a mesh`);
    if (kind !== 'assembly' && node.mesh === undefined) errors.push(`'${id}': ${kind} has no mesh`);

    const parentId = parents.has(index) ? idOf(parents.get(index)) : null;

    if (kind === 'fastener') {
      if (!extras.group || !Number.isInteger(extras.seq)) {
        errors.push(`'${id}': fasteners need group and integer seq`);
      } else {
        if (!members.has(extras.group)) members.set(extras.group, []);
        members.get(extras.group).push(extras.seq);
        const expectedId = `${extras.group}.${String(extras.seq).padStart(2, '0')}`;
        if (id !== expectedId) errors.push(`'${id}': expected id '${expectedId}' for seq ${extras.seq} of ${extras.group}`);
        const retained = extras.group.slice(0, extras.group.lastIndexOf('.'));
        if (tree && parentId !== retained) {
          errors.push(`'${id}': a fastener hangs under the part its group retains ('${retained}'), not '${parentId}'`);
        }
      }
    } else if (extras.group !== undefined) {
      errors.push(`'${id}': only fasteners carry a group`);
    }

    if (extras.threaded !== undefined) {
      if (extras.threaded !== true) errors.push(`'${id}': threaded must be true or absent`);
      if (kind === 'fastener' || kind === 'assembly') errors.push(`'${id}': a ${kind} cannot be tagged threaded`);
      if (!threadedIds.has(id)) errors.push(`'${id}': tagged threaded but the spec has no Part ID row for it`);
      threadedParts += 1;
    } else if (threadedIds.has(id)) {
      errors.push(`'${id}': the spec lists it as a threaded part but the model does not tag it`);
    }

    if (extras.wire !== undefined) {
      wireNodes += 1;
      if (kind !== 'wire') errors.push(`'${id}': only a wire can name a wire-table row`);
      if (tree && !tree.wires.has(extras.wire)) errors.push(`'${id}': names wire '${extras.wire}', which is not in the spec's wire table`);
    }

    if (tree && kind !== 'fastener') {
      const want = tree.nodes.get(id);
      if (!want) {
        errors.push(`'${id}': not a line of this asset's part tree`);
      } else {
        if (kind !== want.kind) errors.push(`'${id}': kind is '${kind}', the part tree says '${want.kind}'`);
        if (extras.label !== want.label) errors.push(`'${id}': label is '${extras.label}', the part tree says '${want.label}'`);
        // A root of one model may sit under a part another model draws: the app hangs it there.
        const hung = parentId === null && asset.roots.includes(id);
        if (parentId !== want.parent && !hung) errors.push(`'${id}': parent is '${parentId}', the part tree says '${want.parent}'`);
        if ((extras.wire ?? null) !== (want.wire ?? null)) {
          errors.push(`'${id}': wire is '${extras.wire ?? 'none'}', the part tree says '${want.wire ?? 'none'}'`);
        }
      }
    }

    if (!parents.has(index)) {
      if (kind !== 'assembly') errors.push(`'${id}': top-level nodes must be assemblies`);
      if (!asset.roots.includes(id)) errors.push(`'${id}': root is not listed in assets.json roots [${asset.roots.join(', ')}]`);
    }
  });

  for (const [groupId, seqs] of members) {
    const group = groups.get(groupId);
    if (!group) {
      errors.push(`fastener group '${groupId}' is modelled but not in the spec`);
      continue;
    }
    if (group.qty === null) {
      errors.push(`fastener group '${groupId}' is modelled but its quantity is unverified in the spec`);
      continue;
    }
    const sorted = [...seqs].sort((a, b) => a - b);
    const complete = sorted.length === group.qty && sorted.every((value, index) => value === index + 1);
    if (!complete) {
      errors.push(`fastener group '${groupId}': spec says ${group.qty}, model has ${seqs.length} (positions ${sorted.join(',')})`);
    }
  }

  let uncountedGroups = 0;
  if (tree) {
    const missing = [...tree.nodes.keys()].filter((id) => !byId.has(id));
    if (missing.length > 0) {
      errors.push(`${missing.length} part-tree lines are not in the model: ${missing.slice(0, 12).join(', ')}${missing.length > 12 ? ', ...' : ''}`);
    }
    // Every counted group whose part belongs to this asset has to be there; uncounted ones must not be.
    for (const [groupId, group] of groups) {
      const retained = groupId.slice(0, groupId.lastIndexOf('.'));
      if (!tree.nodes.has(retained)) continue;
      if (group.qty === null) uncountedGroups += 1;
      else if (!members.has(groupId)) errors.push(`fastener group '${groupId}' has a count of ${group.qty} in the spec but is not modelled`);
    }
  }

  const draco = (gltf.extensionsUsed ?? []).includes('KHR_draco_mesh_compression');
  if (!draco) errors.push('KHR_draco_mesh_compression is not used');
  if ((gltf.images ?? []).length > 0) errors.push('asset embeds image textures; the style guide is flat PBR colours only');

  const meshNodes = nodes.filter((node) => node.mesh !== undefined).length;
  return {
    errors,
    stats: {
      nodes: nodes.length,
      meshNodes,
      meshes: (gltf.meshes ?? []).length,
      materials: (gltf.materials ?? []).length,
      triangles: countTriangles(gltf),
      fastenerGroups: members.size,
      fasteners: [...members.values()].reduce((sum, seqs) => sum + seqs.length, 0),
      uncountedGroups,
      threadedParts,
      wireNodes,
      draco,
    },
  };
}
