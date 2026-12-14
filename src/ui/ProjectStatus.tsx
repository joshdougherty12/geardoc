/** What the colours mean. */
export function ProjectStatus() {
  return (
    <section className="card" aria-labelledby="about-title">
      <h2 id="about-title">Colors</h2>
      <ul className="legend" role="list">
        <li>
          <span className="key key-selected" aria-hidden="true" /> Selected
        </li>
        <li>
          <span className="key key-group" aria-hidden="true" /> Its fasteners
        </li>
        <li>
          <span className="key key-target" aria-hidden="true" /> This step
        </li>
        <li>
          <span className="key key-next" aria-hidden="true" /> Next in order
        </li>
        <li>
          <span className="key key-ghost" aria-hidden="true" /> Goes back here
        </li>
      </ul>
    </section>
  );
}
