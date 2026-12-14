import { Matrix4, type Object3D, Quaternion, Vector3 } from 'three';
import type { Controls, DriveState } from '../sim/powertrain';
import { vehicle } from '../spec';
import { type Extra } from './pieces';

/**
 * Puts the live simulation's state onto the models: which node turns about which axis, which
 * slides, which compresses. Each vehicle has a rig (./rigs) that says so. Motion is applied as a
 * change from the pose the models are drawn in.
 *
 * Axes and pivots are given in the asset's own frame (glTF: +X the vehicle's left, +Y up, +Z
 * forward, metres) and turned into each node's parent frame once.
 */

interface Target {
  object: Object3D;
  /** A tagged node: its position also carries explode and lift offsets, so the layer places it. Null for an untagged piece. */
  id: string | null;
  p0: Vector3;
  q0: Quaternion;
  s0: Vector3;
  /** Asset frame to the object's parent frame. */
  toParent: Matrix4;
  toParentQ: Quaternion;
}

type Turn = (s: DriveState, out: Quaternion) => void;

export interface Driver {
  target: Target;
  /** Pivot of the turn, asset frame. */
  pivot?: Vector3;
  /** The turn, asset frame. */
  turn?: Turn;
  /** Translation, asset frame, metres. */
  offset?: (s: DriveState, out: Vector3) => void;
  /** Stretch along the object's own Y. */
  scaleY?: (s: DriveState) => number;
  /** A piece hung under a tagged node that moves too: that node, so its own movement is taken back out. */
  under?: string;
}

export interface Motion {
  /** Movement of each tagged node from its rest position, in its parent's frame; the layer adds it when placing the node. */
  offsets: Map<string, Vector3>;
  /** Poses every moving part for this state; returns the tagged nodes whose position changed. */
  apply(s: DriveState, controls: Controls): string[];
  /** Back to the drawn pose. */
  reset(): void;
}

type NodeLike = { object: Object3D };

/** What a rig is given to say how a group of models moves. */
export interface RigTools {
  models: readonly string[];
  nodes: ReadonlyMap<string, NodeLike>;
  /** World to the asset's frame. */
  toAsset: Matrix4;
  /** Where a node is, asset frame. */
  at: (id: string) => Vector3 | undefined;
  /** Moves a tagged node. */
  add: (id: string, driver: Omit<Driver, 'target'>) => void;
  /** Moves an untagged piece. */
  addPiece: (object: Object3D | undefined, driver: Omit<Driver, 'target'>) => void;
  /** Turns nodes about an axis through a point, or through each one's own origin. */
  spin: (ids: readonly string[], axis: Vector3, pivot: Vector3 | 'self', angle: (s: DriveState) => number, offset?: Driver['offset']) => void;
  /** Slides nodes along a direction, by so many metres. */
  slide: (ids: readonly string[], direction: Vector3, travel: (s: DriveState) => number) => void;
  extra: (each: Extra) => void;
}

export interface Rig {
  /** Splits off what the models draw as one with a part that does not move. Runs before the models are indexed. */
  prepare(models: readonly string[], find: (id: string) => Object3D | undefined): void;
  drive(tools: RigTools): void;
}

// A rig reads its vehicle's dimensions as it loads, so only the one in use is loaded.
const rigs: Record<string, () => Promise<Rig>> = {
  '1986_ford_f150_4wd': () => import('./rigs/f150').then((module) => module.f150Rig),
  '1969_ford_mustang_gt': () => import('./rigs/mustang').then((module) => module.mustangRig),
};
const rig = await rigs[vehicle.id]?.();

/** Pieces the models draw as one with a part that does not move: split before the layer indexes the model. */
export function prepareMotion(models: readonly string[], scene: Object3D) {
  // The loader strips dots from node names, so parts are found by their tagged id.
  rig?.prepare(models, (id) => findById(scene, id));
}

function findById(scene: Object3D, id: string): Object3D | undefined {
  let found: Object3D | undefined;
  scene.traverse((object) => {
    if (!found && object.userData.id === id) found = object;
  });
  return found;
}

export function buildMotion(models: readonly string[], scene: Object3D, nodes: ReadonlyMap<string, NodeLike>): Motion | null {
  scene.updateMatrixWorld(true);
  const toAsset = scene.matrixWorld.clone().invert();
  const drivers: Driver[] = [];
  const extras: Extra[] = [];

  const target = (object: Object3D, id: string | null): Target => {
    const parentToAsset = new Matrix4().multiplyMatrices(toAsset, object.parent?.matrixWorld ?? new Matrix4());
    const toParent = parentToAsset.clone().invert();
    const toParentQ = new Quaternion().setFromRotationMatrix(new Matrix4().extractRotation(toParent));
    return { object, id, p0: object.position.clone(), q0: object.quaternion.clone(), s0: object.scale.clone(), toParent, toParentQ };
  };
  /** Where a node is, asset frame. */
  const at = (id: string) => {
    const node = nodes.get(id);
    return node ? new Vector3().setFromMatrixPosition(new Matrix4().multiplyMatrices(toAsset, node.object.matrixWorld)) : undefined;
  };
  const add: RigTools['add'] = (id, driver) => {
    const node = nodes.get(id);
    if (node) drivers.push({ target: target(node.object, id), ...driver });
  };
  const addPiece: RigTools['addPiece'] = (object, driver) => {
    if (object) drivers.push({ target: target(object, null), ...driver });
  };
  const spin: RigTools['spin'] = (ids, axis, pivot, angle, offset) => {
    for (const id of ids) {
      const where = pivot === 'self' ? at(id) : pivot;
      if (where) add(id, { pivot: where, turn: (s, q) => q.setFromAxisAngle(axis, angle(s)), offset });
    }
  };
  const slide: RigTools['slide'] = (ids, direction, travel) => {
    for (const id of ids) add(id, { offset: (s, v) => v.copy(direction).multiplyScalar(travel(s)) });
  };

  rig?.drive({ models, nodes, toAsset, at, add, addPiece, spin, slide, extra: (each) => extras.push(each) });

  if (drivers.length === 0 && extras.length === 0) return null;

  const offsets = new Map<string, Vector3>();
  const qa = new Quaternion();
  const qp = new Quaternion();
  const inverse = new Quaternion();
  const move = new Vector3();
  const v = new Vector3();
  const pivots = drivers.map((d) => (d.pivot ? d.pivot.clone().applyMatrix4(d.target.toParent) : null));
  // Pieces under a moving node: that node's turn and pivot, asset frame.
  const carriers = drivers.map((d) => (d.under ? drivers.find((other) => other.target.id === d.under) : undefined));
  const qCarrier = new Quaternion();
  const tCarrier = new Vector3();
  /** Where a driver's turn and offset take the asset's origin. */
  const shiftOf = (d: Driver, s: DriveState, q: Quaternion, out: Vector3) => {
    out.set(0, 0, 0);
    if (d.offset) d.offset(s, out);
    if (d.pivot) out.add(d.pivot).sub(v.copy(d.pivot).applyQuaternion(q));
    return out;
  };

  return {
    offsets,
    apply(s, controls) {
      const changed: string[] = [];
      drivers.forEach((d, i) => {
        const t = d.target;
        const carrier = carriers[i];
        if (carrier) {
          // Movement wanted in the asset's frame, with the carrier's own taken back out, seen from the piece's parent.
          qa.identity();
          d.turn?.(s, qa);
          shiftOf(d, s, qa, move);
          qCarrier.identity();
          carrier.turn?.(s, qCarrier);
          shiftOf(carrier, s, qCarrier, tCarrier);
          qCarrier.invert();
          qa.premultiply(qCarrier);
          move.sub(tCarrier).applyQuaternion(qCarrier);
          inverse.copy(t.toParentQ).invert();
          qp.copy(t.toParentQ).multiply(qa).multiply(inverse);
          t.object.quaternion.copy(qp).multiply(t.q0);
          // x → q x + m in the asset's frame; toParent takes the asset's frame to the parent's.
          v.setFromMatrixPosition(t.toParent);
          t.object.position.copy(t.p0).sub(v).applyQuaternion(qp).add(move.applyQuaternion(t.toParentQ)).add(v);
          return;
        }
        move.set(0, 0, 0);
        if (d.turn) {
          d.turn(s, qa);
          // Asset-frame turn, seen from the parent's frame.
          inverse.copy(t.toParentQ).invert();
          qp.copy(t.toParentQ).multiply(qa).multiply(inverse);
          t.object.quaternion.copy(qp).multiply(t.q0);
          const at = pivots[i];
          if (at) move.copy(t.p0).sub(at).applyQuaternion(qp).add(at).sub(t.p0);
        }
        if (d.offset) {
          d.offset(s, v);
          move.add(v.applyQuaternion(t.toParentQ));
        }
        if (d.scaleY) t.object.scale.set(t.s0.x, t.s0.y * d.scaleY(s), t.s0.z);
        if (t.id) {
          const held = offsets.get(t.id);
          if (held) held.copy(move);
          else offsets.set(t.id, move.clone());
          changed.push(t.id);
        } else {
          t.object.position.copy(t.p0).add(move);
        }
      });
      for (const extra of extras) extra.update(s, controls);
      return changed;
    },
    reset() {
      for (const { target: t } of drivers) {
        t.object.quaternion.copy(t.q0);
        t.object.scale.copy(t.s0);
        if (!t.id) t.object.position.copy(t.p0);
      }
      for (const held of offsets.values()) held.set(0, 0, 0);
      for (const extra of extras) extra.reset();
    },
  };
}
