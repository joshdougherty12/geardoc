import { useEffect } from 'react';
import { jobById, specIndex } from '../spec';
import { label, resolve } from '../sim/model';
import { score, useExam } from '../state/exam';
import { useSim } from '../state/store';

/** What is off, to be put back by tapping it: bolts by the group, parts one by one, in no helpful order. */
function Tray() {
  const removed = useSim((state) => state.removed);
  const carriedBy = useSim((state) => state.carriedBy);
  const fit = useExam((state) => state.fit);
  const ordering = useExam((state) => state.ordering);
  const items = new Map<string, string>();
  for (const id of removed) {
    if (carriedBy.has(id)) continue;
    const ref = resolve(specIndex, id);
    if (ref?.kind === 'member') items.set(ref.group.id, ref.group.label);
    else items.set(id, label(specIndex, id));
  }
  return (
    <>
      {ordering && <p className="job-note">Tap them in tightening order.</p>}
      <div className="chips">
        {[...items]
          .sort((a, b) => a[1].localeCompare(b[1]))
          .map(([id, name]) => (
            <button key={id} type="button" className="chip" aria-pressed={ordering === id} onClick={() => fit(id)}>
              {name}
            </button>
          ))}
      </div>
    </>
  );
}

/** The Shop Exam: the job from memory, no highlights, marked as it goes. */
export function Exam() {
  const run = useSim((state) => state.run);
  const removed = useSim((state) => state.removed);
  const exam = useExam();
  const job = jobById(run?.jobId);

  useEffect(() => {
    if (run && exam.jobId !== run.jobId) exam.begin(run.jobId);
  }, [run?.jobId]);

  if (!run || !job || exam.jobId !== run.jobId) return null;
  const close = () => {
    exam.leave();
    requestAnimationFrame(() => document.getElementById('jobs-title')?.focus());
  };
  const torque = exam.mistakes.filter((each) => each.kind === 'torque').length;
  return (
    <section className="card job" aria-labelledby="exam-title">
      <div className="card-head">
        <h2 id="exam-title">{job.title}</h2>
        <button type="button" className="quiet close" aria-label="Leave exam" onClick={close}>
          ×
        </button>
      </div>
      {exam.phase === 'done' ? (
        <>
          <p className="score">
            {score(exam.mistakes)}
            <small> / 100</small>
          </p>
          {exam.asked > 0 && (
            <p className="job-note">
              Torque: {exam.right} of {exam.asked} right
            </p>
          )}
          {exam.mistakes.length === 0 ? (
            <p>No mistakes.</p>
          ) : (
            <ul className="mistakes" role="list">
              {exam.mistakes.map((each, i) => (
                <li key={i}>{each.text}</li>
              ))}
            </ul>
          )}
          <div className="actions">
            <button type="button" onClick={() => exam.begin(job.id)}>
              Try again
            </button>
            <button type="button" className="quiet" onClick={close}>
              Done
            </button>
          </div>
        </>
      ) : exam.question ? (
        <fieldset className="prep" key={exam.question.group}>
          <legend>{exam.question.label}: what torque?</legend>
          {exam.question.options.map((option) => (
            <button key={option} type="button" className="result" onClick={() => exam.answer(option)}>
              {option}
            </button>
          ))}
        </fieldset>
      ) : (
        <>
          <p className="job-text" aria-live="polite">
            {exam.phase === 'off' ? 'Take it apart.' : 'Put it back together.'}
          </p>
          {exam.phase === 'on' && <Tray />}
          <p className="job-note">
            {removed.size} off · {exam.mistakes.length} mistake{exam.mistakes.length === 1 ? '' : 's'}
            {torque > 0 ? ` (${torque} torque)` : ''}
          </p>
          <button type="button" className="next" onClick={exam.finish}>
            {exam.phase === 'off' ? 'It’s apart' : 'It’s together'}
          </button>
        </>
      )}
    </section>
  );
}
