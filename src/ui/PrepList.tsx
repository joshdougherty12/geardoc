import { useEffect, useRef, useState } from 'react';
import { jobById, specIndex, vehicle, vehicleSpec } from '../spec';
import { prepCsv, prepList, prepMarkdown } from '../sim/prep';
import type { Job } from '../spec/types';
import { useBench } from '../state/bench';
import { useGarage } from '../state/garage';
import { saveFiles } from '../native';
import { fileName, Sheet } from './Sheet';

/** Tools, fluids, sealants and parts for a job, or for all the jobs lined up. */
export function PrepList({ jobs: ids }: { jobs: string[] }) {
  const absent = useGarage((state) => state.absent);
  const clearQueue = useBench((state) => state.clearQueue);
  const jobs = ids.map(jobById).filter((job): job is Job => !!job);
  const sections = prepList(specIndex, vehicleSpec, jobs, absent);
  const title = jobs.length === 1 ? (jobs[0]?.title ?? '') : `${jobs.length} jobs`;
  const heading = `${vehicle.short}: ${title}`;
  const [said, setSaid] = useState('');
  const timer = useRef(0);
  useEffect(() => () => window.clearTimeout(timer.current), []);

  const copy = async () => {
    window.clearTimeout(timer.current);
    setSaid('');
    try {
      await navigator.clipboard.writeText(prepMarkdown(heading, sections));
      setSaid('Copied');
    } catch {
      // The clipboard can be refused (an embedded preview, say).
      setSaid('Copy failed');
    }
    timer.current = window.setTimeout(() => setSaid(''), 2500);
  };

  return (
    <Sheet title={`Shop list: ${title}`}>
      {jobs.length > 1 && <p className="hint">{jobs.map((job) => job.title).join(' · ')}</p>}
      {sections.map((section) => (
        <fieldset key={section.kind} className="prep">
          <legend>{section.title}</legend>
          {section.items.map((item) => (
            <label key={item.text} className="choice">
              <input type="checkbox" />
              <span>
                {item.text}
                {item.jobs.length > 0 && item.jobs.length < jobs.length && <span className="cell-note">{item.jobs.join(', ')}</span>}
              </span>
            </label>
          ))}
        </fieldset>
      ))}
      <div className="actions">
        <button type="button" onClick={copy}>
          Copy checklist
        </button>
        <button type="button" className="quiet" onClick={() => void saveFiles([{ name: `${fileName(heading)}.md`, type: 'text/markdown', text: prepMarkdown(heading, sections) }])}>
          Markdown
        </button>
        <button type="button" className="quiet" onClick={() => void saveFiles([{ name: `${fileName(heading)}.csv`, type: 'text/csv', text: prepCsv(sections) }])}>
          CSV
        </button>
        {jobs.length > 1 && (
          <button
            type="button"
            className="quiet"
            onClick={() => {
              clearQueue();
              useBench.getState().close();
            }}
          >
            Clear list
          </button>
        )}
        <span className="said" role="status">
          {said}
        </span>
      </div>
      <p className="hint">Socket sizes are standard for the thread.</p>
    </Sheet>
  );
}
