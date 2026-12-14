

<pasted_content id="a7bc">
# Project: Interactive 3D Mechanical Disassembly & Service Simulator — 1986 Ford F-150 4WD (300 I6 / NP435)

## 1. Objective & Architecture Overview
Build a web-based, cross-platform (Windows desktop mouse/keyboard + iOS/Android touch) interactive 3D mechanical disassembly and repair simulator for a **1986 Ford F-150 Base Model** ("Bullnose" generation).
- **3D Pipeline:** Procedural, mechanically accurate geometry generated via **Blender Python (`bpy`)** scripts, exported as modular, hierarchy-preserving `.glb` / `.gltf` assets (Draco-compressed for mobile browser memory efficiency).
- **Web Frontend:** Static single-page application (**React + TypeScript + Three.js / React Three Fiber + Vite**), configured to deploy cleanly to **GitHub Pages** (`vite-plugin-singlefile` or standard relative-base static build in `/docs` or `gh-pages`).
- **Visual Style:** Clean, crisp CAD / factory shop-manual aesthetic. Use distinct flat/satin/metallic PBR colors (cast iron gray, machined steel, aluminum, brass, copper, black rubber hoses, color-coded wiring with accurate stripes, Dark Spruce Green exterior, Beige interior) with subtle edge/cavity definition—**no heavy photorealistic image textures** so geometry and fasteners remain sharp and mobile GPUs run at 60 FPS.

---

## 2. Exact Vehicle Specification (Target Configuration)
Stick strictly to this exact vehicle configuration—do NOT hallucinate EFI, A/C, or smog equipment:
- **Chassis & Body:** 1986 Ford F-150 4WD, Regular Cab, Short Bed (6.75 ft Styleside), Base Trim (painted argent/black grille, painted steel wheels, manual windows/door locks, beige vinyl bench seat, base instrument cluster). Exterior color: **Dark Spruce Green** (`#1B3B2B` satin/gloss); Interior: **Beige/Tan** (`#C2B299`).
- **Fuel System:** Dual fuel tanks (mid-ship steel/plastic tank + aft-axle steel tank), frame-mounted dual-tank selector valve, mechanical block-mounted fuel pump, hard steel fuel lines, and rubber vapor/supply jumpers.
- **Engine:** **4.9L (300 CID) Inline-6 ("Straight 6")**:
  - **Induction & Fuel:** Swapped to **1981 Carter YFA 1-barrel non-feedback mechanical carburetor** (manual/electric choke, mechanical accelerator pump, no EEC-IV feedback solenoid) on the 1-bbl intake manifold bolted to the cast-iron exhaust manifold ("log" style, bolts/studs joining intake & exhaust manifolds).
  - **Emissions:** **AIR / Smog pump deleted** (no smog pump, no diverter valve, no air injection rail into the head/manifold—ports plugged). PCV valve in valve cover routed to carb base.
  - **Ignition:** **Ford Duraspark II** conversion:
    - Blue-grommet Ignition Control Module (ICM) mounted on the driver-side inner fender apron.
    - Duraspark II magnetic-pickup distributor (curved/non-computer vacuum + mechanical advance).
    - Canister ignition coil with **horseshoe push-on connector** (`BAT` / `TACH`).
    - Accurate factory wire colors and connectors (e.g., Red/Light Green, White, Orange, Purple, Black ground, Dark Green/Yellow tach lead) routed cleanly through firewall bulkhead connectors.
  - **Accessories:** Power Steering pump (Saginaw/Ford C2 pump + brackets + high/low pressure hoses to steering gear), Power Brake vacuum booster + dual-reservoir master cylinder + proportioning valve + brake lines, Alternator (1G/2G external/internal regulator setup per 1986 spec), Starter motor (fender-mounted starter solenoid relay on passenger inner fender), water pump, mechanical fan + clutch, radiator + shroud, battery + cables. **NO Air Conditioning (no compressor, condenser, or evaporator box).**
- **Transmission:** **New Process NP435 4-Speed Manual** (cast iron case, aluminum top shift tower cover, non-synchro granny 1st gear, reverse right-and-down, hydraulic clutch slave cylinder on bellhousing).
- **Transfer Case:** **BorgWarner 1345** part-time chain-driven aluminum transfer case (mated to NP435 via 4WD extension housing), front & rear driveshafts with U-joints and slip yokes.
- **Axles & Suspension:**
  - **Front:** **Dana 44 TTB (Twin Traction Beam)** independent 4WD front axle, coil springs, radius arms, Twin-I-Beam pivot brackets, steering linkage (pitman arm, drag link, tie rods), manual locking hubs, disc brakes (calipers, rotors, spindles, wheel bearings).
  - **Rear:** **Ford 8.8-inch** solid rear axle (10-bolt stamped rear differential cover), rear leaf spring packs **with factory overload leaf springs**, U-bolts, shocks, drum brakes (backing plates, wheel cylinders, shoes, springs, drums).

---

## 3. Mandatory Research & Verification Protocol (Before Writing Code)
You have no local service manuals provided. Before generating any 3D models or service procedures:
1. Search and cross-reference **only reliable, authoritative automotive engineering sources and digitized 1980–1986 Ford factory publications** (such as *Gary's Garagemahal* digitized 1980–1986 Ford EVTM / Shop Manuals, Ford 300 I6 / 4.9L factory rebuild specs, NP435 & BorgWarner 1345 service manuals, Dana 44 TTB & Ford 8.8 factory specs).
2. Create a master engineering reference file `/docs/VEHICLE_SPEC.md` documenting:
   - Exact fastener counts, bolt sizes/heads, removal sequences, and **factory reassembly torque specs (in ft-lbs / in-lbs)** for every modeled assembly (e.g., 8 valve cover bolts, 12 rocker arm pedestal bolts, head bolt count & torque sequence, intake/exhaust manifold bolts/studs, oil pan bolts, timing cover bolts, NP435 top cover & bellhousing bolts, etc.).
   - Exact Duraspark II wiring pinouts and wire color codes.
   - Do not guess torque specs or bolt counts; if a minor bracket bolt spec is unavailable in standard manuals, explicitly flag it as `Standard Grade 5/8 fastener torque by diameter` in `VEHICLE_SPEC.md`.

---

## 4. Granularity Rules (Serviceable vs. Non-Serviceable Parts)
- **Hyper-Granular Serviceable Assemblies:** Model individual removable fasteners, gaskets, and internal serviceable components for:
  - **300 I6 Engine:** Valve cover, gasket, rocker arms, pedestals, pushrods, cylinder head, head gasket, valves/springs, intake & exhaust manifolds, Carter YFA carb (air cleaner, top horn, float bowl, mounting nuts), distributor (cap, rotor, hold-down bolt/clamp, gear), water pump, thermostat housing & thermostat, timing cover, phenolic/metal cam & crank timing gears, oil pan, oil pump & pickup tube, connecting rod caps/bolts, pistons/wrist pins, main bearing caps/bolts, crankshaft, camshaft, harmonic balancer (center bolt + pulley), flywheel/clutch pressure plate/disc/throwout bearing.
  - **NP435 Transmission & BW1345 Transfer Case:** Shifter cane & retainer, aluminum top shift tower & shift forks, PTO covers, input/output bearing retainers, mainshaft, countershaft/cluster gear, synchros (2-3, 3-4), granny 1st/reverse sliding gear, BW1345 case halves, drive chain, planetary/shift fork assembly.
  - **Chassis, Axles, Brakes & Fuel:** Front hubs, rotors, calipers, spindles, axle shafts/U-joints, TTB beams, coil springs; Rear 8.8 diff cover, ring/pinion/carrier, axle shafts (C-clips), drum brake hardware; Dual fuel tanks, straps, sending units, selector valve; Radiator, core support, fenders, hood, cab, bed.
- **Non-Serviceable / Unit-Replacement Components:** Model as accurate, externally detailed single-piece (or terminal-level) assemblies **without internal parts** for components replaced as complete units:
  - Battery, Starter motor, Alternator, Ignition Coil, Duraspark II ICM box, Power Brake Booster, Master Cylinder, Power Steering Pump, Radiator core, Fuel Pump, Shock Absorbers.

---

## 5. Core Interactive Web Application Features
1. **Dual Workspace Modes (Seamless Switch):**
   - **Full Truck / Shop Mode:** Complete 1986 F-150 in a clean virtual shop bay. Remove hood, fenders, core support, pull the 300 I6 out of the engine bay, drop the transmission/transfer case, pull axles, etc.
   - **Isolated Sub-Assembly Workbench Mode:** Click any major assembly (e.g., *300 Straight-6 Engine*, *NP435 Transmission*, *BW1345 Transfer Case*, *Carter YFA Carburetor*, *Dana 44 TTB*, *Ford 8.8 Rear Axle*) and click **"Isolate in Workbench"** to immediately inspect and tear down that assembly floating in empty space—**without** having to remove it from the truck first.
2. **Rule Mode Toggle:**
   - **Shop Manual Rules (Dependency-Enforced):** Blocks removing a part if blocking fasteners or overlapping components are still installed (e.g., cannot lift valve cover until all 8 valve cover bolts are removed; cannot pull engine until radiator, exhaust flange, bellhousing bolts, wiring/fuel lines, and motor mount nuts are disconnected). Shows a clear prompt explaining what is still blocking removal.
   - **Freeform Tear-Down Mode:** Click/tap any part or fastener to immediately remove/hide it, X-ray surrounding assemblies, or explode sub-assemblies freely.
3. **Smart Fastener & Batch-Removal UX (Desktop + Mobile Touch Friendly):**
   - Tapping/clicking an individual bolt plays a smooth quick-unscrew animation and removes it, displaying socket/wrench size and torque spec.
   - **Order-Independent Bolt Groups:** Whenever a group of bolts holds a component where exact removal sequence does not matter (e.g., 8 valve cover bolts, 22 oil pan bolts, 10 diff cover bolts), **highlight ALL bolts in that group simultaneously** on the 3D model so the user can see every fastener location, and provide a **"Remove All Highlighted Fasteners (N)"** button alongside individual click-to-remove.
   - **Order-Dependent Sequences:** For torque/warpage-sensitive sequences (e.g., cylinder head bolts, intake/exhaust manifold bolts), highlight the next recommended bolt in sequence (while still showing the group).
4. **Searchable Job Walkthrough Engine (Disassembly & Reassembly):**
   - Search bar supporting natural job queries (e.g., *"Valve cover gasket"*, *"Pull engine"*, *"Remove NP435 transmission"*, *"Head gasket replacement"*, *"Duraspark II wiring"*, *"Front wheel bearings"*, *"Rear 8.8 diff service"*).
   - Selecting a job launches an interactive **Step-by-Step Guided Walkthrough**:
     - Automatically focuses/orbits the camera to the relevant area and highlights the active parts/bolts in 3D.
     - Advances automatically as the user clicks/removes the highlighted fasteners/parts (or via Next/Prev step buttons).
     - Includes a **"Switch to Reassembly Guide"** toggle for every job that reverses the steps and **explicitly displays the verified factory torque spec (ft-lbs / in-lbs) and tightening sequence on every relevant step**.
5. **Wiring & Circuit Inspector Overlay:**
   - Dedicated toggle to isolate/highlight the **Duraspark II ignition harness, charging circuit, starter circuit, and dual-tank selector wiring** with color-coded wires, connector pinouts, and component labels.

---

## 6. Multi-Phase Modular Execution Plan
Execute this project strictly in sequential phases. Complete, verify, and test each phase before moving to the next so context stays clean and geometry never degrades into placeholders:

- **Phase 1 — Research, Engineering Spec & Repo Architecture:**
  - Verify all 1986 Ford F-150 (300 I6, 1981 Carter YFA, Blue-Grommet Duraspark II, NP435, BW1345, Dana 44 TTB, Ford 8.8 w/ overload springs) specs from authoritative sources.
  - Write `/docs/VEHICLE_SPEC.md` (fastener tables, torque specs, wiring color table, hierarchical part tree) and scaffold the Vite + React + Three.js + Blender build pipeline.
- **Phase 2 — Core Engine & Induction/Ignition (`300_i6.glb`):**
  - Build the complete 4.9L 300 I6 in Blender Python with hyper-granular internals, 1981 Carter YFA carb, log exhaust/intake manifolds, smog-delete plugs, and Duraspark II distributor/coil/ICM wiring. Validate mesh hierarchy and fastener metadata JSON.
- **Phase 3 — Drivetrain (`np435_bw1345.glb` & Axles):**
  - Build the NP435 4-speed (with internal gears, forks, aluminum top cover), BorgWarner 1345 transfer case, driveshafts, Dana 44 TTB front axle/hubs/brakes, and Ford 8.8 rear axle (with 10-bolt cover, internals, drum brakes, and leaf + overload springs).
- **Phase 4 — Chassis, Fuel System, Cab, Bed & Full-Truck Wiring (`chassis_body.glb`):**
  - Build the 1986 F-150 ladder frame, dual fuel tanks + selector valve + lines, radiator/core support, power steering & power brake booster/lines, Dark Spruce Green regular cab & 6.75ft short bed, beige bench interior, and complete engine-bay wiring harness.
- **Phase 5 — Interactive Web App, Job Walkthrough Engine & GitHub Pages Build:**
  - Build the full Three.js / React Three Fiber application with Workbench Isolation, Shop Rules vs. Freeform toggle, Batch Bolt Highlight/Removal, Searchable Disassembly/Reassembly Walkthroughs with torque specs, mobile touch optimization, and production GitHub Pages configuration.

Start with **Phase 1** now: perform your technical research, generate `/docs/VEHICLE_SPEC.md`, scaffold the repository structure, and present a concise summary of the verified specs before moving to Phase 2.
</pasted_content id="a7bc">
