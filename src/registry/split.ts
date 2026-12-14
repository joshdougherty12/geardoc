// Cuts a vehicle's generated spec into module manifests, and puts manifests back
// together into one spec. Pure, so build-spec.mjs and the tests run it under Node.

import type { Job, PartNode, VehicleSpec } from '../spec/types.ts';
import type { ModuleDef, ModuleManifest } from './types.ts';

/** The module that owns an id: the one with the longest claim on it; the chassis when none has. */
export function ownerOf(modules: readonly ModuleDef[], id: string): ModuleDef {
  let best: ModuleDef | undefined;
  let length = -1;
  for (const module of modules) {
    for (const claim of module.owns) {
      if ((id === claim || id.startsWith(`${claim}.`)) && claim.length > length) {
        best = module;
        length = claim.length;
      }
    }
  }
  const owner = best ?? modules.find((module) => module.kind === 'chassis') ?? modules[0];
  if (!owner) throw new Error('a vehicle needs at least one module');
  return owner;
}

/** The first part or fastener group a job names. */
function subject(job: Job): string | undefined {
  return job.steps.find((step) => step.action !== 'after' && step.ids.length > 0)?.ids[0];
}

export function splitSpec(spec: VehicleSpec, modules: readonly ModuleDef[]): ModuleManifest[] {
  const manifests = new Map<string, ModuleManifest>();
  for (const module of modules) {
    manifests.set(module.id, {
      id: module.id,
      parts: [],
      fasteners: [],
      torqueSpecs: { threadedParts: [], sequences: {} },
      wiringCircuits: { wires: [], connectors: [], modulePinout: [] },
      vacuumLines: [],
      serviceJobs: [],
      blockers: {},
      dimensions: [],
      supplies: [],
    });
  }
  const of = (id: string) => {
    const manifest = manifests.get(ownerOf(modules, id).id);
    if (!manifest) throw new Error(`no manifest for '${id}'`);
    return manifest;
  };
  // A module's part starts a new branch wherever the part above it belongs to another module.
  const cut = (node: PartNode, under: string | null, above: ModuleManifest | null): PartNode | null => {
    const home = of(node.id);
    const copy: PartNode = { ...node, children: [] };
    for (const child of node.children) {
      const kept = cut(child, node.id, home);
      if (kept) copy.children.push(kept);
    }
    if (home === above) return copy;
    home.parts.push({ under, node: copy });
    return null;
  };
  for (const root of spec.partTree) cut(root, null, null);
  for (const group of spec.fasteners) of(group.id).fasteners.push(group);
  for (const part of spec.threadedParts) of(part.id).torqueSpecs.threadedParts.push(part);
  for (const [id, sequence] of Object.entries(spec.sequences)) of(id).torqueSpecs.sequences[id] = sequence;
  for (const wire of spec.wires) of(wire.id).wiringCircuits.wires.push(wire);
  for (const connector of spec.connectors) of(`elec.${connector.ids[0]?.toLowerCase()}`).wiringCircuits.connectors.push(connector);
  if (spec.modulePinout.length > 0) of('elec.ign_module').wiringCircuits.modulePinout.push(...spec.modulePinout);
  for (const line of spec.vacuumLines ?? []) of(line.id).vacuumLines.push(line);
  // Jobs keep their place in the reference's list when the manifests are joined again.
  spec.jobs.forEach((job, order) => of(subject(job) ?? '').serviceJobs.push({ ...job, order }));
  for (const [id, row] of Object.entries(spec.blockers)) of(id).blockers[id] = row;
  for (const dimension of spec.dimensions) of(dimension.id).dimensions.push(dimension);
  for (const row of spec.supplies ?? []) of(row.when[0] ?? '').supplies.push(row);
  return [...manifests.values()];
}

/** One spec out of a vehicle's manifests, in the order the modules are listed. */
export function joinManifests(manifests: readonly ModuleManifest[]): VehicleSpec {
  const partTree: PartNode[] = [];
  const nodes = new Map<string, PartNode>();
  const branches = manifests.flatMap((manifest) => manifest.parts);
  const index = (node: PartNode): PartNode => {
    const copy = { ...node, children: node.children.map(index) };
    nodes.set(copy.id, copy);
    return copy;
  };
  const copies = branches.map(({ under, node }) => ({ under, node: index(node) }));
  for (const { under, node } of copies) {
    if (under === null) partTree.push(node);
    else {
      const parent = nodes.get(under);
      // The part it hangs on is in a module this vehicle does not have.
      if (!parent) throw new Error(`'${node.id}' hangs under '${under}', which no module of the vehicle has`);
      parent.children.push(node);
    }
  }
  return {
    partTree,
    fasteners: manifests.flatMap((manifest) => manifest.fasteners),
    threadedParts: manifests.flatMap((manifest) => manifest.torqueSpecs.threadedParts),
    sequences: Object.assign({}, ...manifests.map((manifest) => manifest.torqueSpecs.sequences)),
    wires: manifests.flatMap((manifest) => manifest.wiringCircuits.wires),
    connectors: manifests.flatMap((manifest) => manifest.wiringCircuits.connectors),
    modulePinout: manifests.flatMap((manifest) => manifest.wiringCircuits.modulePinout),
    vacuumLines: manifests.flatMap((manifest) => manifest.vacuumLines),
    jobs: manifests.flatMap((manifest) => manifest.serviceJobs).sort((a, b) => (a.order ?? 0) - (b.order ?? 0)),
    blockers: Object.assign({}, ...manifests.map((manifest) => manifest.blockers)),
    dimensions: manifests.flatMap((manifest) => manifest.dimensions),
    supplies: manifests.flatMap((manifest) => manifest.supplies),
  };
}
