import { wireColourName } from '../spec';
import paletteJson from '../../spec/palette.json';
import { shortTorque } from '../sim/walkthrough';
import type { FastenerGroup, ThreadedPart, WireRun } from '../spec/types';

/** A torque figure. One with no published value is flagged: the standard one for the bolt's size applies. */
export function Torque({ torque, standard }: { torque: string; standard: boolean }) {
  return standard ? <strong className="flagged">Standard Grade 5/8 for its size</strong> : <strong>{torque}</strong>;
}

/** Size and torque of a fastener group, or of a part that is its own fastener (a spark plug, a drain plug). */
export function FastenerSpec({ row }: { row: FastenerGroup | ThreadedPart }) {
  const known = !/^not (published|identified)/i.test(row.size);
  return (
    <dl className="spec">
      <dt>Torque</dt>
      <dd>
        <Torque torque={shortTorque(row.torque)} standard={row.torqueStandard} />
      </dd>
      {known && (
        <>
          <dt>Size</dt>
          <dd>{row.size.split(/[;.(]/)[0]?.trim()}</dd>
        </>
      )}
    </dl>
  );
}

const palette = paletteJson.wire as unknown as Record<string, { name: string; color: string } | string>;
const colourOf = (code: string | undefined) => {
  const entry = code ? palette[code] : undefined;
  return typeof entry === 'object' ? entry.color : undefined;
};

/** A wire's base colour with its stripe, drawn as a small swatch. */
export function Swatch({ wire }: { wire: WireRun }) {
  const base = colourOf(wire.base) ?? '#888888';
  const stripe = colourOf(wire.stripe);
  return (
    <span
      className="swatch"
      aria-hidden="true"
      style={{ background: stripe ? `linear-gradient(135deg, ${base} 0 40%, ${stripe} 40% 60%, ${base} 60%)` : base }}
    />
  );
}

/** A harness wire shows its circuit: the colour it is drawn in comes from the same row. */
export function WireSpec({ wire }: { wire: WireRun }) {
  return (
    <dl className="spec">
      <dt>Circuit</dt>
      <dd>{wire.cktNo}</dd>
      <dt>Colour</dt>
      <dd>
        <Swatch wire={wire} /> {wireColourName(wire) ?? wire.color}
      </dd>
      <dt>Runs</dt>
      <dd>
        {wire.from} to {wire.to}
      </dd>
    </dl>
  );
}
