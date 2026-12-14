# Project Upgrade: "GearDoc" — Interactive 3D Mechanical Repair, Diagnostic & Kinematic Platform

## 1. Objective & Product Vision
Evolve the existing 3D mechanical disassembly and slow-motion kinematic web application into **GearDoc**, a modular, cross-vehicle interactive car repair and diagnostic platform built for desktop browsers (Windows/Mac) and mobile devices (iOS/Android) deployed via static hosting (GitHub Pages).

---

## 2. Modular Multi-Vehicle & Powertrain Architecture
Refactor the codebase from a single-hardcoded vehicle into a **plugin-style Vehicle & Powertrain Registry** so new vehicles, engines, carburetors, and transmissions can be dropped in cleanly without rewriting UI or kinematic logic:

1. **Decoupled Asset & Spec Registry (`/src/registry/`):**
   - Separate **Chassis Modules** (e.g., `1986_ford_f150_4wd`, `1969_ford_mustang_gt`) from **Powertrain/Sub-Assembly Modules** (e.g., `ford_300_i6`, `ford_351w_v8`, `np435_4spd`, `ford_toploader_4spd`, `bw1345_tcase`, `carter_yfa_1bbl`, `autolite_4300_4v`).
   - Each module pairs a Draco-compressed `.glb` hierarchy with a structured TypeScript/JSON manifest (`parts`, `fasteners`, `torqueSpecs`, `kinematicNodes`, `wiringCircuits`, `vacuumLines`, and `serviceJobs`).
2. **Garage & "My Build / Mods" Configurator:**
   - Add a **"My Garage" Vehicle & Swap Selector** where users choose their base vehicle and toggle real-world aftermarket swaps/modifications (e.g., on the 1986 F-150: *1981 Non-Feedback Carter YFA Swap*, *Blue-Grommet Duraspark II Conversion*, *AIR Smog Pump Delete*, *Rear Overload Springs*; on the 1969 Mustang GT: *Factory A/C*, *Speed Control*, *Rear Axle Ratio 3.25 vs. 3.50*).
   - Toggling a mod dynamically swaps the visible 3D sub-assemblies, updates the wiring/vacuum routing, and adjusts the torque specs and job walkthrough steps to match the user's exact build.

---

## 3. Core Shop-Floor & Diagnostic Feature Suite

### A. Interactive Electrical & Vacuum Circuit Tracer + Virtual Multimeter
- **Circuit Isolation Mode:** Tapping any electrical component (starter solenoid, Duraspark II ICM, ignition coil, alternator, voltage regulator, fuse block, Speed Control servo, dual-tank selector valve) or vacuum source (manifold vacuum tree, brake booster, distributor vacuum advance, PCV, A/C vacuum actuator) dims the rest of the vehicle to 10% translucent wireframe/ghost gray and illuminates the active circuit path.
- **Wire & Hose Metadata:** Highlights exact factory wire colors + stripe codes (e.g., `Red/Light Green`, `Dark Green/Yellow`), connector pinouts, ground locations, and vacuum hose inner diameters (`3/16"`, `1/4"`, `3/8"`).
- **Virtual Test Probes (Multimeter & Vacuum Gauge):**
  - Provide draggable/clickable **Red (+) and Black (-) Multimeter Probes** (Volts DC / Ohms Continuity) and a **Vacuum Gauge Tap**.
  - Touching probes to terminals/grounds displays realistic live readings (e.g., `12.6V` battery static, `14.2V` charging when engine simulation is running, `0.2 Ω` valid ground continuity, `18–20 in-Hg` steady intake vacuum at idle) that respond dynamically to ignition switch state (`OFF`, `ACC`, `RUN`, `START`) and slow-mo engine RPM.

### B. Symptom-to-Part Diagnostic Simulator
- Add a **"Troubleshoot a Symptom"** drawer with real-world mechanical & electrical fault scenarios tailored to each vehicle (e.g., *"Cranks but won't start — no spark"*, *"Grinds shifting into 2nd gear"*, *"Engine runs rough / vacuum leak"*, *"4WD front hubs won't lock"*).
- **Fault Injection Engine:** Selecting a scenario injects a realistic physical or electrical fault into the 3D simulation (e.g., open circuit in the Duraspark II pickup coil, worn 2nd-gear synchronizer blocker ring slipping in the slow-mo gearbox cutaway, torn accelerator pump diaphragm in the carb, or disconnected vacuum line).
- Guides the user to locate the fault using the Circuit Tracer / Multimeter / Slow-Mo Cutaway, and once identified, offers a one-tap **"Launch Repair Walkthrough"** button to fix it.

### C. "Bag & Tag" Printable Bolt-Map Generator
- Solving the classic DIY teardown problem of mixing up different-length bolts from timing covers, water pumps, oil pans, bellhousings, and transmission top covers:
  - For any multi-bolt cover or housing, add a **"Generate Bag & Tag Bolt Map"** button.
  - Renders a clean, high-contrast **1:1 printable SVG/PDF layout** (plus an interactive screen view) showing the bolt-hole silhouette of that specific part, numbered hole IDs, exact bolt thread/length dimensions (e.g., `#1–#4: 5/16"-18 x 1.25"`, `#5–#6: 5/16"-18 x 2.50" water jacket bolts — use thread sealant`), and reassembly torque specs so the user can print it, lay it over cardboard, and punch their real bolts straight through the matching holes.

### D. Smart Tool, Consumables & Parts List Generator
- Selecting any service job (or queueing multiple jobs in a session) automatically compiles a **Shop Prep Checklist** categorized into:
  1. **Required Hand & Torque Tools** (exact socket/wrench sizes like `1/2"`, `9/16"`, `3/4"`, torque wrench range in `in-lbs` vs. `ft-lbs`, specialty pullers like harmonic balancer puller or pickle fork).
  2. **Fluids, Sealants & Consumables** (RTV silicone, PTFE thread sealant for bolts entering coolant passages, blue/red threadlocker, gear oil weight, dielectric grease).
  3. **Gaskets & Replacement Parts** (exact gasket sets, seals, bearings, and non-serviceable replacement units).
- Include one-tap **Copy Checklist** and **Export Markdown / CSV** buttons.

### E. Vocational / "Exam & Mastery Mode" Toggle (Optional Challenge Layer)
- Alongside **Freeform Mode** and **Shop Manual Guided Mode**, add a **"Shop Exam / Blind Test" toggle**:
  - Hides step-by-step highlights and asks the user to complete a repair (e.g., *Remove and reinstall the cylinder head / intake manifold / transmission*) from memory while enforcing dependency rules, proper bolt loosening/torquing sequences, and selecting the right torque spec at reassembly, scoring accuracy and flagging missed fasteners or out-of-sequence torque steps.

---

## 4. Preserve All Existing Core Capabilities
Ensure all previously built features remain fully integrated across every vehicle in the registry:
- **Dual Workspace Modes:** Full-vehicle shop bay vs. Isolated Sub-Assembly Workbench floating in space.
- **Batch Fastener Highlighting & Removal:** Highlight all order-independent bolts simultaneously with one-tap group removal + individual click-to-unscrew animation, while preserving step-by-step sequence highlighting for torque-critical assemblies (heads, intake manifolds).
- **Disassembly & Reassembly Walkthroughs:** Searchable jobs with automatic camera framing and explicit verified factory torque specs on every reassembly step.
- **Live Slow-Motion Kinematic Cutaway (`60-120 RPM`):** Synchronized throttle/carb linkage, internal engine valvetrain/pistons/crank/distributor, clutch actuation, interactive gear shifting (`R, N, 1–4`), 4WD transfer case & locking hubs, and ghost-housing cutaway persistence.

---

## 5. Implementation Roadmap
1. **Step 1 — Registry Refactor & Garage Configurator:** Extract vehicle/powertrain definitions into `/src/registry/`, wire up the **My Build / Mods** toggle, and ensure both the 1986 Ford F-150 and 1969 Mustang GT (or whichever vehicles are currently in the repo) load seamlessly through the unified registry.
2. **Step 2 — Electrical & Vacuum Circuit Tracer + Virtual Multimeter:** Build the ghost-dimming circuit isolation shader/material override, wire/hose metadata inspector, and interactive Multimeter / Vacuum Gauge probe tool.
3. **Step 3 — "Bag & Tag" Bolt-Map SVG Generator & Tool/Parts Prep List:** Implement automatic 2D orthographic bolt-hole projection + bolt-length/torque callout sheets and per-job tool/consumable aggregators.
4. **Step 4 — Symptom-to-Part Diagnostic Scenarios & Shop Exam Mode:** Add fault injection states into the kinematic/electrical engine and build the diagnostic troubleshooting drawer and blind mastery scoring mode.
