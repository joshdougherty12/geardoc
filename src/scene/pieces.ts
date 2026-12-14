// Helpers the vehicles' rigs (src/scene/rigs) share: splitting meshes, and parts that bend, glow or run in a loop.

import { Box3, BufferGeometry, type Material, Matrix4, Mesh, MeshBasicMaterial, type Object3D, Quaternion, SphereGeometry, Vector3 } from 'three';
import { loopAround } from '../sim/loop';
import { type Controls, type DriveState, type EngineGeometry, engineFiring, flash } from '../sim/powertrain';

export const IN = 0.0254;
export const X = new Vector3(1, 0, 0);
export const Y = new Vector3(0, 1, 0);
export const Z = new Vector3(0, 0, 1);
export const ORIGIN = new Vector3();

/** Something that moves in a way a turn and a slide cannot describe. */
export interface Extra {
  update(s: DriveState, controls: Controls): void;
  reset(): void;
}

/** An untagged piece: a material's own mesh under a tagged node. */
export function pieceOf(object: Object3D, material: string): Mesh | undefined {
  return object.children.find(
    (child): child is Mesh => child instanceof Mesh && typeof child.userData.id !== 'string' && (child.material as Material).name === material,
  );
}

/**
 * Splits off the triangles of a mesh whose three corners pass `take` (by vertex number) into a new
 * untagged mesh that can move on its own. Done once per model; the piece is found by its name after that.
 */
function splitVertices(mesh: Mesh, take: (vertex: number) => boolean, name: string): Mesh | undefined {
  const parent = mesh.userData.id ? mesh : mesh.parent;
  const done = parent?.children.find((child) => child.name === name);
  if (done instanceof Mesh) return done;
  const geometry = mesh.geometry;
  const position = geometry.getAttribute('position');
  const count = geometry.index ? geometry.index.count : position.count;
  const at = (i: number) => (geometry.index ? geometry.index.getX(i) : i);
  const kept: number[] = [];
  const taken: number[] = [];
  for (let i = 0; i < count; i += 3) {
    const corners = [at(i), at(i + 1), at(i + 2)];
    (corners.every(take) ? taken : kept).push(...corners);
  }
  if (!parent || taken.length === 0 || kept.length === 0) return undefined;
  const make = (indices: number[]) => {
    const part = new BufferGeometry();
    for (const [key, attribute] of Object.entries(geometry.attributes)) part.setAttribute(key, attribute);
    part.setIndex(indices);
    return part;
  };
  mesh.geometry = make(kept);
  const piece = new Mesh(make(taken), mesh.material);
  piece.name = name;
  if (parent !== mesh) {
    piece.position.copy(mesh.position);
    piece.quaternion.copy(mesh.quaternion);
    piece.scale.copy(mesh.scale);
  }
  piece.castShadow = mesh.castShadow;
  piece.receiveShadow = mesh.receiveShadow;
  parent.add(piece);
  return piece;
}

/** Splits by where the corners are, in the mesh's own frame. */
export function split(mesh: Mesh, take: (x: number, y: number, z: number) => boolean, name: string): Mesh | undefined {
  const position = mesh.geometry.getAttribute('position');
  return splitVertices(mesh, (v) => take(position.getX(v), position.getY(v), position.getZ(v)), name);
}

/** Splits off whole connected solids, by the middle of each one's box in the mesh's own frame. */
export function splitSolids(mesh: Mesh, take: (middle: Vector3) => boolean, name: string): Mesh | undefined {
  const { index } = mesh.geometry;
  const position = mesh.geometry.getAttribute('position');
  const count = index ? index.count : position.count;
  // Vertices at the same place are the same corner, whatever their normals.
  const corner = new Map<string, number>();
  const root: number[] = [];
  const find = (i: number): number => {
    let r = i;
    while (root[r] !== r) r = root[r] = root[root[r] ?? r] ?? r;
    return r;
  };
  const cornerOf: number[] = [];
  for (let v = 0; v < position.count; v++) {
    const key = [position.getX(v), position.getY(v), position.getZ(v)].map((c) => Math.round(c * 1e5)).join();
    let id = corner.get(key);
    if (id === undefined) {
      id = corner.size;
      corner.set(key, id);
      root.push(id);
    }
    cornerOf.push(id);
  }
  const at = (i: number) => cornerOf[index ? index.getX(i) : i] ?? 0;
  for (let i = 0; i < count; i += 3) {
    root[find(at(i))] = find(at(i + 1));
    root[find(at(i + 1))] = find(at(i + 2));
  }
  const boxes = new Map<number, Box3>();
  const p = new Vector3();
  for (let v = 0; v < position.count; v++) {
    const solid = find(cornerOf[v] ?? 0);
    let box = boxes.get(solid);
    if (!box) boxes.set(solid, (box = new Box3()));
    box.expandByPoint(p.fromBufferAttribute(position, v));
  }
  const taken = new Set([...boxes].filter(([, box]) => take(box.getCenter(new Vector3()))).map(([solid]) => solid));
  return splitVertices(mesh, (v) => taken.has(find(cornerOf[v] ?? 0)), name);
}

/** Height of a node's own drawing above its origin, along its own Y. */
export function localTop(object: Object3D): number {
  let top = 0;
  const meshes = object instanceof Mesh ? [object] : object.children.filter((child): child is Mesh => child instanceof Mesh);
  for (const mesh of meshes) {
    mesh.geometry.computeBoundingBox();
    const box = mesh.geometry.boundingBox;
    if (box) top = Math.max(top, box.max.y + (mesh === object ? 0 : mesh.position.y));
  }
  return top;
}

/**
 * A glow in each combustion chamber (metres, asset frame) at the start of its power stroke, with the engine running.
 * Hung under the pistons' assembly node, so it hides with it; it cannot be picked.
 */
export function flashes(parent: Object3D, toAsset: Matrix4, engine: EngineGeometry, size: { radius: number; height: number }, chamberAt: (n: number) => Vector3 | undefined): Extra {
  const toParent = new Matrix4().multiplyMatrices(toAsset, parent.matrixWorld).invert();
  const shape = new SphereGeometry(1, 20, 12);
  const glows: { mesh: Mesh; material: MeshBasicMaterial; n: number }[] = [];
  for (const n of engine.firingOrder) {
    const at = chamberAt(n);
    if (!at) continue;
    const material = new MeshBasicMaterial({ color: '#ff7a1a', transparent: true, opacity: 0, depthWrite: false, toneMapped: false });
    const mesh = new Mesh(shape, material);
    mesh.name = `power-stroke flash ${n}`;
    mesh.position.copy(at).applyMatrix4(toParent);
    mesh.quaternion.setFromAxisAngle(Z, -engine.bank(n));
    mesh.scale.set(size.radius, size.height, size.radius);
    mesh.visible = false;
    mesh.raycast = () => {};
    mesh.renderOrder = 2;
    parent.add(mesh);
    glows.push({ mesh, material, n });
  }
  return {
    update(s, controls) {
      for (const glow of glows) {
        const f = engineFiring(s, controls) && !controls.paused ? flash(engine, glow.n, s.crank) : 0;
        glow.mesh.visible = f > 0.01;
        glow.material.opacity = 0.9 * f;
      }
    },
    reset() {
      for (const glow of glows) glow.mesh.visible = false;
    },
  };
}

/**
 * A hose between a fixed point and one that turns: each vertex goes part of the way, by `share` of
 * its place across the vehicle (0 and below stays, 1 and above goes all the way).
 */
export function bend(object: Object3D, toAsset: Matrix4, pivot: Vector3, turn: (s: DriveState, q: Quaternion) => void, share: (x: number) => number): Extra {
  const meshes: { mesh: Mesh; rest: Float32Array; weight: Float32Array; toLocal: Matrix4 }[] = [];
  for (const mesh of object instanceof Mesh ? [object] : object.children.filter((child): child is Mesh => child instanceof Mesh && typeof child.userData.id !== 'string')) {
    const fromLocal = new Matrix4().multiplyMatrices(toAsset, mesh.matrixWorld);
    const position = mesh.geometry.getAttribute('position');
    const rest = new Float32Array(position.count * 3);
    const weight = new Float32Array(position.count);
    const p = new Vector3();
    for (let i = 0; i < position.count; i++) {
      p.fromBufferAttribute(position, i).applyMatrix4(fromLocal);
      p.toArray(rest, i * 3);
      const t = Math.min(Math.max(share(p.x), 0), 1);
      weight[i] = t * t * (3 - 2 * t);
    }
    meshes.push({ mesh, rest, weight, toLocal: fromLocal.invert() });
  }
  const q = new Quaternion();
  const last = new Quaternion();
  const p = new Vector3();
  const moved = new Vector3();
  const pose = () => {
    for (const { mesh, rest, weight, toLocal } of meshes) {
      const position = mesh.geometry.getAttribute('position');
      for (let i = 0; i < position.count; i++) {
        p.fromArray(rest, i * 3);
        moved.copy(p).sub(pivot).applyQuaternion(q).add(pivot);
        p.lerp(moved, weight[i] ?? 0).applyMatrix4(toLocal);
        position.setXYZ(i, p.x, p.y, p.z);
      }
      position.needsUpdate = true;
    }
    last.copy(q);
  };
  return {
    update(s) {
      turn(s, q);
      if (!q.equals(last)) pose();
    },
    reset() {
      q.identity();
      if (!q.equals(last)) pose();
    },
  };
}

/**
 * A chain travelling round two sprockets. It is one mesh, so its vertices are moved along the loop:
 * each keeps its distance from the pitch line and its place across the chain. `turn` is the first
 * sprocket's angle about +Z.
 */
export function chain(mesh: Mesh, toAsset: Matrix4, firstAsset: Vector3, secondAsset: Vector3, turn: (s: DriveState) => number): Extra {
  const toLocal = new Matrix4().multiplyMatrices(toAsset, mesh.matrixWorld).invert();
  const a = firstAsset.clone().applyMatrix4(toLocal);
  const d = secondAsset.clone().applyMatrix4(toLocal).sub(a).setZ(0);
  const distance = d.length();
  d.normalize();
  const position = mesh.geometry.getAttribute('position');
  const normal = mesh.geometry.getAttribute('normal');
  const count = position.count;
  const rest = new Float32Array(count * 3);
  const restNormal = normal ? new Float32Array(count * 3) : null;
  for (let i = 0; i < count; i++) {
    rest.set([position.getX(i), position.getY(i), position.getZ(i)], i * 3);
    if (normal && restNormal) restNormal.set([normal.getX(i), normal.getY(i), normal.getZ(i)], i * 3);
  }
  const get = (array: Float32Array, k: number) => array[k] ?? 0;
  const local = (i: number): [number, number] => {
    const px = get(rest, i * 3) - a.x;
    const py = get(rest, i * 3 + 1) - a.y;
    return [px * d.x + py * d.y, py * d.x - px * d.y];
  };
  // Pitch radii: midway through the band where it wraps each sprocket, on the side away from the other.
  const wrap = (centre: number, way: 1 | -1) => {
    let inner = Infinity;
    let outer = 0;
    for (let i = 0; i < count; i++) {
      const [u, w] = local(i);
      if ((u - centre) * way <= Math.abs(w)) continue;
      const r = Math.hypot(u - centre, w);
      inner = Math.min(inner, r);
      outer = Math.max(outer, r);
    }
    return (inner + outer) / 2;
  };
  const radius = wrap(0, -1);
  const loop = loopAround(distance, radius, wrap(distance, 1));
  const along = new Float32Array(count);
  const out = new Float32Array(count);
  const heading = new Float32Array(count);
  for (let i = 0; i < count; i++) {
    const place = loop.to(...local(i));
    along[i] = place.along;
    out[i] = place.out;
    heading[i] = place.heading;
  }
  const to = { u: 0, w: 0, heading: 0 };
  const place = (travel: number) => {
    for (let i = 0; i < count; i++) {
      loop.at(get(along, i) + travel, get(out, i), to);
      position.setXYZ(i, a.x + to.u * d.x - to.w * d.y, a.y + to.u * d.y + to.w * d.x, get(rest, i * 3 + 2));
      if (normal && restNormal) {
        const turned = to.heading - get(heading, i);
        const c = Math.cos(turned);
        const sn = Math.sin(turned);
        const nx = get(restNormal, i * 3);
        const ny = get(restNormal, i * 3 + 1);
        normal.setXYZ(i, nx * c - ny * sn, nx * sn + ny * c, get(restNormal, i * 3 + 2));
      }
    }
    position.needsUpdate = true;
    if (normal) normal.needsUpdate = true;
  };
  let last = 0;
  return {
    update(s) {
      const travel = radius * turn(s);
      if (travel === last) return;
      last = travel;
      place(travel);
    },
    reset() {
      if (last === 0) return;
      last = 0;
      place(0);
    },
  };
}
