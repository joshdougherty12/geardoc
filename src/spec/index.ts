import paletteJson from '../../spec/palette.json';
import { activeVehicle } from '../registry';
import { joinManifests, ownerOf } from '../registry/split';
import { buildIndex } from '../sim/model';
import type { Connector, FastenerGroup, Job, PartNode, PinoutRow, ThreadedPart, VehicleSpec, WireRun } from './types';

const loaded = activeVehicle();

/** The vehicle in use: its name, its mods, and which models draw it. */
export const vehicle = loaded.def;

/** Everything the reference says about the vehicle, put together from its modules' manifests. */
export const vehicleSpec: VehicleSpec = joinManifests(loaded.manifests);

/** Part tree, fastener groups, blockers and jobs, indexed for the rules engine. */
export const specIndex = buildIndex(vehicleSpec);

/** The models that make up the whole vehicle, in the order they load; each is one or more files. */
export const modelGroups = vehicle.groups;

/** The models that draw an id: the group holding the model of the module with the longest claim on it. */
export function modelsFor(id: string): readonly string[] | undefined {
  for (const model of ownerOf(loaded.modules, id).models) {
    const group = modelGroups.find((each) => each.includes(model));
    if (group) return group;
  }
  return undefined;
}

export interface Bench {
  root: string;
  label: string;
}

/** The assemblies that can be isolated on the workbench, outermost first. */
export const benches: Bench[] = loaded.modules.flatMap((module) => module.benches ?? []);

/** Housings the Cutaway view ghosts. */
export const housings: string[] = loaded.modules.flatMap((module) => module.housings ?? []);

/** Parts the live simulation moves. */
export const kinematic: ReadonlySet<string> = new Set(loaded.modules.flatMap((module) => module.kinematicNodes ?? []));

/** A housing, something in or on one, or an assembly that holds one. */
export function housingRelated(id: string): boolean {
  return housings.some((housing) => id === housing || id.startsWith(`${housing}.`) || housing.startsWith(`${id}.`));
}

export const jobs: readonly Job[] = vehicleSpec.jobs;

export function jobById(id: string | null | undefined): Job | undefined {
  return id ? specIndex.jobs.get(id) : undefined;
}

export function partNode(id: string | null | undefined): PartNode | undefined {
  return id ? specIndex.parts.get(id) : undefined;
}

export const connectors: readonly Connector[] = vehicleSpec.connectors;
export const modulePinout: readonly PinoutRow[] = vehicleSpec.modulePinout;

const partsByWire = new Map<string, string[]>();
for (const part of specIndex.parts.values()) {
  if (!part.wire) continue;
  partsByWire.set(part.wire, [...(partsByWire.get(part.wire) ?? []), part.id]);
}

/** The model parts that draw a row of the wire table (an engine end and a harness end, say). */
export function partsForWire(wireId: string): string[] {
  return partsByWire.get(wireId) ?? [];
}

const groups = new Map<string, FastenerGroup>();
for (const group of vehicleSpec.fasteners) groups.set(group.id, group);

export function fastenerGroup(id: string | undefined): FastenerGroup | undefined {
  return id ? groups.get(id) : undefined;
}

const threaded = new Map<string, ThreadedPart>(vehicleSpec.threadedParts.map((part) => [part.id, part]));

/** Thread and torque of a part that is its own fastener (spark plug, drain plug, oil filter). */
export function threadedPart(id: string | undefined): ThreadedPart | undefined {
  return id ? threaded.get(id) : undefined;
}

const wires = new Map<string, WireRun>(vehicleSpec.wires.map((wire) => [wire.id, wire]));

/** The wire-table row a harness wire in a model is a length of. */
export function wireRun(id: string | undefined): WireRun | undefined {
  return id ? wires.get(id) : undefined;
}

const wireColours = paletteJson.wire as unknown as Record<string, { name: string; color: string } | string>;

/** A Ford wire colour code in words: `DG/Y` is "Dark green with a yellow stripe". */
export function wireColourName(wire: WireRun): string | undefined {
  const name = (code: string | undefined) => {
    const entry = code ? wireColours[code] : undefined;
    return typeof entry === 'object' ? entry.name : undefined;
  };
  const base = name(wire.base);
  const stripe = name(wire.stripe);
  if (!base) return undefined;
  return stripe ? `${base} with a ${stripe.toLowerCase()} stripe` : base;
}
