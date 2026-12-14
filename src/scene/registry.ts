import { useSyncExternalStore } from 'react';
import { Box3, Mesh, type Object3D, Vector3 } from 'three';

/** Every tagged node of the models in the scene now, by id. Filled by AssetLayer. */
export const registry = new Map<string, Object3D>();

let version = 0;
const listeners = new Set<() => void>();

/** Call after changing the registry, so what reads it (the 3D labels) looks again. */
export function registryChanged(): void {
  version += 1;
  for (const listener of listeners) listener();
}

/** A number that changes whenever the registry does. */
export function useRegistryVersion(): number {
  return useSyncExternalStore(
    (listener) => {
      listeners.add(listener);
      return () => listeners.delete(listener);
    },
    () => version,
  );
}

const part = new Box3();

/** World-space box of an object's meshes, hidden ones included (a part that is off still has a place). */
export function boxOf(objects: Iterable<Object3D>, box = new Box3()): Box3 {
  box.makeEmpty();
  for (const object of objects) {
    object.updateWorldMatrix(true, true);
    object.traverse((child) => {
      if (!(child instanceof Mesh)) return;
      child.geometry.computeBoundingBox();
      if (child.geometry.boundingBox) box.union(part.copy(child.geometry.boundingBox).applyMatrix4(child.matrixWorld));
    });
  }
  return box;
}

/** World-space box of what is drawn: hidden objects and materials skipped. */
export function visibleBox(root: Object3D, box = new Box3()): Box3 {
  box.makeEmpty();
  root.updateWorldMatrix(true, true);
  const visit = (object: Object3D) => {
    if (!object.visible) return;
    if (object instanceof Mesh && !Array.isArray(object.material) && object.material.visible !== false && !object.material.transparent) {
      object.geometry.computeBoundingBox();
      if (object.geometry.boundingBox) box.union(part.copy(object.geometry.boundingBox).applyMatrix4(object.matrixWorld));
    }
    for (const child of object.children) visit(child);
  };
  visit(root);
  return box;
}

/** A box no smaller than `min` on any side, so a single bolt is framed with its surroundings. */
export function atLeast(box: Box3, min: number): Box3 {
  const size = box.getSize(new Vector3());
  const centre = box.getCenter(new Vector3());
  return box.setFromCenterAndSize(centre, size.max(new Vector3(min, min, min)));
}
