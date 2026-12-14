// Minimal GLB (binary glTF 2.0) reader: enough to inspect the scene graph.
import { readFileSync } from 'node:fs';

const MAGIC = 0x46546c67; // 'glTF'
const CHUNK_JSON = 0x4e4f534a;
const CHUNK_BIN = 0x004e4942;

export function readGlb(path) {
  const buffer = readFileSync(path);
  if (buffer.length < 20 || buffer.readUInt32LE(0) !== MAGIC) throw new Error(`${path}: not a GLB file`);
  const version = buffer.readUInt32LE(4);
  if (version !== 2) throw new Error(`${path}: unsupported glTF version ${version}`);
  const total = buffer.readUInt32LE(8);
  if (total !== buffer.length) throw new Error(`${path}: header says ${total} bytes, file has ${buffer.length}`);

  let offset = 12;
  let json = null;
  let binByteLength = 0;
  while (offset < buffer.length) {
    const length = buffer.readUInt32LE(offset);
    const type = buffer.readUInt32LE(offset + 4);
    const start = offset + 8;
    if (type === CHUNK_JSON) json = JSON.parse(buffer.subarray(start, start + length).toString('utf8'));
    else if (type === CHUNK_BIN) binByteLength = length;
    offset = start + length;
  }
  if (!json) throw new Error(`${path}: no JSON chunk`);
  return { json, binByteLength, byteLength: buffer.length };
}

/** Triangles actually drawn: every node instance of a mesh counts. */
export function countTriangles(json) {
  const perMesh = (json.meshes ?? []).map((mesh) =>
    mesh.primitives.reduce((sum, primitive) => {
      const mode = primitive.mode ?? 4;
      if (mode !== 4) return sum;
      const accessor =
        primitive.indices !== undefined ? json.accessors[primitive.indices] : json.accessors[primitive.attributes.POSITION];
      return sum + Math.floor(accessor.count / 3);
    }, 0),
  );
  return (json.nodes ?? []).reduce((sum, node) => (node.mesh === undefined ? sum : sum + perMesh[node.mesh]), 0);
}

/** Map of child node index -> parent node index. */
export function parentMap(json) {
  const parents = new Map();
  (json.nodes ?? []).forEach((node, index) => {
    for (const child of node.children ?? []) parents.set(child, index);
  });
  return parents;
}
