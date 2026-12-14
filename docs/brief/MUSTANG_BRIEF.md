Here's the prompt for the next car, my 69 mustang gt. # Project: Interactive 3D Mechanical Disassembly, Service & Live Kinematic Simulator — 1969 Ford Mustang GT Fastback (351W / 4-Speed Toploader)

## 1. Objective & Architecture Overview
Build a web-based, cross-platform (Windows desktop mouse/keyboard + iOS/Android touch) interactive 3D mechanical disassembly, service walkthrough, and live slow-motion kinematic simulator for a **1969 Ford Mustang GT Fastback (SportsRoof)**.
- **3D Pipeline:** Procedural, mechanically accurate geometry generated via **Blender Python (`bpy`)** scripts, exported as modular, hierarchy-preserving `.glb` / `.gltf` assets (Draco-compressed for mobile browser memory efficiency) with local origins centered on every rotating/translating mechanical axis.
- **Web Frontend:** Static single-page application (**React + TypeScript + Three.js / React Three Fiber + Vite**), configured to deploy cleanly to **GitHub Pages**.
- **Visual Style:** Crisp CAD / factory shop-manual aesthetic using distinct flat/satin/metallic PBR materials (cast iron gray, Ford Corporate Blue engine enamel, machined steel, aluminum, brass, copper, black rubber hoses, color-coded wiring with accurate factory stripes, **Ford Laser Red Pearl** metallic clearcoat exterior, **Matte Black** aero trim/stripes, **Black Leather** interior)—**no heavy photorealistic image textures** so geometry, fasteners, and moving internals remain crystal clear and mobile GPUs run at 60 FPS.

---

## 2. Exact Vehicle Specification (Target Configuration)
Stick strictly to this exact vehicle configuration:
- **Body & Exterior Trim (1969 Mustang GT Fastback / SportsRoof):**
  - Repainted **Ford Laser Red Pearl** (`#9B111E` metallic clearcoat).
  - **1969 GT Equipment Group** features: Quad headlights (outer in grille, inner in fender bezels), hood scoop with turn-signal indicators & hood twist-locks/pins, **black GT reflective C-stripe / rocker side stripes** with GT emblem, **rear window sport slats (louvers)**, **matte black pedestal rear decklid spoiler**, dual exhaust tips exiting through the rear valance, GT styled steel wheels with GT center caps, and rear quarter non-functional brake scoops.
  - **Interior:** **Black Leather** high-back bucket seats, center console, 4-speed floor shifter with T-handle reverse lockout, 3-spoke rim-blow/deluxe steering wheel, deeply recessed 4-pod gauge cluster (with tachometer/clock), under-dash A/C vents, and **Speed Control (Cruise Control)** steering wheel switches & servo/actuator assembly.
- **Engine — 1969 351 Windsor (351W 4V — "M-Code" 290 HP Spec):**
  - **Block & Rotating Assembly:** Cast-iron 9.48" deck-height 351W V8 block (`4.00" bore x 3.50" stroke`), 5 main bearing caps, forged/cast crankshaft (`3.00" main journals`), connecting rods, pistons, timing chain & sprockets (`2:1` crank-to-cam reduction), hydraulic flat-tappet camshaft.
  - **Cylinder Numbering & Firing Order:** Ford V8 numbering (**Passenger front-to-rear: `1-2-3-4`**, **Driver front-to-rear: `5-6-7-8`**); factory 351W firing order **`1-3-7-2-6-5-4-8`**; **Counterclockwise** distributor rotation.
  - **Top End & Induction:** Cast-iron 351W cylinder heads (larger valves/ports than 302), 16 hydraulic lifters, 16 pushrods, 16 stamped-steel rail/stud-mounted rocker arms, Ford Corporate Blue valve covers, cast-iron 4-barrel spread-bore intake manifold, **Autolite 4300 4-barrel carburetor (`C9ZF-C`)** with primary/secondary throttle butterflies, vacuum secondary diaphragm, choke housing, and round blue air cleaner snorkel assembly.
  - **Ignition:** Autolite single-point breaker distributor (cap, rotor, breaker points/condenser plate, vacuum advance canister), canister ignition coil mounted on intake/front head, resistor wire / primary ignition wiring, and 8 spark plug wires routed in firing-order separators.
  - **Factory Accessories (Full Loaded Spec):**
    - **Factory Air Conditioning (SelectAire):** York/Tecumseh 2-cylinder upright A/C compressor with magnetic clutch, A/C condenser in front of radiator, receiver-drier, expansion valve, under-dash evaporator/blower housing, and refrigerant hoses.
    - **Power Steering:** Ford/Thompson power steering pump, brackets, high/low pressure hoses, power steering control valve on drag link, and frame-mounted power assist slave cylinder (authentic 1969 Mustang Bendix-style power steering linkage).
    - **Power Brakes:** Vacuum power brake booster, dual-reservoir master cylinder, distribution/proportioning block, front power disc brakes (calipers, rotors, spindles), rear drum brakes.
    - **Factory Speed Control (Cruise Control):** Throttle servo bellows/actuator mounted on inner fender/firewall, vacuum dump valve at brake pedal, speed sensor/cable inline with speedometer cable, and wiring harness.
- **Transmission — Ford Toploader 4-Speed Manual (RUG Close-Ratio 351W Spec):**
  - Cast-iron main case, aluminum tailshaft housing, removable 9-bolt top cover, input shaft, cluster (counter) gear, mainshaft, 1-2 & 3-4 synchronizer hubs/sleeves/blocker rings, reverse idler gear, internal shift forks, external **3-rod shifter linkage** with floor shifter mechanism & reverse lockout T-handle, bellhousing, clutch fork, throwout bearing, pressure plate, and clutch disc.
- **Rear Axle & Suspension:**
  - **Front Suspension:** Short-long arm (SLA) coil-over-upper-control-arm Mustang front suspension, shock towers, export brace, Monte Carlo bar, strut rods, sway bar, recirculating-ball steering box.
  - **Rear Axle:** **Ford 9-inch** solid rear axle (removable dropout third member carrier with 10 retaining nuts, ring & pinion, differential carrier, 28/31-spline axle shafts), semi-elliptic leaf springs, and **1969 4-speed factory staggered rear shock absorbers** (one mounted forward of axle, one aft).

---

## 3. Mandatory Research & Verification Protocol (Before Writing Code)
You have no local service manuals provided. Before generating any 3D models or service procedures:
1. Search and cross-reference **only reliable, authoritative automotive engineering sources and digitized 1969 Ford Mustang factory publications** (1969 Ford Car Shop Manual Volumes 1–5, 1969 Mustang Electrical Assembly Manual / Wiring Diagrams, Ford 351W engine rebuild specs, Ford Toploader 4-speed manual service specs, and Ford 9-inch rear axle service specs).
2. Create a master engineering reference file `/docs/VEHICLE_SPEC.md` documenting:
   - Exact fastener counts, bolt sizes/heads, removal sequences, and **factory reassembly torque specs (in ft-lbs / in-lbs)** for every modeled assembly (valve covers, intake manifold torque sequence, cylinder head bolt torque sequence, rocker studs/nuts, oil pan bolts, harmonic balancer bolt, flywheel/pressure plate bolts, Toploader top cover & bellhousing bolts, Ford 9-inch carrier nuts & U-bolts, suspension fasteners).
   - Exact 1969 Mustang wiring color codes (ignition, charging, A/C clutch, Speed Control servo/switches).
   - Do not guess torque specs or bolt counts; flag any minor bracket fastener where factory manuals specify standard Grade 5/8 torque by diameter.

---

## 4. Granularity Rules (Serviceable vs. Non-Serviceable Parts)
- **Hyper-Granular Serviceable Assemblies:** Model individual removable fasteners, gaskets, and internal serviceable components for:
  - **351W V8 Engine:** Valve covers, gaskets, rocker arms/nuts/fulcrums, pushrods, cylinder heads, head gaskets, valves/springs, Autolite 4300 4V carb (air cleaner, air horn, primary/secondary throttle plates, floats, booster venturis, mounting nuts), 4V intake manifold, distributor (cap, rotor, points/condenser, hold-down clamp), water pump, timing cover, timing chain & sprockets, oil pan, oil pump & driveshaft, connecting rod caps/bolts, pistons/pins, main caps/bolts, crankshaft, camshaft, harmonic balancer, flywheel/clutch assembly.
  - **Ford Toploader 4-Speed:** Shifter assembly & 3 external linkage rods, 9-bolt top cover, shift forks, input bearing retainer, mainshaft, cluster gear, 1-2 & 3-4 synchronizer assemblies, reverse idler gear, extension housing.
  - **Suspension, Brakes, Steering & Ford 9" Axle:** Front hubs, rotors, calipers, spindles, upper/lower control arms, coil springs, power steering control valve & assist cylinder; Rear 9" dropout third member, ring/pinion/carrier, axle shafts, drum brakes; Body panels (hood, fenders, valance, rear window louvers, matte black spoiler, doors, interior seats/console/dash).
- **Non-Serviceable / Unit-Replacement Components:** Model as externally detailed single-piece (or terminal/hose-port-level) assemblies **without internal parts**:
  - Battery, Starter motor, Alternator, Ignition Coil, Voltage Regulator, Power Brake Booster, Master Cylinder, Power Steering Pump, A/C Compressor (serviceable magnetic clutch pulley external only), A/C Condenser/Receiver-Drier, Speed Control Servo unit, Radiator core, Fuel Pump, Shock Absorbers.

---

## 5. Core Interactive Web Application Features
1. **Dual Workspace Modes (Seamless Switch):**
   - **Full Car / Shop Mode:** Complete 1969 Mustang GT Fastback in a virtual shop bay. Remove hood, shock tower export brace, fenders, pull the 351W V8 out of the engine bay, drop the Toploader 4-speed, pull the Ford 9" third member, etc.
   - **Isolated Sub-Assembly Workbench Mode:** Click any major assembly (e.g., *351W V8 Engine*, *Ford Toploader 4-Speed*, *Autolite 4300 Carburetor*, *Ford 9-Inch Third Member*, *Front SLA Suspension & Power Steering*) and click **"Isolate in Workbench"** to work on that assembly floating in empty space—**without** having to remove it from the car first.
2. **Rule Mode Toggle:**
   - **Shop Manual Rules (Dependency-Enforced):** Blocks removing a part if blocking fasteners or overlapping components are still installed (e.g., cannot lift intake manifold until carb, distributor, thermostat housing, and all 12/16 intake bolts are removed; cannot pull engine until export brace, radiator, exhaust manifolds/pipes, bellhousing bolts, A/C & PS brackets/hoses, and motor mount nuts are disconnected). Explains clearly what is still blocking removal.
   - **Freeform Tear-Down Mode:** Click/tap any part or fastener to immediately remove/hide it, X-ray surrounding housings, or explode sub-assemblies freely.
3. **Smart Fastener & Batch-Removal UX (Desktop + Mobile Touch):**
   - Tapping/clicking an individual bolt plays a smooth quick-unscrew animation and removes it, showing socket/wrench size and torque spec.
   - **Order-Independent Bolt Groups:** Whenever a group of bolts holds a component where exact removal sequence does not matter (e.g., valve cover bolts, oil pan bolts, Toploader top cover bolts, Ford 9" carrier nuts), **highlight ALL bolts in that group simultaneously** on the 3D model so the user can see every fastener location, and provide a **"Remove All Highlighted Fasteners (N)"** button alongside individual click-to-remove.
   - **Order-Dependent Sequences:** For torque/warpage-sensitive sequences (cylinder head bolts, intake manifold bolts), highlight the next recommended bolt in factory tightening/loosening sequence while showing the full group.
4. **Searchable Job Walkthrough Engine (Disassembly & Reassembly):**
   - Search bar supporting natural job queries (e.g., *"Valve cover gaskets"*, *"Pull 351W engine"*, *"Intake manifold gasket"*, *"Toploader 4-speed rebuild"*, *"Autolite 4300 rebuild"*, *"Ford 9-inch third member"*, *"Power steering control valve"*).
   - Launches an interactive **Step-by-Step Guided Walkthrough** with automatic camera framing, 3D part highlighting, auto-advance on part/bolt removal, and a **"Switch to Reassembly Guide"** toggle that reverses the steps and **explicitly lists the verified factory torque spec (ft-lbs / in-lbs) and sequence on every relevant step**.
5. **Live Slow-Motion Kinematic Powertrain & Shifting Simulator ("Cutaway Mode"):**
   - Master **Engine Power Toggle (`OFF` / `RUN Slow-Mo`)** with an adjustable **5 – 60 RPM slider** (default **20 RPM**) and **`Step +15° Crank`** frame-by-frame button.
   - **True Mathematical Coupling:**
     - **Throttle & Autolite 4300 4V Carb + Speed Control:** Throttle slider (or Speed Control servo actuation) opens the primary throttle plates and mechanically links into the secondary throttle plates at higher throttle openings, plus actuates the accelerator pump arm.
     - **351W V8 Internals (`1-3-7-2-6-5-4-8`):** Crankshaft (`1.0x`), 8 pistons/connecting rods on 90° V-bank geometry phased to exact `1-3-7-2-6-5-4-8` four-stroke cycle (with subtle translucent combustion flash on Power stroke), timing chain & cam sprocket (`0.5x`), 16 lifters/pushrods/rockers/valves, **counterclockwise** Autolite distributor rotor & breaker points opening at each firing event, and front V-belt drive (water pump, fan, alternator, power steering pump, and A/C compressor pulley—with magnetic A/C clutch toggle engaging the compressor pistons).
     - **Ghost/Cutaway Persistence:** Removing or hiding the engine block, cylinder heads, valve covers, timing cover, oil pan, bellhousing, Toploader case, or Ford 9" housing **keeps all internal pistons, rods, crank, cam, valvetrain, gears, and shafts running in place in slow motion**.
     - **Clutch & Interactive Toploader 4-Speed Shifting (`R`, `N`, `1`, `2`, `3`, `4`):**
       - Clutch pedal toggle actuates the clutch fork and throwout bearing, decoupling input shaft rotation.
       - Clicking any gear (`R, N, 1, 2, 3, 4`) animates the floor shifter, external 3-rod linkage, internal shift forks, and synchronizer sleeves into gear, applying authentic Toploader ratios (`1st: 2.32:1`, `2nd: 1.69:1`, `3rd: 1.29:1`, `4th: 1.00:1`, `Rev: 2.32:1` reversed) down through the driveshaft, **Ford 9-inch ring & pinion (`3.25:1` / `3.50:1`)**, axle shafts, and rear wheels.
     - **Live Telemetry Readout:** Displays active Firing Cylinder (`#1`–`#8`), 4-stroke phase, Distributor rotor angle, Gear ratio, Driveshaft RPM, and Rear Wheel RPM.

---

## 6. Multi-Phase Modular Execution Plan
Execute strictly in sequential phases, validating each phase before proceeding:
- **Phase 1 — Research, Engineering Spec & Repo Architecture:** Verify all 1969 Mustang GT 351W / Toploader / Ford 9" / A/C / Speed Control specs from authoritative sources, write `/docs/VEHICLE_SPEC.md`, and scaffold the Vite + React + Three.js + Blender build pipeline.
- **Phase 2 — 351W V8 Engine, Autolite 4300 Carb & Ignition (`351w_v8.glb`):** Build the complete 351W V8 with hyper-granular internals, corporate blue valve covers, Autolite 4300 4V, point distributor, A/C compressor, PS pump, and centered local pivot origins for kinematic animation.
- **Phase 3 — Toploader 4-Speed, Ford 9-Inch Axle & SLA Suspension (`drivetrain_suspension.glb`):** Build the Toploader 4-speed (with internal gears, synchros, forks, 9-bolt top cover, and 3-rod linkage), driveshaft, Ford 9-inch dropout axle (with staggered rear shocks), front SLA suspension, power disc brakes, and Bendix power steering linkage.
- **Phase 4 — 1969 Mustang GT Fastback Body, Laser Red Pearl Paint, Interior & Wiring (`mustang_body.glb`):** Build the 1969 SportsRoof unibody/subframe, Ford Laser Red Pearl exterior, black GT side stripes, rear window louvers, matte black rear spoiler, black leather bucket-seat interior, console, Speed Control servo/switches, and full engine-bay wiring/A/C hoses.
- **Phase 5 — Interactive Web App, Job Walkthrough Engine & Live Kinematic Simulator:** Build the React Three Fiber application with Workbench Isolation, Shop Rules vs. Freeform toggle, Batch Bolt Highlight/Removal, Searchable Disassembly/Reassembly Walkthroughs with torque specs, Live Slow-Mo Kinematic Cutaway & Gear-Shifting HUD, mobile touch optimization, and GitHub Pages deployment config.
