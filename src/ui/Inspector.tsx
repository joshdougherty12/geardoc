import { useState } from 'react';
import { benches, specIndex, threadedPart, wireRun } from '../spec';
import { ancestors, isAssembly, label, memberIds, nodeIds, resolve, within } from '../sim/model';
import { installReasons, isGone, type Reason, removalReasons } from '../sim/shop';
import { mappable } from '../sim/boltmap';
import { useBench } from '../state/bench';
import { useDiagnose } from '../state/diagnose';
import { liftsAsUnit, reasonText, useSim, worldOf } from '../state/store';
import { inText, shortLabel, shortTorque } from '../sim/walkthrough';
import { FastenerSpec, Torque, WireSpec } from './SpecDetails';

/** While a fault is being looked for: names the selected part as the fault. */
function Accuse({ id }: { id: string }) {
  const looking = useDiagnose((state) => state.id !== null && !state.found);
  const accuse = useDiagnose((state) => state.accuse);
  if (!looking) return null;
  return (
    <button type="button" onClick={() => accuse(id)}>
      This is the fault
    </button>
  );
}

/** Opens the full-size template for the bolts of a group, or of the groups that hold a part. */
function BoltMapButton({ id, title }: { id: string; title: string }) {
  const open = useBench((state) => state.open);
  const groups = mappable(specIndex, [id]);
  if (groups.length === 0) return null;
  return (
    <button type="button" className="quiet" onClick={() => open({ kind: 'bolts', title, groups })}>
      Bolt map
    </button>
  );
}

/** Reasons listed before "more". */
const SOME = 4;

/** The rules' reasons as a list; each names something that can be shown in the view. */
function Reasons({ id, reasons, listId }: { id: string; reasons: Reason[]; listId: string }) {
  const select = useSim((state) => state.select);
  const focusOn = useSim((state) => state.focusOn);
  const [all, setAll] = useState(false);
  const show = (target: string) => {
    const nodes = nodeIds(specIndex, target);
    select(nodes[0] ?? target);
    focusOn(nodes);
  };
  return (
    <div className="reasons">
      <p className="blocked" id={listId}>
        Not yet:
      </p>
      <ul role="list">
        {reasons.slice(0, all ? undefined : SOME).map((reason, i) => {
          const target =
            reason.kind === 'fasteners'
              ? reason.ids[0]
              : reason.kind === 'sequence'
                ? reason.next
                : reason.kind === 'assembly'
                  ? null
                  : reason.id;
          return (
            <li key={i}>
              {reasonText(id, reason)}{' '}
              {target && (
                <button type="button" className="link" onClick={() => show(target)}>
                  Show
                  <span className="visually-hidden"> {label(specIndex, target)}</span>
                </button>
              )}
            </li>
          );
        })}
      </ul>
      {!all && reasons.length > SOME && (
        <button type="button" className="link" onClick={() => setAll(true)}>
          {reasons.length - SOME} more
        </button>
      )}
    </div>
  );
}

function FastenerPanel({ id }: { id: string }) {
  const removed = useSim((state) => state.removed);
  const workspace = useSim((state) => state.workspace);
  const ruleMode = useSim((state) => state.ruleMode);
  const carriedBy = useSim((state) => state.carriedBy);
  const tryRemove = useSim((state) => state.tryRemove);
  const tryInstall = useSim((state) => state.tryInstall);
  const ref = resolve(specIndex, id);
  if (ref?.kind !== 'member') return null;
  const { group } = ref;
  const world = worldOf({ removed, workspace });
  const all = memberIds(group);
  const installed = all.filter((member) => !isGone(specIndex, world, member));
  const isOff = removed.has(id);
  const reasons =
    ruleMode !== 'freeform' ? (isOff ? installReasons(specIndex, world, carriedBy, id) : removalReasons(specIndex, world, id)) : [];
  return (
    <>
      <h2>{shortLabel(group.label)}</h2>
      {ruleMode !== 'exam' && <FastenerSpec row={group} />}
      {reasons.length > 0 && ruleMode !== 'exam' && <Reasons key={id} id={id} reasons={reasons} listId="fastener-blocked" />}
      <div className="actions">
        {isOff ? (
          <button type="button" onClick={() => tryInstall([id])}>
            Put back
          </button>
        ) : (
          <button type="button" aria-describedby={reasons.length ? 'fastener-blocked' : undefined} onClick={() => tryRemove([id])}>
            Remove
          </button>
        )}
        {all.length > 1 && installed.length > 0 && (
          <button type="button" className="quiet" onClick={() => tryRemove([group.id])}>
            Remove all {installed.length}
          </button>
        )}
        <BoltMapButton id={group.id} title={shortLabel(group.label)} />
        {all.length - installed.length > 1 && (
          <button type="button" className="quiet" onClick={() => tryInstall([group.id])}>
            Put all {all.length - installed.length} back
          </button>
        )}
      </div>
    </>
  );
}

function PartPanel({ id }: { id: string }) {
  const removed = useSim((state) => state.removed);
  const workspace = useSim((state) => state.workspace);
  const ruleMode = useSim((state) => state.ruleMode);
  const carriedBy = useSim((state) => state.carriedBy);
  const tryRemove = useSim((state) => state.tryRemove);
  const tryInstall = useSim((state) => state.tryInstall);
  const focusOn = useSim((state) => state.focusOn);
  const setWorkspace = useSim((state) => state.setWorkspace);
  const setExplode = useSim((state) => state.setExplode);
  const explodeRoot = useSim((state) => state.explodeRoot);

  const ref = resolve(specIndex, id);
  if (!ref || (ref.kind !== 'part' && ref.kind !== 'instance')) return null;
  const part = ref.kind === 'part' ? ref.part : ref.base;
  const key = part.id;
  const world = worldOf({ removed, workspace });
  const isOff = removed.has(id);
  const gone = isGone(specIndex, world, id);
  const thread = part.threaded ? threadedPart(key) : undefined;
  const wire = wireRun(part.wire);
  const held = specIndex.retaining.get(key) ?? [];
  const reasons =
    ruleMode !== 'freeform' ? (isOff ? installReasons(specIndex, world, carriedBy, id) : gone ? [] : removalReasons(specIndex, world, id)) : [];
  const assembly = isAssembly(part);
  // An exam does not say what is in the way until it is tried.
  const exam = ruleMode === 'exam';
  const onBench = workspace.kind === 'bench' ? workspace.root : null;
  const benchOptions = benches.filter((bench) => bench.root !== onBench && within(specIndex, id, bench.root));
  const explodable = assembly ? key : ancestors(specIndex, key)[0];
  const canLift = !assembly || liftsAsUnit(key) || ruleMode === 'freeform';

  return (
    <>
      <h2>{ref.kind === 'instance' ? `${part.label} ${ref.n}` : part.label}</h2>
      {thread && !exam && <FastenerSpec row={thread} />}
      {wire && <WireSpec wire={wire} />}
      {held.length > 0 && !exam && (
        <ul className="torques" role="list">
          {held.map((group) => (
            <li key={group.id}>
              <span>
                {group.qty ? `${group.qty} × ` : ''}
                {group.qty ? inText(shortLabel(group.label)) : shortLabel(group.label)}
              </span>{' '}
              {!/^no /i.test(group.torque) && <Torque torque={shortTorque(group.torque)} standard={group.torqueStandard} />}
            </li>
          ))}
        </ul>
      )}
      {reasons.length > 0 && !exam && <Reasons key={id} id={id} reasons={reasons} listId="part-blocked" />}
      <div className="actions">
        <Accuse id={key} />
        {isOff && (
          <button type="button" aria-describedby={reasons.length ? 'part-blocked' : undefined} onClick={() => tryInstall([id])}>
            Put back
          </button>
        )}
        {!gone && canLift && (
          <button
            type="button"
            aria-disabled={reasons.length > 0 && !exam ? true : undefined}
            aria-describedby={reasons.length && !exam ? 'part-blocked' : undefined}
            // Kept focusable while blocked: pressing it says why in the notice.
            onClick={() => tryRemove([id])}
          >
            Remove{assembly ? ' as a unit' : ''}
          </button>
        )}
        <button type="button" className="quiet" onClick={() => focusOn(nodeIds(specIndex, id))}>
          Zoom to it
        </button>
        <BoltMapButton id={key} title={part.label} />
        {benchOptions.map((bench) => (
          <button key={bench.root} type="button" className="quiet" onClick={() => setWorkspace({ kind: 'bench', root: bench.root })}>
            On the workbench: {bench.label}
          </button>
        ))}
        {ruleMode === 'freeform' && explodable && (
          <button
            type="button"
            className="quiet"
            aria-pressed={explodeRoot === explodable}
            onClick={() => setExplode(explodeRoot === explodable ? 0 : 0.6, explodeRoot === explodable ? null : explodable)}
          >
            Explode {inText(label(specIndex, explodable))}
          </button>
        )}
      </div>
    </>
  );
}

export function Inspector() {
  const selectedId = useSim((state) => state.selectedId);
  const ref = selectedId ? resolve(specIndex, selectedId) : undefined;
  if (!ref || ref.kind === 'group') return null;
  return (
    <section className="card inspector" aria-label="Selected part">
      {ref.kind === 'member' ? <FastenerPanel id={ref.id} /> : <PartPanel id={ref.id} />}
    </section>
  );
}
