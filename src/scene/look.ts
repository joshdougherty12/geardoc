import { useMemo } from 'react';
import { housingRelated, kinematic, specIndex, vehicle } from '../spec';
import { circuitOfWire, type Circuit } from '../sim/circuits';
import { groupParent, memberIds, nodeIds, resolve } from '../sim/model';
import { isAbsent, isGone, nextOff, nextOn } from '../sim/shop';
import { orderedGroup, stepTargets, unmodelled } from '../sim/walkthrough';
import type { FastenerGroup } from '../spec/types';
import { useExam } from '../state/exam';
import { useGarage } from '../state/garage';
import { livePartIds, useMeter } from '../state/meter';
import { usePowertrain } from '../state/powertrain';
import { runSteps, useSim, worldOf } from '../state/store';

/** Everything the models need to know to draw the current state. Shared by every AssetLayer. */
export interface Look {
  /** Off, or not on this vehicle. */
  removed: ReadonlySet<string>;
  bench: string | null;
  selected: string | null;
  /** Fasteners of the selected fastener's group, or of the groups holding the selected part. */
  group: ReadonlySet<string>;
  /** What the current removal (or show) step still names. */
  targets: ReadonlySet<string>;
  /** What the current reassembly step still has to put back: drawn as ghosts where it goes, and tappable. */
  ghosts: ReadonlySet<string>;
  /** The fastener of an order-dependent group that comes out (or goes in) next. */
  next: string | null;
  /** The group whose working order is numbered in the 3D view: tightening order in reassembly, else loosening order. */
  sequence: { group: FastenerGroup; tighten: boolean } | null;
  /** With X-ray or the wiring overlay: what stays solid (with everything under it). Null: nothing is ghosted. */
  solid: ReadonlySet<string> | null;
  explode: number;
  explodeRoot: string | null;
  /** Wires with power in them and hoses with vacuum, while tracing. */
  live: ReadonlySet<string>;
  /** Components named in the 3D view by the wiring overlay. */
  labels: { id: string; name: string }[];
}

const isUnder = (id: string, root: string) => id === root || id.startsWith(`${root}.`);

const wireNodes = new Map<Circuit, string[]>();
for (const part of specIndex.parts.values()) {
  const circuit = part.wire ? circuitOfWire(vehicle.circuits, part.wire) : undefined;
  if (circuit) wireNodes.set(circuit, [...(wireNodes.get(circuit) ?? []), part.id]);
}

/** The wires and components of the chosen circuits, as node ids. */
export function circuitNodes(circuits: ReadonlySet<Circuit>): string[] {
  const ids: string[] = [];
  const { absent } = useGarage.getState();
  for (const circuit of vehicle.circuits) {
    if (!circuits.has(circuit.id)) continue;
    ids.push(...(wireNodes.get(circuit.id) ?? []));
    for (const component of circuit.components) ids.push(...nodeIds(specIndex, component.id));
  }
  return ids.filter((id) => !isAbsent(specIndex, { absent }, id));
}

export function useLook(): Look {
  const removed = useSim((state) => state.removed);
  const workspace = useSim((state) => state.workspace);
  const selected = useSim((state) => state.selectedId);
  const run = useSim((state) => state.run);
  const xray = useSim((state) => state.xray);
  const wiring = useSim((state) => state.wiring);
  const circuits = useSim((state) => state.circuits);
  const explode = useSim((state) => state.explode);
  const explodeRoot = useSim((state) => state.explodeRoot);
  const cutaway = usePowertrain((state) => state.cutaway);
  const absent = useGarage((state) => state.absent);
  const exam = useSim((state) => state.ruleMode === 'exam');
  const ordering = useExam((state) => state.ordering);
  // What the circuits carry depends on these; the read-out gives the rest.
  const power = usePowertrain((state) => `${state.controls.power} ${state.telemetry.running} ${state.telemetry.rpm > 0}`);
  const meter = useMeter((state) => `${state.key} ${state.held} ${JSON.stringify(state.choices)} ${state.symptom}`);
  const live = useMemo(() => (wiring ? livePartIds() : new Set<string>()), [wiring, power, meter, removed, absent]);
  const hidden = useMemo(() => new Set([...removed, ...[...absent].flatMap((id) => nodeIds(specIndex, id))]), [removed, absent]);

  return useMemo(() => {
    const world = worldOf({ removed, workspace });
    const group = new Set<string>();
    let next: string | null = null;
    let sequence: Look['sequence'] = null;

    const selectedRef = selected ? resolve(specIndex, selected) : undefined;
    if (selectedRef?.kind === 'member') {
      for (const id of memberIds(selectedRef.group)) group.add(id);
      if (selectedRef.group.order === 'sequence' && !exam) {
        sequence = { group: selectedRef.group, tighten: false };
        next = nextOff(specIndex, world, selectedRef.group) ?? null;
      }
    } else if (selectedRef?.kind === 'part' && !exam) {
      for (const held of specIndex.retaining.get(selectedRef.id) ?? []) {
        for (const id of memberIds(held)) if (!removed.has(id)) group.add(id);
      }
    }

    const targets = new Set<string>();
    const ghosts = new Set<string>();
    const step = run ? runSteps(run)[run.step] : undefined;
    // An exam shows only the bolts being tightened in order, unnumbered.
    if (ordering) for (const id of nodeIds(specIndex, ordering)) if (removed.has(id)) ghosts.add(id);
    if (step && !exam) {
      for (const id of stepTargets(specIndex, world, step)) (step.action === 'install' ? ghosts : targets).add(id);
      // Fasteners the model does not draw: mark the part they hold instead.
      for (const id of unmodelled(specIndex, step)) {
        const home = groupParent(id);
        if (specIndex.parts.has(home) && !isGone(specIndex, world, home)) targets.add(home);
      }
      // Reassembly numbers an order-dependent group in its tightening order.
      const ordered = step.action === 'install' ? orderedGroup(specIndex, step) : undefined;
      if (ordered && !sequence) {
        sequence = { group: ordered, tighten: true };
        next = nextOn(specIndex, world, ordered) ?? null;
      }
    }

    let solid: Set<string> | null = null;
    const labels: { id: string; name: string }[] = [];
    if (wiring) {
      solid = new Set<string>();
      for (const circuit of vehicle.circuits) {
        if (!circuits.has(circuit.id)) continue;
        for (const id of wireNodes.get(circuit.id) ?? []) solid.add(id);
        for (const component of circuit.components) {
          for (const id of nodeIds(specIndex, component.id)) solid.add(id);
          if (component.name && !labels.some((each) => each.id === component.id)) labels.push(component);
        }
      }
    }
    // In the vehicle, working on (or looking at) anything under the body sees through the sheet metal,
    // as with the hood up; and through the interior too, unless that is what is being worked on.
    const worked = step ? step.ids : selected ? [selected] : [];
    const openUp = world.bench === null && worked.length > 0 && !worked.some((id) => isUnder(id, 'body'));
    const inWay = (id: string) =>
      vehicle.shell.some((root) => isUnder(id, root) && !(openUp && !xray && !cutaway && worked.some((each) => isUnder(each, root))));
    // Cutaway (live simulation): housings and the body ghosted, everything that moves inside solid.
    const cut = cutaway && !wiring;
    if (xray || wiring || openUp || cut) {
      solid ??= new Set<string>();
      if (selected) solid.add(selected);
      for (const id of [...targets, ...ghosts, ...group]) solid.add(id);
      // X-ray with nothing to look at, or a walkthrough step: only the body is ghosted.
      if (!wiring && (solid.size === 0 || !xray || cut)) {
        for (const part of specIndex.parts.values()) {
          if ((inWay(part.id) && !(cut && kinematic.has(part.id))) || (cut && housingRelated(part.id))) continue;
          solid.add(part.id);
          // Assemblies holding a housing stay out of the set, so their counted parts are named one by one.
          if (cut && part.count) for (const id of nodeIds(specIndex, part.id)) solid.add(id);
        }
      }
    }

    return {
      removed: hidden,
      live,
      bench: world.bench,
      selected,
      group,
      targets,
      ghosts,
      next,
      sequence,
      solid,
      explode,
      explodeRoot,
      labels,
    };
  }, [removed, workspace, selected, run, xray, wiring, circuits, explode, explodeRoot, cutaway, hidden, live, exam, ordering]);
}
