import { vehicle } from '../spec';
import { symptomById, symptomsFor, useDiagnose } from '../state/diagnose';
import { useGarage } from '../state/garage';
import { useFace } from './Meter';

function Symptoms() {
  const build = useGarage((state) => state.build);
  const start = useDiagnose((state) => state.start);
  const list = symptomsFor(build);
  return (
    <section className="card" aria-labelledby="diagnose-title">
      <h2 id="diagnose-title">What’s it doing?</h2>
      {[...new Set(vehicle.symptoms.map((symptom) => symptom.system))].map((system) => (
        <div key={system}>
          <h3>{system}</h3>
          <ul className="results" role="list">
            {list
              .filter((symptom) => symptom.system === system)
              .map((symptom) => (
                <li key={symptom.id}>
                  <button type="button" className="result" onClick={() => start(symptom.id)}>
                    {symptom.title}
                  </button>
                </li>
              ))}
          </ul>
        </div>
      ))}
    </section>
  );
}

/** Find the fault: the checks to make, what each should show, and the job that fixes it. */
export function Diagnose() {
  const symptom = symptomById(useDiagnose((state) => state.id));
  const active = useDiagnose((state) => state.check);
  const found = useDiagnose((state) => state.found);
  const run = useDiagnose((state) => state.run);
  const reveal = useDiagnose((state) => state.reveal);
  const stop = useDiagnose((state) => state.stop);
  const repair = useDiagnose((state) => state.repair);
  const face = useFace();
  if (!symptom) return <Symptoms />;
  return (
    <section className="card job" aria-labelledby="symptom-title">
      <div className="card-head">
        <h2 id="symptom-title">{symptom.title}</h2>
        <button type="button" className="quiet close" aria-label="Stop looking" onClick={stop}>
          ×
        </button>
      </div>
      <ol className="checks-list" role="list">
        {symptom.checks.map((check, i) => (
          <li key={check.text}>
            <button type="button" className="result" aria-pressed={active === i} onClick={() => run(i)}>
              <span className="result-title">{check.text}</span>
              <span className="result-meta">Good: {check.good}</span>
              {active === i && (check.result || (check.mode && face)) && (
                <strong aria-live="polite">{check.result ?? `${face?.figure} ${face?.unit}`}</strong>
              )}
            </button>
          </li>
        ))}
      </ol>
      {found ? (
        <>
          <p className="job-text">{symptom.found}</p>
          <button type="button" className="next" onClick={repair}>
            Launch repair walkthrough
          </button>
        </>
      ) : (
        <div className="actions">
          <button type="button" className="quiet" onClick={reveal}>
            Show the fault
          </button>
          <button type="button" className="quiet" onClick={repair}>
            Go to the repair
          </button>
        </div>
      )}
    </section>
  );
}
