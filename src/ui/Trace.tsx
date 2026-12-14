import { connectors, modulePinout, partsForWire, specIndex, vehicle, vehicleSpec } from '../spec';
import { circuitOfWire } from '../sim/circuits';
import { resolve } from '../sim/model';
import { isAbsent } from '../sim/shop';
import { hasMod, useGarage } from '../state/garage';
import { useMeter } from '../state/meter';
import { useSim } from '../state/store';
import { Meter } from './Meter';
import { Swatch } from './SpecDetails';

/** The circuit tracer: pick a circuit (or tap something in it) and read its wires, hoses and connectors. */
export function Trace({ meter }: { meter: boolean }) {
  const circuits = useSim((state) => state.circuits);
  const trace = useSim((state) => state.trace);
  const select = useSim((state) => state.select);
  const focusOn = useSim((state) => state.focusOn);
  const absent = useGarage((state) => state.absent);
  const choices = useMeter((state) => state.choices);
  const choose = useMeter((state) => state.choose);

  const show = (ids: string[]) => {
    if (ids.length === 0) return;
    select(ids[0] ?? null);
    focusOn(ids);
  };
  const here = (id: string) => !!resolve(specIndex, id) && !isAbsent(specIndex, { absent }, id);
  // A wire is on the truck when one of the lengths that draw it is, or when none is drawn.
  const wires = vehicleSpec.wires.filter((wire) => {
    const circuit = circuitOfWire(vehicle.circuits, wire.id);
    const parts = partsForWire(wire.id);
    return circuit && circuits.has(circuit) && (parts.length === 0 || parts.some(here));
  });
  const named = vehicle.circuits.filter((circuit) => circuits.has(circuit.id));
  const components = named.flatMap((circuit) => circuit.components).filter((component) => component.name && here(component.id));
  const hoses = circuits.has('vacuum') ? vehicleSpec.vacuumLines.filter((line) => here(line.id)) : [];
  const ends = new Set(components.map((component) => component.id));
  const plugs = connectors.filter((connector) => ends.has(`elec.${connector.ids[0]?.toLowerCase()}`));

  return (
    <section className="card" aria-labelledby="trace-title">
      <h2 id="trace-title" className="visually-hidden">
        Circuit tracer
      </h2>
      <div className="chips" role="group" aria-label="Circuit">
        {vehicle.circuits
          .filter((circuit) => circuit.components.some((component) => here(component.id)))
          .map((circuit) => (
            <button key={circuit.id} type="button" className="chip" aria-pressed={circuits.has(circuit.id)} onClick={() => trace([circuit.id])}>
              {circuit.label}
            </button>
          ))}
      </div>
      {named.map(
        (circuit) =>
          circuit.choices && (
            <div key={circuit.id} className="chips" role="group" aria-label={`${circuit.label} switch`}>
              {circuit.choices.map((each) => (
                <button
                  key={each.id}
                  type="button"
                  className="chip"
                  aria-pressed={(choices[circuit.id] ?? circuit.choices?.[0]?.id) === each.id}
                  onClick={() => choose(circuit.id, each.id)}
                >
                  {each.label}
                </button>
              ))}
            </div>
          ),
      )}
      {meter && <Meter />}
      <p className="hint">Tap a part to trace its circuit, or a test point to put a probe on it.</p>
      {wires.length > 0 && (
        <details>
          <summary>Wires</summary>
          <div className="table-wrap" role="region" tabIndex={0} aria-label="Wires">
            <table>
              <caption className="visually-hidden">Wires</caption>
              <thead>
                <tr>
                  <th scope="col">Color</th>
                  <th scope="col">Circuit</th>
                  <th scope="col">Runs</th>
                </tr>
              </thead>
              <tbody>
                {wires.map((wire) => {
                  const parts = partsForWire(wire.id).filter(here);
                  return (
                    <tr key={wire.id}>
                      <td>
                        <Swatch wire={wire} /> {wire.color}
                      </td>
                      <td>{wire.cktNo}</td>
                      <td>
                        {parts.length > 0 ? (
                          <button type="button" className="link" onClick={() => show(parts)}>
                            {wire.from} to {wire.to}
                          </button>
                        ) : (
                          `${wire.from} to ${wire.to}`
                        )}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </details>
      )}
      {hoses.length > 0 && (
        <ul className="torques" role="list" aria-label="Hoses">
          {hoses.map((line) => (
            <li key={line.id}>
              <button type="button" className="link" onClick={() => show([line.id])}>
                {line.from} to {line.to}
              </button>
              <span>{line.bore}</span>
            </li>
          ))}
        </ul>
      )}
      {circuits.has('ignition') && hasMod('duraspark2') && (
        <details>
          <summary>Module pinout</summary>
          <div className="table-wrap" role="region" tabIndex={0} aria-label="Ignition module pinout">
            <table>
              <caption className="visually-hidden">Ignition module pinout</caption>
              <thead>
                <tr>
                  <th scope="col">Plug</th>
                  <th scope="col">Module wire</th>
                  <th scope="col">Harness wire</th>
                  <th scope="col">Goes to</th>
                </tr>
              </thead>
              <tbody>
                {modulePinout.map((row) => (
                  <tr key={`${row.connector}-${row.moduleWire}`}>
                    <td>{row.connector}</td>
                    <td>{row.moduleWire}</td>
                    <td>{row.harnessWire}</td>
                    <td>{row.goesTo}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <p className="hint">This {vehicle.noun}’s conversion wiring is not documented: check colors on the {vehicle.noun}.</p>
        </details>
      )}
      {plugs.length > 0 && (
        <details>
          <summary>Connectors</summary>
          <ul className="torques" role="list">
            {plugs.map((connector) => (
              <li key={connector.ids.join()}>
                <button type="button" className="link" onClick={() => show([`elec.${connector.ids[0]?.toLowerCase()}`])}>
                  {connector.ids.join(', ')}
                </button>
                <span className="cell-note">{connector.location}</span>
              </li>
            ))}
          </ul>
        </details>
      )}
    </section>
  );
}
