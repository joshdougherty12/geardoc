// Which circuit a wire or a part belongs to. The circuits themselves are the
// vehicle's own (src/registry/vehicles).

import type { CircuitDef } from '../registry/types.ts';
import { ancestors, partOf, resolve, type SpecIndex } from './model.ts';

/** A circuit's id. */
export type Circuit = string;

export function circuitOfWire(circuits: readonly CircuitDef[], wireId: string): Circuit | undefined {
  return circuits.find((circuit) => circuit.prefixes.some((prefix) => wireId.startsWith(prefix)))?.id;
}

/** The circuits a node is part of: its wire's, or those that name it or a part above it. */
export function circuitsOf(circuits: readonly CircuitDef[], index: SpecIndex, id: string): Circuit[] {
  const ref = resolve(index, id);
  if (!ref) return [];
  const part = partOf(ref);
  const wire = index.parts.get(part)?.wire;
  const chain = [part, ...ancestors(index, part)];
  return circuits
    .filter(
      (circuit) =>
        (wire && circuit.prefixes.some((prefix) => wire.startsWith(prefix))) || circuit.components.some((component) => chain.includes(component.id)),
    )
    .map((circuit) => circuit.id);
}
