import { useRef } from 'react';
import { useDiagnose } from '../state/diagnose';
import { type Panel, useSim } from '../state/store';

const TABS: { id: Panel; label: string }[] = [
  { id: 'jobs', label: 'Jobs' },
  { id: 'trace', label: 'Trace' },
  { id: 'diagnose', label: 'Diagnose' },
  { id: 'garage', label: 'Garage' },
];

export const tabId = (panel: Panel) => `tab-${panel}`;

/** Opens one of the panel's pages; a fault being looked for is put right on the way out of Diagnose. */
export function openPanel(panel: Panel) {
  if (panel !== 'diagnose' && useDiagnose.getState().id) useDiagnose.getState().stop();
  useSim.getState().setPanel(panel);
}

/** The panel's tabs. Arrow keys move between them; Enter or Space opens one (Trace changes the whole view, so focus alone does not). */
export function Tabs({ onOpen }: { onOpen: () => void }) {
  const panel = useSim((state) => state.panel);
  const list = useRef<HTMLDivElement>(null);
  return (
    <div
      ref={list}
      className="tabs"
      role="tablist"
      aria-label="Service panel"
      onKeyDown={(event) => {
        const tabs = [...(list.current?.querySelectorAll<HTMLButtonElement>('[role=tab]') ?? [])];
        const at = tabs.indexOf(document.activeElement as HTMLButtonElement);
        const to = { ArrowRight: at + 1, ArrowLeft: at - 1, Home: 0, End: tabs.length - 1 }[event.key];
        if (to === undefined || at < 0) return;
        event.preventDefault();
        tabs[(to + tabs.length) % tabs.length]?.focus();
      }}
    >
      {TABS.map(({ id, label }) => (
        <button
          key={id}
          id={tabId(id)}
          type="button"
          role="tab"
          aria-selected={panel === id}
          tabIndex={panel === id ? 0 : -1}
          onClick={() => {
            openPanel(id);
            onOpen();
          }}
        >
          {label}
        </button>
      ))}
    </div>
  );
}
