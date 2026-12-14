# Phase 6 Add-On: Live Kinematic Powertrain & Drivetrain Simulator ("Slow-Mo Cutaway Mode")

(Received from the owner on 2026-12-09, during Phase 4. Kept here word for word.)

## Objective
Add a real-time, mathematically coupled **Kinematic Animation & Drivetrain Simulation Engine** to the web application so the user can toggle the engine "ON" at ultra-slow inspection speeds (**5 to 60 RPM**, defaulting to **20 RPM** with a live RPM slider and Pause/Step-Frame controls) and watch every mechanical component move in true physical synchronization—even when outer housings (valve cover, engine block, oil pan, timing cover, NP435 top cover/case, BW1345 case halves, diff cover, wheels) are hidden or removed.

## 1. Kinematic Coupling & Mechanical Timing Rules
Drive the entire simulation from a single master crankshaft angle (`crankAngle` in radians, incremented per frame by `RPM * 2π / 60 * deltaTime`) so every downstream component stays in exact mechanical lockstep:

1. **Throttle & Carburetor Linkage (Carter YFA 1-Bbl):**
   - Throttle slider / pedal input (`0%` idle to `100%` WOT, tied to RPM or manual override) rotates the throttle cable bellcrank, opens the **Carter YFA throttle butterfly plate**, actuates the **accelerator pump arm/diaphragm**, and lifts the **metering rod** inside the main jet.
2. **Engine Internals (300 CID / 4.9L Inline-6 — Firing Order `1-5-3-6-2-4`):**
   - **Crankshaft & Flywheel:** Rotates at `1.0x` `crankAngle`.
   - **Pistons & Connecting Rods (Cylinders 1–6):** True slider-crank kinematics (`y = r * cos(θ) + sqrt(L² - (r * sin(θ))²)` with connecting rod swing angle) phased at 120° crank intervals matching the `1-5-3-6-2-4` four-stroke cycle (Intake, Compression, Power, Exhaust—include optional subtle translucent combustion flash/color tint inside each cylinder on its Power stroke!).
   - **Timing Gears & Camshaft:** Crank gear drives the larger cam gear at exact **0.5x** `crankAngle` (`2:1` reduction).
   - **Valvetrain (12 Valves):** Camshaft lobes lift the **12 lifters**, **12 pushrods**, pivot the **12 rocker arms**, and compress the **12 valve springs / intake & exhaust valves** in exact `1-5-3-6-2-4` firing-order phase.
   - **Distributor & Oil Pump:** Camshaft helical gear drives the **Duraspark II distributor shaft & rotor** at **0.5x** `crankAngle` (pointing sequentially at cap terminals `1-5-3-6-2-4` right at TDC compression) and the hex oil pump drive shaft.
   - **Front Belt Drive:** Crankshaft pulley drives the V-belt(s), rotating the **water pump pulley/impeller**, **mechanical fan**, **alternator pulley**, and **power steering pump pulley** at accurate pulley diameter ratios.
3. **Ghost / Floating Internals Persistence:**
   - Removing or hiding the **engine block**, **cylinder head**, **valve cover**, **timing cover**, **oil pan**, **bellhousing**, **NP435 case**, or **BW1345 case** MUST NOT stop or hide the internal moving parts—pistons, rods, crank, cam, lifters, pushrods, rockers, gears, and shafts remain suspended in their exact spatial coordinates continuing to run in slow motion so the user has an unobstructed X-ray/cutaway view of the entire working mechanism.
4. **Clutch & NP435 4-Speed Manual Transmission:**
   - **Clutch Pedal / Fork Toggle (Engaged vs. Disengaged):** Actuates the hydraulic clutch slave cylinder pushrod, pivots the clutch fork, slides the throwout bearing into the pressure plate diaphragm fingers, and decouples the transmission input shaft from flywheel rotation when depressed.
   - **Interactive Gear Selector (`R`, `N`, `1 (Granny)`, `2`, `3`, `4`):**
     - Clicking a gear button smoothly animates the **NP435 shifter cane**, **internal shift forks**, and **sliding synchronizer sleeves / granny 1st-reverse sliding spur gear** into engagement.
     - Applies exact **NP435 factory gear ratios** to the output shaft speed relative to input shaft speed:
       - **1st (Granny):** `6.69 : 1`
       - **2nd:** `3.34 : 1`
       - **3rd:** `1.79 : 1`
       - **4th (Direct):** `1.00 : 1`
       - **Reverse:** `8.26 : 1` (reverses output shaft rotation direction)
       - **Neutral:** `0` (countershaft/cluster gear still spins with input shaft, mainshaft output stays stationary)
5. **BorgWarner 1345 Transfer Case (`2H`, `4H`, `N`, `4L` Selector):**
   - Interactive transfer case shifter control (`2H`, `4H`, `N`, `4L`).
   - Animates the internal **BW1345 shift forks**, **planetary reduction collar** (`1.00:1` High vs. `2.72:1` Low range), and **4WD lockup collar + Morse drive chain** engaging the front output shaft.
   - **2H:** Only rear driveshaft rotates.
   - **4H:** Both rear and front driveshafts rotate at `1.00x` transmission output speed.
   - **N:** Both driveshafts disconnected.
   - **4L:** Both driveshafts rotate at `2.72:1` gear reduction (higher torque, slower wheel speed).
6. **Axles, Differentials, Manual Locking Hubs & Wheels:**
   - **Rear Ford 8.8" Axle:** Rear driveshaft + U-joints rotate the pinion gear -> ring gear (`3.55:1` default) -> differential carrier -> rear axle shafts -> rear brake drums & wheels.
   - **Front Dana 44 TTB Axle & Manual Hubs:** Front driveshaft + U-joints rotate the front TTB pinion/ring gear and front axle shafts/U-joints. Include a toggle for the **front manual locking hubs (`FREE` vs. `LOCK`)** showing the outer hub dial engagement collar locking the front axle shafts to the front rotors/wheels.

## 2. UI Controls (Compact HUD Overlay — Desktop & Mobile Friendly)
Add a collapsible **"Live Simulation" control bar** that works seamlessly alongside both Full Truck Mode and Isolated Sub-Assembly Workbench Mode (e.g., if the user isolates just the NP435 transmission or just the 300 I6 engine in Workbench Mode, the simulation still drives that isolated assembly):
- **Engine Power Toggle:** `OFF` / `RUN (Slow-Mo)`
- **Speed Control:** `5 – 60 RPM` slider (default `20 RPM`) + `Step +15° Crank` button for frame-by-frame inspection.
- **Throttle & Clutch Controls:** Throttle % slider + Clutch Pedal (`Engaged` / `Pressed`) toggle.
- **Transmission Gear Buttons:** `[R] [N] [1] [2] [3] [4]` with live gear ratio readout.
- **Transfer Case & Hubs:** `[2H] [4H] [N] [4L]` selector + Front Hubs `[FREE / LOCK]` toggle.
- **Live Telemetry Readout:** Shows current Firing Cylinder (`#1`–`#6`), Stroke (`Intake / Comp / Power / Exh`), Distributor Rotor position, Transmission Output RPM, and Wheel RPM.

## 3. Implementation Steps
1. Audit mesh pivot origins across `300_i6.glb`, `np435_bw1345.glb`, and `chassis_body.glb` (updating Blender export scripts if any rotating gear/shaft/valve/piston needs its local origin aligned to its true mechanical axis of rotation/translation).
2. Implement the centralized `PowertrainKinematics` state/math hook in TypeScript so all ratios, phases, and stroke states are deterministic.
3. Build the responsive HUD overlay (compact drawer on mobile portrait/landscape, sleek floating dock on desktop) and test every gear (`R, N, 1, 2, 3, 4`), transfer case range (`2H, 4H, N, 4L`), and engine cutaway state.
