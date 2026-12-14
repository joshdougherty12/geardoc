import { specIndex, vehicle } from '../spec';
import { label, resolve } from '../sim/model';
import { useSim } from '../state/store';

/** What is off: parts one by one, fasteners counted by group, each with a way back on. */
export function RemovedParts() {
  const removed = useSim((state) => state.removed);
  const tryInstall = useSim((state) => state.tryInstall);
  const restoreAll = useSim((state) => state.restoreAll);
  const select = useSim((state) => state.select);
  if (removed.size === 0) return null;

  const parts: string[] = [];
  const groups = new Map<string, number>();
  for (const id of removed) {
    const ref = resolve(specIndex, id);
    if (ref?.kind === 'member') groups.set(ref.group.id, (groups.get(ref.group.id) ?? 0) + 1);
    else parts.push(id);
  }

  return (
    <section className="card" aria-labelledby="removed-title">
      <div className="card-head">
        <h2 id="removed-title">Off the {vehicle.noun} ({removed.size})</h2>
        <button type="button" className="quiet" onClick={restoreAll}>
          Reinstall everything
        </button>
      </div>
      <details>
        <summary>
          Show what is off
        </summary>
        <ul className="removed" role="list">
          {[...parts].reverse().map((id) => (
            <li key={id}>
              <button type="button" className="link" onClick={() => select(id)}>
                {label(specIndex, id)}
              </button>
              <button type="button" className="quiet small" onClick={() => tryInstall([id])}>
                Put back<span className="visually-hidden"> {label(specIndex, id)}</span>
              </button>
            </li>
          ))}
          {[...groups].map(([groupId, count]) => (
            <li key={groupId}>
              <span>
                {label(specIndex, groupId)}: {count} out
              </span>
              <button type="button" className="quiet small" onClick={() => tryInstall([groupId])}>
                Put back<span className="visually-hidden"> {label(specIndex, groupId)}</span>
              </button>
            </li>
          ))}
        </ul>
      </details>
    </section>
  );
}
