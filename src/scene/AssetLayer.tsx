import { useGLTF } from '@react-three/drei';
import { useFrame, useThree } from '@react-three/fiber';
import { useLayoutEffect, useMemo, useRef } from 'react';
import { Box3, Matrix4, Mesh, type Object3D, Quaternion, Vector3 } from 'three';
import { specIndex } from '../spec';
import { ancestors, within } from '../sim/model';
import type { NodeExtras } from '../spec/types';
import type { Look } from './look';
import { GHOST, GHOST_NEXT, GHOST_TARGET, GROUP, HIDDEN, liveOf, type MeshLook, meshLook, NEXT, originals, SELECTED, TARGET } from './materials';
import { buildMotion, type Motion, prepareMotion } from './motion';
import { useSim } from '../state/store';
import { registry, registryChanged } from './registry';
import { isActive, sample, usePowertrain } from '../state/powertrain';

export const DRACO_PATH = `${import.meta.env.BASE_URL}draco/`;
export const modelUrl = (name: string) => `${import.meta.env.BASE_URL}models/${name}.glb`;

const LIFT_MS = 650;

export interface Placement {
  position: [number, number, number];
  rotationX: number;
}

interface NodeInfo {
  id: string;
  object: Object3D;
  extras: NodeExtras;
  /** The nearest tagged node above, or null for a root. */
  parentId: string | null;
  meshes: Mesh[];
  rest: Vector3;
  /** Box of the node and everything under it, in the asset's own frame. */
  box: Box3;
  centre: Vector3;
  /** Turns an asset-frame direction into the parent's frame. */
  toParent: Quaternion;
  /** Which way and how far the part moves as it comes off, in the parent's frame. */
  lift: Vector3;
}

interface LayerIndex {
  nodes: Map<string, NodeInfo>;
  box: Box3;
  /** The live simulation's moving parts in this model, if it has any. */
  motion: Motion | null;
}

function extrasOf(object: Object3D): NodeExtras | undefined {
  return typeof object.userData.id === 'string' ? (object.userData as NodeExtras) : undefined;
}

/**
 * The meshes that draw a tagged node. A part with one material is a mesh itself; the loader
 * turns a part with several materials into a group of untagged meshes, one per material.
 */
function ownMeshes(object: Object3D): Mesh[] {
  const pieces = object.children.filter((child): child is Mesh => child instanceof Mesh && !extrasOf(child));
  // A one-material part is a mesh itself; pieces split off it to move on their own hang under it.
  return object instanceof Mesh ? [object, ...pieces] : pieces;
}

/** Out through the nearest side of the model's box, leaning toward straight up. */
function wayOut(middle: Vector3, centre: Vector3, half: Vector3): Vector3 {
  const x = (middle.x - centre.x) / (half.x || 1);
  const y = ((middle.y - centre.y) / (half.y || 1)) * 1.25;
  const z = (middle.z - centre.z) / (half.z || 1);
  const largest = Math.max(Math.abs(x), Math.abs(y), Math.abs(z));
  if (largest < 0.3 || largest === Math.abs(y)) return new Vector3(0, largest >= 0.3 && y < 0 ? -1 : 1, 0);
  return largest === Math.abs(x) ? new Vector3(Math.sign(x), 0, 0) : new Vector3(0, 0, Math.sign(z));
}

/**
 * One scene out of a group's model files, which are all drawn in the first one's frame. A file
 * whose root belongs under a part of another (the carburetor under the engine) is hung there, so
 * it lifts, explodes and hides with it. The files come from the loader's cache: joined once.
 */
function joinModels(scenes: readonly Object3D[]): Object3D {
  const [scene, ...others] = scenes;
  if (!scene) throw new Error('a model group needs a model');
  const byId = new Map<string, Object3D>();
  const note = (root: Object3D) =>
    root.traverse((object) => {
      if (typeof object.userData.id === 'string') byId.set(object.userData.id, object);
    });
  scene.updateMatrixWorld(true);
  note(scene);
  for (const other of others) {
    for (const root of [...other.children]) {
      const above = ancestors(specIndex, String(root.userData.id ?? '')).find((id) => byId.has(id));
      root.updateMatrixWorld(true);
      ((above ? byId.get(above) : undefined) ?? scene).attach(root);
      note(root);
    }
  }
  return scene;
}

const indexCache = new WeakMap<Object3D, LayerIndex>();

/** Rest positions, boxes and lift directions of every tagged node, in the asset's own frame. Built once per model. */
function indexScene(scene: Object3D, models: readonly string[]): LayerIndex {
  const cached = indexCache.get(scene);
  if (cached) return cached;
  prepareMotion(models, scene);
  scene.updateMatrixWorld(true);
  const toAsset = scene.matrixWorld.clone().invert();
  const relative = new Matrix4();
  const nodes = new Map<string, NodeInfo>();
  const whole = new Box3();
  const piece = new Box3();
  const turn = new Quaternion();
  const scale = new Vector3();
  const spot = new Vector3();

  const visit = (object: Object3D, parentId: string | null) => {
    const extras = extrasOf(object);
    let here = parentId;
    if (extras) {
      object.parent?.matrixWorld && relative.multiplyMatrices(toAsset, object.parent.matrixWorld).decompose(spot, turn, scale);
      nodes.set(extras.id, {
        id: extras.id,
        object,
        extras,
        parentId,
        meshes: ownMeshes(object),
        rest: object.position.clone(),
        box: new Box3(),
        centre: new Vector3(),
        toParent: turn.clone().invert(),
        lift: new Vector3(),
      });
      here = extras.id;
    }
    if (object instanceof Mesh) {
      if (!originals.has(object)) originals.set(object, object.material);
      object.geometry.computeBoundingBox();
      if (object.geometry.boundingBox) {
        piece.copy(object.geometry.boundingBox).applyMatrix4(relative.multiplyMatrices(toAsset, object.matrixWorld));
        whole.union(piece);
        for (let id: string | null = here; id; id = nodes.get(id)?.parentId ?? null) nodes.get(id)?.box.union(piece);
      }
    }
    for (const child of object.children) visit(child, here);
  };
  visit(scene, null);

  const centre = whole.getCenter(new Vector3());
  const half = whole.getSize(new Vector3()).multiplyScalar(0.5);
  for (const info of nodes.values()) {
    if (info.box.isEmpty()) continue;
    info.box.getCenter(info.centre);
    const size = info.box.getSize(new Vector3());
    // Parts move clear by a distance that scales with their size before they hide.
    info.lift.copy(wayOut(info.centre, centre, half)).multiplyScalar(Math.max(size.x, size.y, size.z) * 0.6 + 0.02).applyQuaternion(info.toParent);
  }
  const index = { nodes, box: whole, motion: buildMotion(models, scene, nodes) };
  indexCache.set(scene, index);
  return index;
}

/** Spread the children of each root away from its middle, and their children (at half) away from theirs. */
function explodeOffsets(index: LayerIndex, roots: string[], amount: number): Map<string, Vector3> {
  const offsets = new Map<string, Vector3>();
  if (amount <= 0) return offsets;
  const spread = (rootId: string, factor: number, depth: number) => {
    const root = index.nodes.get(rootId);
    if (!root || root.box.isEmpty()) return;
    const reach = Math.max(...root.box.getSize(new Vector3()).toArray()) * factor * amount;
    for (const info of index.nodes.values()) {
      if (info.parentId !== rootId || info.box.isEmpty()) continue;
      const direction = info.centre.clone().sub(root.centre);
      if (direction.lengthSq() < 1e-8) direction.set(0, 1, 0);
      offsets.set(info.id, direction.normalize().multiplyScalar(reach).applyQuaternion(info.toParent));
      if (depth > 0) spread(info.id, factor * 0.6, depth - 1);
    }
  };
  for (const root of roots) spread(root, 0.55, 1);
  return offsets;
}

interface LayerProps {
  /** The model files that make it up. */
  models: readonly string[];
  placement?: Placement;
  /** On the workbench: the part id isolated there. */
  bench?: string;
  look: Look;
}

/** One placed group of models, in the truck or alone on the workbench, drawn the way the current state says. */
export function AssetLayer({ models, placement, bench, look }: LayerProps) {
  const files = useGLTF(models.map(modelUrl), DRACO_PATH);
  const scene = useMemo(() => joinModels(files.map((file) => file.scene)), [files]);
  const invalidate = useThree((state) => state.invalidate);
  const index = useMemo(() => indexScene(scene, models), [scene, models]);

  // Bench membership is fixed per bench; worked out once.
  const benchView = useMemo(() => {
    if (!bench) return null;
    const inside = new Set<string>();
    const above = new Set(ancestors(specIndex, bench));
    for (const id of index.nodes.keys()) if (within(specIndex, id, bench)) inside.add(id);
    return { inside, above };
  }, [bench, index]);

  const animating = useRef(new Map<string, number>());
  const seen = useRef<ReadonlySet<string> | null>(null);
  const offsets = useRef(new Map<string, Vector3>());
  const posed = useRef<unknown>(null);

  const place = (info: NodeInfo, t = 0) => {
    info.object.position.copy(info.rest);
    const offset = offsets.current.get(info.id);
    if (offset) info.object.position.add(offset);
    const moved = index.motion?.offsets.get(info.id);
    if (moved) info.object.position.add(moved);
    if (t > 0) info.object.position.addScaledVector(info.lift, t);
  };

  const paint = useRef<() => void>(() => {});
  paint.current = () => {
    const shielded = (id: string) => !!benchView && (id === bench || benchView.above.has(id));
    const solidUnder = new Map<string, boolean>();
    const selectedUnder = new Map<string, boolean>();
    const targetUnder = new Map<string, boolean>();
    const ghostUnder = new Map<string, boolean>();
    for (const info of index.nodes.values()) {
      const { id } = info;
      const parent = info.parentId;
      const inherit = (map: Map<string, boolean>, own: boolean) => {
        const value = own || (parent ? (map.get(parent) ?? false) : false);
        map.set(id, value);
        return value;
      };
      const solid = inherit(solidUnder, !look.solid || look.solid.has(id));
      const underSelected = inherit(selectedUnder, id === look.selected);
      const underTarget = inherit(targetUnder, look.targets.has(id));
      const underGhost = inherit(ghostUnder, look.ghosts.has(id));

      let visible = true;
      let ownHidden = false;
      if (benchView) {
        if (benchView.above.has(id)) ownHidden = true;
        else if (!benchView.inside.has(id)) visible = false;
      }
      const off = look.removed.has(id) && !shielded(id);
      if (off && !look.ghosts.has(id) && !animating.current.has(id)) visible = false;
      info.object.visible = visible;

      let material = null;
      let state: MeshLook = 'normal';
      if (ownHidden) {
        material = HIDDEN;
        state = 'hidden';
      } else if (underGhost) {
        material = id === look.next ? GHOST_NEXT : GHOST_TARGET;
        state = 'ghost-target';
      } else if (id === look.selected) material = SELECTED;
      else if (id === look.next) material = NEXT;
      else if (look.group.has(id)) material = GROUP;
      else if (underSelected) material = SELECTED;
      else if (underTarget) material = TARGET;
      else if (!solid) {
        material = GHOST;
        state = 'ghost';
      }
      for (const mesh of info.meshes) {
        const original = originals.get(mesh) ?? mesh.material;
        mesh.material = material ?? (look.live.has(id) && !Array.isArray(original) ? liveOf(original) : original);
        meshLook.set(mesh, state);
      }
    }
    invalidate();
  };

  // Register the nodes so the camera and labels can find them.
  useLayoutEffect(() => {
    for (const [id, info] of index.nodes) registry.set(id, info.object);
    registryChanged();
    return () => {
      for (const [id, info] of index.nodes) if (registry.get(id) === info.object) registry.delete(id);
      registryChanged();
    };
  }, [index]);

  // The loader caches the model: leave it as it was found, for the next time it is shown.
  useLayoutEffect(() => {
    const { nodes, motion } = index;
    return () => {
      motion?.reset();
      posed.current = null;
      for (const info of nodes.values()) {
        info.object.position.copy(info.rest);
        info.object.visible = true;
        for (const mesh of info.meshes) {
          mesh.material = originals.get(mesh) ?? mesh.material;
          meshLook.delete(mesh);
        }
      }
      seen.current = null;
      animating.current.clear();
    };
  }, [index]);

  // Explode: recompute the offsets and put every node where it belongs.
  useLayoutEffect(() => {
    const roots = look.explodeRoot
      ? [look.explodeRoot]
      : bench
        ? [bench]
        : [...index.nodes.values()].filter((info) => info.parentId === null).map((info) => info.id);
    offsets.current = explodeOffsets(index, roots.filter((id) => index.nodes.has(id)), look.explode);
    for (const info of index.nodes.values()) if (!animating.current.has(info.id)) place(info);
    invalidate();
  }, [look.explode, look.explodeRoot, bench, index, invalidate]);

  // Removal: fasteners and threaded parts vanish; other parts lift clear first.
  useLayoutEffect(() => {
    const before = seen.current;
    seen.current = look.removed;
    if (before) {
      const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      const now = performance.now();
      for (const id of look.removed) {
        if (before.has(id)) continue;
        const info = index.nodes.get(id);
        if (!info || reduce || info.extras.kind === 'fastener' || info.extras.threaded || !info.object.visible) continue;
        animating.current.set(id, now);
      }
      for (const id of animating.current.keys()) {
        if (look.removed.has(id)) continue;
        animating.current.delete(id);
        const info = index.nodes.get(id);
        if (info) place(info);
      }
    }
    paint.current();
  }, [look, index]);

  useFrame((three) => {
    // Live simulation: every model reads the same instant of the one clock.
    const drive = sample(three.clock.elapsedTime);
    if (index.motion && drive !== posed.current) {
      posed.current = drive;
      for (const id of index.motion.apply(drive, usePowertrain.getState().controls)) {
        const info = index.nodes.get(id);
        if (info && !animating.current.has(id)) place(info);
      }
      invalidate();
    }
    if (isActive()) invalidate();
    if (animating.current.size === 0) return;
    const now = performance.now();
    let finished = false;
    for (const [id, started] of animating.current) {
      const info = index.nodes.get(id);
      const t = Math.min((now - started) / LIFT_MS, 1);
      if (!info) {
        animating.current.delete(id);
        continue;
      }
      place(info, t * t * (3 - 2 * t));
      if (t >= 1) {
        animating.current.delete(id);
        place(info);
        finished = true;
      }
    }
    if (finished) paint.current();
    invalidate();
  });

  // On the bench the part sits centred on the bench top, in its own (upright) frame.
  const benchOffset = useMemo((): [number, number, number] | null => {
    if (!bench) return null;
    const box = index.nodes.get(bench)?.box ?? index.box;
    const centre = box.getCenter(new Vector3());
    return [-centre.x, -box.min.y, -centre.z];
  }, [bench, index]);

  // Ghosts do not show against it.
  const through = useSim((state) => state.xray || state.wiring);
  const benchSize = useMemo(() => {
    if (!bench) return null;
    const size = (index.nodes.get(bench)?.box ?? index.box).getSize(new Vector3());
    return { x: Math.max(size.x + 0.25, 0.6), z: Math.max(size.z + 0.25, 0.45) };
  }, [bench, index]);

  return (
    <>
      <group position={placement?.position ?? benchOffset ?? [0, 0, 0]} rotation-x={placement?.rotationX ?? 0}>
        <primitive object={scene} />
      </group>
      {benchSize && !through && (
        // The bench top the part sits on: beige, edged in spruce.
        <group>
          <mesh position={[0, -0.021, 0]}>
            <boxGeometry args={[benchSize.x, 0.04, benchSize.z]} />
            <meshStandardMaterial color="#c2b299" roughness={0.9} />
          </mesh>
          <mesh position={[0, -0.043, 0]}>
            <boxGeometry args={[benchSize.x + 0.02, 0.004, benchSize.z + 0.02]} />
            <meshBasicMaterial color="#1b3b2b" />
          </mesh>
        </group>
      )}
    </>
  );
}
