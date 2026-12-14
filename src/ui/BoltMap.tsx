import { useMemo } from 'react';
import { createPortal } from 'react-dom';
import { Matrix4, Mesh, type Object3D, Vector3 } from 'three';
import { specIndex, vehicle, vehicleSpec } from '../spec';
import { groupParent, looseningOrder, memberId, resolve, tighteningOrder } from '../sim/model';
import { type Bolt, type BoltMap as Map2, boltMap, boltSize, facing, PAGE, tiles, turned } from '../sim/boltmap';
import { shortLabel, shortTorque } from '../sim/walkthrough';
import { registry } from '../scene/registry';
import type { FastenerGroup } from '../spec/types';
import { useBench } from '../state/bench';
import { printPage, saveFiles } from '../native';
import { fileName, Sheet } from './Sheet';

/** The model a part is in: its own frame stays put while the truck or the bench moves it. */
function modelOf(object: Object3D): Object3D {
  let top = object;
  while (top.parent && top.parent.type !== 'Scene' && typeof top.parent.userData.id === 'string') top = top.parent;
  return top.parent ?? top;
}

interface Plate {
  map: Map2;
  /** Number, group and size of each hole, in the order of the map's holes. */
  labels: { n: number; group: FastenerGroup }[];
}

/** One template for each way the bolts face. */
function plates(groupIds: readonly string[]): Plate[] {
  const bolts: Bolt[] = [];
  const of = new Map<string, FastenerGroup>();
  const order: string[] = [];
  let model: Object3D | undefined;
  const homes = new Set<string>();
  const toModel = new Matrix4();
  for (const groupId of groupIds) {
    const ref = resolve(specIndex, groupId);
    if (ref?.kind !== 'group') continue;
    homes.add(groupParent(groupId));
    const sequence = ref.group.order === 'sequence' ? tighteningOrder(specIndex, ref.group) : [...looseningOrder(specIndex, ref.group)].sort((a, b) => a - b);
    for (const seq of sequence) {
      const id = memberId(groupId, seq);
      const object = registry.get(id);
      if (!object) continue;
      model ??= modelOf(object);
      model.updateWorldMatrix(true, true);
      toModel.copy(model.matrixWorld).invert().multiply(object.matrixWorld);
      const at = new Vector3().setFromMatrixPosition(toModel);
      const out = new Vector3(0, 1, 0).transformDirection(toModel);
      bolts.push({ id, at: [at.x, at.y, at.z], out: [out.x, out.y, out.z] });
      of.set(id, ref.group);
      order.push(id);
    }
  }
  if (!model) return [];
  const inverse = model.matrixWorld.clone().invert();

  // The parts the bolts are in, without other parts' bolts.
  const triangles: number[] = [];
  const corner = new Vector3();
  const add = (object: Object3D) => {
    if (object instanceof Mesh) {
      const position = object.geometry.getAttribute('position');
      const { index } = object.geometry;
      toModel.copy(inverse).multiply(object.matrixWorld);
      const count = index ? index.count : position.count;
      for (let i = 0; i < count; i += 1) {
        corner.fromBufferAttribute(position, index ? index.getX(i) : i).applyMatrix4(toModel);
        triangles.push(corner.x, corner.y, corner.z);
      }
    }
    for (const child of object.children) if (typeof child.userData.id !== 'string') add(child);
  };
  for (const home of homes) {
    const object = registry.get(home);
    if (object) add(object);
  }
  const numbers = new Map(order.map((id, i) => [id, i + 1]));
  return facing(bolts).map((lot) => {
    const flat = boltMap(lot, triangles);
    const map = tiles(turned(flat)).length < tiles(flat).length ? turned(flat) : flat;
    return { map, labels: map.holes.map(({ id }) => ({ n: numbers.get(id) ?? 0, group: of.get(id) as FastenerGroup })) };
  });
}

const path = (map: Map2) => map.outline.map((loop) => `M${loop.map(([x, y]) => `${x} ${y}`).join('L')}Z`).join('');

/** The template, in millimetres: all of it, or the part on one printed sheet; or a preview, its numbers large enough to read on a screen. */
function Drawing({ plate, sheet, preview }: { plate: Plate; sheet?: { x: number; y: number }; preview?: boolean }) {
  const { map, labels } = plate;
  const { x: left, y: top } = sheet ?? { x: 0, y: 0 };
  const [w, h] = sheet ? [Math.min(PAGE[0], map.width - left), Math.min(PAGE[1], map.height - top)] : [map.width, map.height];
  const r = preview ? Math.max(4.2, Math.max(w / 600, h / 360) * 9) : 4.2;
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox={`${left} ${top} ${w} ${h}`}
      width={preview ? undefined : `${w}mm`}
      height={preview ? undefined : `${h}mm`}
      role="img"
      aria-label="Bolt map"
    >
      <path d={path(map)} fill="#eee9dd" fillRule="evenodd" stroke="#1b3b2b" strokeWidth={0.6} />
      {map.holes.map(({ id, x, y }, i) => (
        <g key={id}>
          <circle cx={x} cy={y} r={r} fill="#ffffff" stroke="#000000" strokeWidth={0.5} />
          {!preview && <path d={`M${x - 1.2} ${y}h2.4M${x} ${y - 1.2}v2.4`} stroke="#c9c2b0" strokeWidth={0.3} />}
          <text x={x} y={y + r * 0.38} fontSize={r * 1.1} fontFamily="sans-serif" fontWeight={700} textAnchor="middle" fill="#000000">
            {labels[i]?.n}
          </text>
        </g>
      ))}
      {!preview && (
        // A scale bar: if it measures 50 mm, the print is full size.
        <>
          <path d={`M${left + w - 54} ${top + h - 2}v-3h50v3`} fill="none" stroke="#000000" strokeWidth={0.4} />
          <text x={left + w - 29} y={top + h - 2} fontSize={3.4} fontFamily="sans-serif" textAnchor="middle" fill="#000000">
            50 mm
          </text>
        </>
      )}
    </svg>
  );
}

/** "1 to 4, 7": the holes a group's bolts go in. */
function spans(numbers: number[]): string {
  const sorted = [...numbers].sort((a, b) => a - b);
  const runs: [number, number][] = [];
  for (const n of sorted) {
    const last = runs.at(-1);
    if (last && n === last[1] + 1) last[1] = n;
    else runs.push([n, n]);
  }
  return runs.map(([a, b]) => (a === b ? `${a}` : b === a + 1 ? `${a}, ${b}` : `${a} to ${b}`)).join(', ');
}

function Key({ plates: all }: { plates: Plate[] }) {
  const groups = new Map<FastenerGroup, number[]>();
  for (const { labels } of all) for (const { n, group } of labels) groups.set(group, [...(groups.get(group) ?? []), n]);
  const on = [...groups.keys()].flatMap((group) => [group.id, groupParent(group.id)]);
  const sealants = vehicleSpec.supplies.filter((row) => row.kind === 'sealant' && row.when.some((id) => on.includes(id)));
  return (
    <>
      <table className="bolt-key">
        <thead>
          <tr>
            <th scope="col">Holes</th>
            <th scope="col">Bolt</th>
            <th scope="col">Thread</th>
            <th scope="col">Length</th>
            <th scope="col">Torque</th>
          </tr>
        </thead>
        <tbody>
          {[...groups].map(([group, numbers]) => {
            const { thread, length } = boltSize(group.size);
            return (
              <tr key={group.id}>
                <td>{spans(numbers)}</td>
                <td>{shortLabel(group.label)}</td>
                <td>{thread || '______'}</td>
                <td>{length || '______'}</td>
                <td>{group.torqueStandard ? 'Standard for its size' : shortTorque(group.torque)}</td>
              </tr>
            );
          })}
        </tbody>
      </table>
      {sealants.map((row) => (
        <p key={row.id}>
          <strong>{row.item}</strong>
        </p>
      ))}
    </>
  );
}

/** Bag and tag: a full-size template to push the bolts into as they come out. */
export function BoltMapSheet({ title: name, groups }: { title: string; groups: string[] }) {
  const title = name.charAt(0).toUpperCase() + name.slice(1);
  const open = useBench((state) => state.sheet);
  const all = useMemo(() => plates(groups), [groups, open]);
  const heading = `${vehicle.short}: ${title}`;
  const save = () => {
    const drawings = [...document.querySelectorAll<SVGSVGElement>('.bolt-file svg')];
    void saveFiles(
      drawings.map((svg, i) => ({
        name: `${fileName(heading)}${drawings.length > 1 ? `-${i + 1}` : ''}.svg`,
        type: 'image/svg+xml',
        text: new XMLSerializer().serializeToString(svg),
      })),
    );
  };
  if (all.length === 0) {
    return (
      <Sheet title={`Bolt map: ${title}`}>
        <p>These bolts are not drawn, so they cannot be mapped.</p>
      </Sheet>
    );
  }
  return (
    <>
      <Sheet title={`Bolt map: ${title}`} className="bolt-sheet">
        {all.map((plate, i) => (
          <div key={i} className="bolt-drawing">
            <Drawing preview plate={{ ...plate, map: plate.map.height > plate.map.width * 1.3 ? turned(plate.map) : plate.map }} />
          </div>
        ))}
        <Key plates={all} />
        <p className="hint">Bolt positions are estimates: check against the part before you punch holes. Print at 100%.</p>
        <div className="actions">
          <button type="button" onClick={() => printPage(heading)}>
            Print full size
          </button>
          <button type="button" className="quiet" onClick={save}>
            Save SVG
          </button>
        </div>
      </Sheet>
      {createPortal(
        <div className="print" aria-hidden="true">
          <div className="bolt-file" hidden>
            {all.map((plate, i) => (
              <Drawing key={i} plate={plate} />
            ))}
          </div>
          {all.flatMap((plate, i) => {
            const cut = tiles(plate.map);
            return cut.map((tile, j) => (
              <div key={`${i}-${j}`} className="print-page">
                <p>
                  <strong>{heading}</strong>
                  {cut.length > 1 ? ` · sheet ${j + 1} of ${cut.length}` : ''} · print at 100%
                </p>
                <Drawing plate={plate} sheet={tile} />
              </div>
            ));
          })}
          <div className="print-page">
            <p>
              <strong>{heading}</strong>
            </p>
            <Key plates={all} />
            <p>Bolt positions are estimates: check against the part before punching holes.</p>
          </div>
        </div>,
        document.body,
      )}
    </>
  );
}
