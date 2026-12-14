import { switchVehicle } from '../registry';
import { isFitted } from '../registry/build';
import { vehicles } from '../registry/catalog';
import { vehicle } from '../spec';
import { useGarage } from '../state/garage';

/** Which vehicle, and what has been done to it. */
export function Garage() {
  const build = useGarage((state) => state.build);
  const setMod = useGarage((state) => state.setMod);
  return (
    <section className="card" aria-labelledby="garage-title">
      <h2 id="garage-title">My garage</h2>
      <label className="field">
        Vehicle
        <select value={vehicle.id} onChange={(event) => switchVehicle(event.target.value)}>
          {vehicles.map((each) => (
            <option key={each.id} value={each.id}>
              {each.name}
            </option>
          ))}
        </select>
      </label>
      <ul className="mods" role="list" aria-label="Mods">
        {vehicle.mods.map((mod) => {
          const on = isFitted(vehicle, build, mod.id);
          return (
            <li key={mod.id}>
              <label>
                <span>
                  {mod.label}
                  {!on && <span className="cell-note">{mod.instead}</span>}
                </span>
                <input type="checkbox" role="switch" checked={on} onChange={(event) => setMod(mod.id, event.target.checked)} {...{ switch: '' }} />
              </label>
            </li>
          );
        })}
      </ul>
      <details className="privacy">
        <summary>Privacy</summary>
        <p>GearDoc collects nothing: no accounts, ads or tracking, and nothing is sent anywhere. The vehicle you pick and the mods you fit are kept on this device only.</p>
      </details>
    </section>
  );
}
