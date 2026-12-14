// The vehicle registry's shapes. A vehicle is a chassis module plus powertrain and
// sub-assembly modules. Each module pairs one or more Draco-compressed GLBs with a
// manifest that `npm run spec` cuts out of the vehicle's reference document. Pure
// data: these files are read by the app, by the tests and by scripts/build-spec.mjs.

import type { Key, NetElement, TestPoint, VacuumSource } from '../sim/electrics.ts';
import type { DriveFault, Drivetrain, Gear, Hubs, Range } from '../sim/powertrain.ts';
import type {
  Blocker,
  Connector,
  Dimension,
  FastenerGroup,
  Job,
  PartNode,
  PinoutRow,
  SupplyRow,
  ThreadedPart,
  TighteningSequence,
  VacuumLine,
  WireRun,
} from '../spec/types.ts';

export type ModuleKind = 'chassis' | 'powertrain';

/** What a module is, apart from its data: written by hand, one file per module. */
export interface ModuleDef {
  id: string;
  kind: ModuleKind;
  label: string;
  /** Part ids this module owns, with everything under them. Where two modules claim an id, the longer claim wins. */
  owns: readonly string[];
  /** Models in public/models, without the .glb. */
  models: readonly string[];
  /** Assemblies that can be isolated on the workbench, outermost first. */
  benches?: readonly { root: string; label: string }[];
  /** Parts the Cutaway view draws as ghosts, so that what moves inside them shows. */
  housings?: readonly string[];
  /** Nodes the live simulation turns or slides: the module's own ids the rig in src/scene/motion.ts drives. */
  kinematicNodes?: readonly string[];
}

/** A module's data: generated, one JSON file per module (src/registry/manifests). */
export interface ModuleManifest {
  id: string;
  parts: { under: string | null; node: PartNode }[];
  fasteners: FastenerGroup[];
  torqueSpecs: { threadedParts: ThreadedPart[]; sequences: Record<string, TighteningSequence> };
  wiringCircuits: { wires: WireRun[]; connectors: Connector[]; modulePinout: PinoutRow[] };
  vacuumLines: VacuumLine[];
  serviceJobs: Job[];
  blockers: Record<string, Blocker>;
  dimensions: Dimension[];
  supplies: SupplyRow[];
}

/** A swap or option the owner may or may not have fitted. */
export interface Mod {
  id: string;
  label: string;
  /** What the vehicle has instead when it is off. */
  instead: string;
  /** Fitted unless the owner says otherwise. */
  standard: boolean;
  /** Part and fastener group ids that are on the vehicle only with the mod. */
  adds: readonly string[];
  /** Ids that are on the vehicle only without it. */
  drops: readonly string[];
}

/** A circuit the tracer isolates. */
export interface CircuitDef {
  id: string;
  label: string;
  /** Wire-table id prefixes. */
  prefixes: readonly string[];
  /** Parts shown with the circuit's wires, with the short name used for their label in the view. */
  components: readonly { id: string; name: string }[];
  /** A switch of its own to work while it is traced; the first choice is where it starts. */
  choices?: readonly { id: string; label: string }[];
}

/** Something to measure or watch while looking for a fault. */
export interface SymptomCheck {
  text: string;
  /** What a sound truck gives. */
  good: string;
  /** For a check the simulation cannot show: what is found. */
  result?: string;
  key?: Key;
  /** Where circuits' own switches stand: circuit id to choice id. */
  choices?: Readonly<Record<string, string>>;
  mode?: 'V' | 'Ω' | 'vac';
  red?: string;
  black?: string;
  vac?: string;
  /** Start the engine (or try to). */
  run?: boolean;
  gear?: Gear;
  range?: Range;
  hubs?: Hubs;
  clutch?: boolean;
  cutaway?: boolean;
  /** The workbench to watch it on, where it cannot be seen in the vehicle. */
  bench?: string;
  /** Parts to look at. */
  show?: readonly string[];
}

export interface Symptom {
  id: string;
  title: string;
  system: string;
  fault: {
    /** Circuit elements, or hoses, that are open. */
    opened?: readonly string[];
    ohms?: Readonly<Record<string, number>>;
    /** Vacuum lost, in-Hg. */
    leak?: number;
    drive?: readonly DriveFault[];
  };
  /** The parts that count as finding it. */
  culprits: readonly string[];
  found: string;
  /** The job that puts it right. */
  job: string;
  build?: readonly string[];
  checks: readonly SymptomCheck[];
}

export interface VehicleDef {
  id: string;
  name: string;
  /** Short name for the title bar. */
  short: string;
  /** What to call it. */
  noun: 'truck' | 'car';
  chassis: string;
  powertrain: readonly string[];
  /** Models drawn as one, at one place in the vehicle: the first names the placement, the rest hang on it. */
  groups: readonly (readonly string[])[];
  /** Part-tree roots that stand between the viewer and the rest, seen through while something under them is worked on. */
  shell: readonly string[];
  /** The engine, gearbox and axles as the live simulation runs them; `dim` reads a dimension from the reference. */
  drivetrain: (dim: (id: string) => number) => Drivetrain;
  mods: readonly Mod[];
  circuits: readonly CircuitDef[];
  /** The wiring as a circuit, for the meter; `ground` is the net voltages are counted from. */
  electrics: { elements: readonly NetElement[]; ground: string };
  vacuum: readonly VacuumSource[];
  testPoints: readonly TestPoint[];
  symptoms: readonly Symptom[];
}

/** Which mods are fitted. */
export type Build = Readonly<Record<string, boolean>>;

/** A vehicle ready to use: its definition, its modules and their data. */
export interface LoadedVehicle {
  def: VehicleDef;
  modules: readonly ModuleDef[];
  manifests: readonly ModuleManifest[];
}
