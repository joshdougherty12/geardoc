import { useDeferredValue, useEffect, useId, useMemo, useState } from 'react';
import { specIndex } from '../spec';
import { nodeIds } from '../sim/model';
import { searchJobs, searchParts } from '../sim/search';
import { isAbsent } from '../sim/shop';
import { useBench } from '../state/bench';
import { jobsFor, useGarage } from '../state/garage';
import { useSim } from '../state/store';

const sectionOf = (section: string) => section.split(' > ').at(-1) ?? section;

/** A job to start, with a button that puts it on the shop list. */
function JobRow({ id, title }: { id: string; title: string }) {
  const startJob = useSim((state) => state.startJob);
  const listed = useBench((state) => state.queue.has(id));
  const toggleJob = useBench((state) => state.toggleJob);
  return (
    <li className="job-row">
      <button type="button" className="result" onClick={() => startJob(id)}>
        {title}
      </button>
      <button type="button" className="quiet add" aria-pressed={listed} aria-label={`${title}: on the shop list`} onClick={() => toggleJob(id)}>
        {listed ? '✓' : '+'}
      </button>
    </li>
  );
}

/** Search the service jobs (and the part tree), and start a walkthrough. */
export function JobSearch() {
  const [query, setQuery] = useState('');
  const deferred = useDeferredValue(query);
  const startJob = useSim((state) => state.startJob);
  const select = useSim((state) => state.select);
  const focusOn = useSim((state) => state.focusOn);
  const notify = useSim((state) => state.notify);
  const inputId = useId();

  const build = useGarage((state) => state.build);
  const absent = useGarage((state) => state.absent);
  const jobs = useMemo(() => jobsFor(build), [build]);
  const sections = [...new Set(jobs.map((job) => sectionOf(job.section)))];
  const queue = useBench((state) => state.queue);
  const openSheet = useBench((state) => state.open);
  const exam = useSim((state) => state.ruleMode === 'exam');

  const jobHits = searchJobs(jobs, deferred);
  const partHits = deferred.trim().length >= 3 ? searchParts([...specIndex.parts.values()].filter((part) => !isAbsent(specIndex, { absent }, part.id)), deferred, 6) : [];

  // One polite announcement once typing pauses, not one per keystroke.
  useEffect(() => {
    if (!deferred.trim()) return;
    const timer = window.setTimeout(() => {
      notify(`${jobHits.length} job${jobHits.length === 1 ? '' : 's'} and ${partHits.length} part${partHits.length === 1 ? '' : 's'} found.`);
    }, 900);
    return () => window.clearTimeout(timer);
    // The counts follow `deferred`.
  }, [deferred]);

  return (
    <section className="card" aria-labelledby="jobs-title">
      {/* Focused when a job is closed. */}
      <h2 id="jobs-title" tabIndex={-1}>
        {exam ? 'Pick a job to be examined on' : 'Service jobs'}
      </h2>
      {queue.size > 0 && (
        <button type="button" onClick={() => openSheet({ kind: 'prep', jobs: [...queue] })}>
          Shop list for {queue.size} job{queue.size === 1 ? '' : 's'}
        </button>
      )}
      <search>
        <form
          onSubmit={(event) => {
            event.preventDefault();
            const best = jobHits[0];
            if (best) startJob(best.job.id);
          }}
        >
          <label htmlFor={inputId}>Find a job or a part</label>
          <div className="search-row">
            <input
              id={inputId}
              type="search"
              name="q"
              value={query}
              autoComplete="off"
              enterKeyHint="search"
              onChange={(event) => setQuery(event.target.value)}
            />
            <button type="submit" disabled={jobHits.length === 0}>
              Start
            </button>
          </div>
        </form>
      </search>
      {deferred.trim() && (
        <>
          {jobHits.length === 0 && partHits.length === 0 && <p>No job or part matches “{deferred.trim()}”.</p>}
          {jobHits.length > 0 && (
            <ul className="results" role="list" aria-label="Matching jobs">
              {jobHits.slice(0, 8).map(({ job }) => (
                <JobRow key={job.id} id={job.id} title={job.title} />
              ))}
            </ul>
          )}
          {partHits.length > 0 && (
            <ul className="results" role="list" aria-label="Matching parts">
              {partHits.map(({ part }) => (
                <li key={part.id}>
                  <button
                    type="button"
                    className="result"
                    onClick={() => {
                      const nodes = nodeIds(specIndex, part.id);
                      select(nodes[0] ?? part.id);
                      focusOn(nodes);
                    }}
                  >
                    <span className="result-title">{part.label}</span>
                    <span className="result-meta">Part</span>
                  </button>
                </li>
              ))}
            </ul>
          )}
        </>
      )}
      <div className="browse">
        {sections.map((section) => {
          const list = jobs.filter((job) => sectionOf(job.section) === section);
          const name = section.replace(/^Jobs: /, '');
          return (
            <details key={section} name="job-section">
              <summary>
                {name.replace(/^./, (first) => first.toUpperCase())} <span className="count">{list.length}</span>
              </summary>
              <ul className="results" role="list">
                {list.map((job) => (
                  <JobRow key={job.id} id={job.id} title={job.title} />
                ))}
              </ul>
            </details>
          );
        })}
      </div>
    </section>
  );
}
