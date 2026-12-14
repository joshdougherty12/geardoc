// Shapes of the machine-readable spec. The data itself is generated from
// docs/VEHICLE_SPEC.md by `npm run spec`; see scripts/lib/spec-parser.mjs.

export type Confidence = 'A' | 'B' | 'C' | 'U';
export type FastenerOrder = 'any' | 'sequence' | 'single';

export interface TorqueRange {
  min: number;
  max: number;
  unit: 'ft-lb' | 'in-lb';
}

export interface FastenerGroup {
  /** Dotted id, e.g. `eng.valve_cover.bolt`. Member nodes are `<id>.<nn>`. */
  id: string;
  label: string;
  /** Heading path in VEHICLE_SPEC.md. */
  section: string;
  /** null while the count is still unverified; such groups must not be modelled. */
  qty: number | null;
  /** Thread, length, head type and tool size, as written in the spec. */
  size: string;
  /** Torque exactly as printed in the source, including steps. */
  torque: string;
  /** Final-step figure, when the torque string is simple enough to parse. */
  torqueRange?: TorqueRange;
  /** True when no published figure exists and the standard-by-diameter table applies. */
  torqueStandard: boolean;
  order: FastenerOrder;
  conf: Confidence;
  src: string[];
  notes?: string;
  /** The sources disagree; the torque cell or the note opens with "Disputed" and says how. */
  disputed?: boolean;
}

export interface TighteningSequence {
  /** How position numbers map onto the part. */
  positions: string;
  /** Position numbers in tightening order. */
  tighten: number[];
  /** Position numbers in loosening order; defaults to the reverse of `tighten`. */
  loosen?: number[];
  steps?: string[];
}

export interface PartNode {
  id: string;
  label: string;
  material: string | null;
  /** Number of instances (`<id>.1` to `<id>.<count>`); absent means one. */
  count?: number;
  /** GLB asset this subtree is built into. */
  asset?: string;
  /**
   * Set by a part-tree flag. `unit` means replaced as a complete unit: modelled
   * externally only. Absent for ordinary parts and for assemblies.
   */
  kind?: 'unit' | 'gasket' | 'hose' | 'wire' | 'connector';
  /** The part screws in by its own thread (plug, filter, switch); see `ThreadedPart`. */
  threaded?: boolean;
  /** For a wire: the id of the `WireRun` it is a length of. */
  wire?: string;
  children: PartNode[];
}

/** Thread and torque of a part that is its own fastener, from a `Part ID` table. */
export interface ThreadedPart {
  /** Id of a part flagged `threaded` in the part tree. */
  id: string;
  section: string;
  /** Thread, drive and tool size, as written in the spec. */
  size: string;
  torque: string;
  torqueRange?: TorqueRange;
  torqueStandard: boolean;
  conf: Confidence;
  src: string[];
  notes?: string;
  disputed?: boolean;
}

export interface WireRun {
  id: string;
  circuit: string;
  from: string;
  to: string;
  /** As written, e.g. `R/LG`. */
  color: string;
  base?: string;
  stripe?: string;
  cktNo: string;
  function: string;
  conf: Confidence;
  src: string[];
}

export interface Dimension {
  id: string;
  label: string;
  text: string;
  value?: number;
  unit?: string;
  conf: Confidence;
  src: string[];
}

export type JobAction = 'remove' | 'note' | 'show' | 'after';

/** One line of a ```job block: `action ids | removal text | installation text`. */
export interface JobStep {
  action: JobAction;
  /** Part ids and fastener group ids; for `after`, the one job to do first. */
  ids: string[];
  text: string;
  /** Shown on the matching reassembly step. A note without it is left out of reassembly. */
  install?: string;
}

/** A service walkthrough from the spec's "Service jobs" section. */
export interface Job {
  id: string;
  title: string;
  /** Lower-case phrases the search matches, besides the title. */
  search: string[];
  src: string[];
  /** The procedure in VEHICLE_SPEC.md the steps follow. */
  basis: string;
  section: string;
  /** Set when the job is done on the workbench: the part id isolated there. */
  bench?: string;
  /** Its place in the list of jobs. */
  order?: number;
  /** Garage options the job needs: a mod's id, or `-id` for a vehicle without it. */
  build?: string[];
  steps: JobStep[];
}

/** A row of the "Parts in the way" table, keyed by the blocked part or fastener group. */
export interface Blocker {
  /** Has to come off first, in the truck and on the workbench. */
  first: string[];
  /** Has to come off first only in the truck. */
  truck: string[];
  /** Comes away with the part (the manifolds that lift with the head). */
  carries: string[];
  why: string;
  conf: Confidence;
  src: string[];
}

/** A vacuum hose, from a `Vac ID` table. Its id is the part that draws it. */
export interface VacuumLine {
  id: string;
  from: string;
  to: string;
  /** Inside diameter as published, or a statement that it is not. */
  bore: string;
  conf: Confidence;
  src: string[];
}

export type SupplyKind = 'tool' | 'fluid' | 'sealant' | 'part';

/** Something a job needs, from a `Supply ID` table: wanted by any job that takes off one of `when`. */
export interface SupplyRow {
  id: string;
  when: string[];
  kind: SupplyKind;
  item: string;
  conf: Confidence;
  src: string[];
}

export interface Connector {
  /** Connector names as printed, e.g. `C321`. */
  ids: string[];
  location: string;
  body: string;
  circuits: string;
  conf: Confidence;
  src: string[];
}

/** A row of the Duraspark II module pinout table. */
export interface PinoutRow {
  connector: string;
  moduleWire: string;
  harnessWire: string;
  circuit: string;
  goesTo: string;
  function: string;
}

export interface VehicleSpec {
  fasteners: FastenerGroup[];
  sequences: Record<string, TighteningSequence>;
  partTree: PartNode[];
  threadedParts: ThreadedPart[];
  wires: WireRun[];
  dimensions: Dimension[];
  jobs: Job[];
  blockers: Record<string, Blocker>;
  connectors: Connector[];
  modulePinout: PinoutRow[];
  vacuumLines: VacuumLine[];
  supplies: SupplyRow[];
}

export type AssetStatus = 'planned' | 'built' | 'fixture';

export interface AssetEntry {
  name: string;
  builder: string;
  label: string;
  phase: number;
  status: AssetStatus;
  roots: string[];
  budget: { maxKB: number; maxTriangles: number };
}

export type NodeKind = 'assembly' | 'part' | 'gasket' | 'fastener' | 'unit' | 'wire' | 'connector' | 'hose';

/** glTF node extras written by blender/f150/nodes.py; arrives as Object3D.userData. */
export interface NodeExtras {
  id: string;
  kind: NodeKind;
  label: string;
  group?: string;
  seq?: number;
  /** True on a part that is its own fastener (plug, filter, switch); removed the way a bolt is. */
  threaded?: boolean;
  /** On a harness wire: the id of its row in the spec's wire table. */
  wire?: string;
}
