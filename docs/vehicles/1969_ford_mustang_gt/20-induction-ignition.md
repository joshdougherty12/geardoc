## Induction, ignition, exhaust manifolds and fuel pump

Everything bolted to the top and sides of the 351W that feeds it or fires it: iron 4-barrel intake, Autolite 4300 carburetor on its 1 in spacer, round air cleaner, both exhaust manifolds, the mechanical fuel pump, the single-point distributor with its coil, leads and plugs, and the vacuum and crankcase hoses.

Four things that may surprise:

- **The 4300 has no vacuum diaphragm.** The secondary throttles are opened by a rod from the primary shaft, over the last quarter of the pedal. Above them, a sprung air valve decides how much air they get, and a small oil-type damper (the fuel itself is the oil) slows it (S2001 S2003).
- **It is three castings,** not two: air horn, main body, throttle body. The boosters hang from the air horn and the choke housing is part of the throttle body (S2003).
- **The intake has 16 fastenings.** Four more than a 302, with a tightening order of its own (S2004 S2006).
- **With air conditioning the coil moves** off the intake and onto the compressor's bracket (S2004).

### Where the sources disagree with the brief

| Subject | The brief | The sources | What the model does |
| --- | --- | --- | --- |
| Secondary throttles | Opened by a vacuum diaphragm; elsewhere in the brief, by a mechanical link | Mechanical link from about three quarters primary opening, with a spring-loaded air valve above and a hydraulic damper on it (S2001 S2003). No 4300 has a diaphragm | The mechanical link, the air valve and its damper. No diaphragm |
| Intake manifold | Spread-bore | The primary bores are 1.437 in and the secondaries 1.562 in (S2002), nearly equal, on the same four-stud pad as Ford's earlier 4-barrels (S2001) | An ordinary square-bore pad |
| Intake bolts | 12 or 16 | 16 (S2004 S2006) | 16 |
| Booster venturis | A part to take out | Cast into the air horn (S2003) | They come off with the air horn |
| Choke pull-off | Not stated | No outside pull-off: a vacuum piston inside the choke housing (S2001 S2003) | The piston |
| Coil | On the intake or the front of the head | That is a car without air conditioning. With it, on the front of the compressor bracket (S2004) | The compressor bracket |
| Carburetor number | C9ZF-C | C9ZF-9510-C is the 1969 manual-transmission 351W 4V (S2002 S2018). Its own Ford settings sheet was not found; the 1968 C8ZF-C and -D settings are used | C9ZF-C |
| Firing order | 1-3-7-2-6-5-4-8 | The same (S2004) | Agrees |

### Specifications

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.carb.spec.primary_bore` | Primary throttle bore and plate | 1.437 in | A | S2002 |
| `eng.carb.spec.secondary_bore` | Secondary throttle bore and plate | 1.562 in | A | S2002 |
| `eng.carb.spec.venturi` | Primary main venturi | 1.00 in | B | S2003 S2018 |
| `eng.carb.spec.airflow` | Rated air flow (441 for the 1968 numbers; one catalog gives C9ZF-C as 470) | 441 cfm | B | S2003 S2018 |
| `eng.carb.spec.float` | Float setting, gauge to the air horn gasket face, tolerance 1/32 (1968) | 0.812 in | B | S2003 |
| `eng.carb.spec.aux_valve` | Auxiliary inlet valve setting, tolerance 1/64 (1968) | 0.062 in | B | S2003 |
| `eng.carb.spec.vent` | Bowl vent valve clearance, tolerance 0.010 (1968) | 0.070 in | B | S2003 |
| `eng.carb.spec.pulldown` | Choke pulldown, lower edge of the plate, tolerance 0.010 (1968 C8ZF-C; -D is 0.140) | 0.120 in | B | S2003 |
| `eng.carb.spec.dechoke` | Dechoke clearance, least (1968) | 0.300 in | B | S2003 |
| `eng.carb.spec.fast_idle_cam` | Fast idle cam clearance, tolerance 0.010 (1968 C8ZF-C; -D is 0.100) | 0.090 in | B | S2003 |
| `eng.carb.spec.choke_cap` | Choke cap code (1968 C8ZF-C; -D is EX). Never more than two marks from the setting | EY | B | S2003 S2001 |
| `eng.carb.spec.pump_stem` | Accelerator pump stem height (1968) | 0.480 in | B | S2003 |
| `eng.carb.spec.pump_hole` | Pump lever hole for the rod (1968 C8ZF-C; -D is No. 1) | No. 2 | B | S2003 |
| `eng.carb.spec.pump_volume` | Pump output, ten strokes (1968) | 15–20 cc | B | S2003 |
| `eng.carb.spec.main_jet` | Primary main jet (1968 C8ZF-C) | 49F | B | S2003 |
| `eng.carb.spec.idle_jet` | Idle jet (1968) | 0.026 in | B | S2003 |
| `eng.carb.spec.power_valve` | Power valve opens, inches of mercury (1968) | 7.5–8.5 inHg | B | S2003 |
| `eng.carb.spec.mixture` | Idle mixture screws, first setting off the seat | 1-1/2 turns | B | S2001 |
| `eng.carb.spec.idle_air` | Idle air screw, first setting off the seat | 3-1/2 turns | B | S2001 |
| `eng.carb.spec.air_valve_spring` | Air valve spring wind-up, seven marks on the drum | 140 deg | B | S2001 |
| `eng.carb.spec.idle_speed` | Idle, manual transmission, lights and A/C on (tune-up tables say 675) | 650 rpm | A | S2002 |
| `eng.ign.spec.distributor` | Distributor, manual transmission: one diaphragm, one set of points | C9OF-12127-N | B | S2002 S2018 |
| `eng.ign.spec.gap` | Point gap (0.014–0.020) | 0.017 in | A | S2002 |
| `eng.ign.spec.dwell` | Dwell (26–31) | 29 deg | A | S2002 S2017 |
| `eng.ign.spec.spring` | Breaker arm tension | 17–21 oz | A | S2002 |
| `eng.ign.spec.timing` | Initial timing before top center, vacuum hose off and plugged | 6 deg | A | S2002 S2017 |
| `eng.ign.spec.centrifugal` | Centrifugal advance, crank degrees at engine speed: 0–4 at 1000, 12–16 at 1800, 14.6–19.4 at 3000, 17–22 at 4000 | 22 deg | A | S2002 |
| `eng.ign.spec.vacuum` | Vacuum advance, crank degrees: 0–3.4 at 7.4 inHg, 2–9 at 10, 11–17 at 15, 16–21 at 20 | 21 deg | A | S2002 |
| `eng.ign.spec.plug` | Spark plug: Autolite BF-32, 18 mm | BF-32 | A | S2002 S2017 |
| `eng.ign.spec.plug_gap` | Plug gap (0.032–0.036) | 0.034 in | A | S2002 S2017 |
| `eng.ign.spec.coil` | Coil C9AF-12024-B: 4.5 A engine stopped, 2.5 A idling | C9AF-12024-B | A | S2002 |
| `eng.ign.spec.end_play` | Distributor shaft end play, most | 0.035 in | B | S2004 |
| `eng.ign.spec.gear_depth` | Distributor drive gear: housing's mounting flange to the bottom of the gear | 4.03 in | B | S2004 |
| `eng.fuel_pump.spec.pressure` | Fuel pressure (4.5–5.5) | 5.0 psi | A | S2002 S2003 |
| `eng.intake.spec.spacer` | Carburetor spacer, aluminum, with the PCV nipple at the rear | 1.00 in | B | S2009 |
| `eng.air.spec.duct` | Air cleaner duct: hot air only below 75 °F, all cold above about 105 °F | 75–105 °F | B | S2003 |
| `eng.vac.spec.control_valve` | Distributor vacuum control valve: which port feeds the distributor changes with coolant heat | Three ports | A | S2005 S2003 |

### Layout the model is built on

**Engine rows** use the engine's datum: crankshaft center at the rear face of the block, +X to the car's left, front −Y, Z up. Positions read X, Y, Z.

**Carburetor rows** (`eng.carb.layout…`) use the carburetor's own frame: origin at the middle of its mounting flange's underside, same directions. The carburetor pad is tipped 4.12°, rear edge up, so that with the engine leaning back in the car the carburetor and air cleaner sit level. **Spacer, carburetor and air cleaner are all drawn in that tipped frame.** Its origin is at X 0, Y −10.44, Z 13.42 in the engine's frame.

Carburetor rows rated C were scaled off Ford's side view (S2001), taking the throttle shafts as 1.75 in apart. That makes the flange 6.27 in long, which is what a 5-5/8 in stud pattern needs, so the scale is about right. Crosswise (X) figures come from perspective views and are weaker. **Rows rated U are for drawing only.**

#### Intake and spacer

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.intake.layout.face_low` | Manifold-to-head face, lower edge, each side: X, Z. The face is at 45°, square to the head's gasket face | 3.4, 10.4 in | U | — |
| `eng.intake.layout.face_high` | The same face, upper edge, each side: X, Z | 5.6, 12.6 in | U | — |
| `eng.intake.layout.bolt_row` | Bolts between ports, and the ports' middles, each side: X, Z. Bolts are square to the face, heads up and inboard | 4.5, 11.5 in | C | S2003 |
| `eng.intake.layout.extra_bolts` | Positions 13 to 16, above a port; positions 5 to 8, at the ends under the water passages: X, Z | 5.4, 12.4; 3.6, 10.5 in | U | — |
| `eng.intake.layout.bolts_rh` | Right row, front to rear: positions 5, 13, 1, 9, 11, 3, 15, 7, at Y. Spaced to miss the engine section's ports | -20.23, -18.85, -16.66, -12.98, -11.58, -7.90, -5.71, -1.33 in | C | S2003 S2004 |
| `eng.intake.layout.bolts_lh` | Left row, front to rear: positions 6, 14, 4, 12, 10, 2, 16, 8, at Y | -19.39, -15.01, -12.82, -9.14, -7.74, -4.06, -1.87, -0.49 in | C | S2003 S2004 |
| `eng.intake.layout.ports` | Port centers in the faces, at Y: right; left. They are the engine section's: 1.50 from each bore, toward its intake valve | -18.85, -14.47, -10.09, -5.71; -15.01, -10.63, -6.25, -1.87 in | U | — |
| `eng.intake.layout.flange` | Side flange thickness; end rail thickness | 0.60, 0.50 in | U | — |
| `eng.intake.layout.end_seal` | End seals on the block's end walls: Z; Y front; Y rear | 9.6; -20.2; -0.5 in | U | — |
| `eng.intake.layout.pad` | Carburetor pad center: X, Y, Z (bolt rows' midpoint) | 0, -10.36, 12.3 in | U | — |
| `eng.intake.layout.pad_tilt` | Pad, rear edge up from the crankshaft line | 4.12 deg | U | — |
| `eng.intake.layout.pad_size` | Pad, front to rear and across | 6.5, 6.1 in | U | — |
| `eng.intake.layout.gasket` | Each carburetor gasket, thickness | 0.06 in | U | — |
| `eng.intake.layout.pcv_nipple` | PCV nipple, rear of the spacer, hose end: X, Y, Z | 0, -7.0, 13.1 in | U | — |
| `eng.intake.layout.water_outlet` | Thermostat housing pad: X, Y, Z. It faces up and forward | -1.7, -20.9, 12.2 in | C | S2003 |
| `eng.intake.layout.distributor_notch` | Notch in the front edge for the distributor, open to the front, radius | 1.2 in | U | — |
| `eng.intake.layout.vacuum_fitting` | Vacuum fitting behind the carburetor: X, Y, Z (0.5, 9.0, 28.0 in the car's frame) | 0.5, -4.0, 13.0 in | U | — |
| `eng.intake.layout.temp_sender` | Temperature sender, front, left of the distributor: X, Y, Z | 3.2, -17.6, 12.2 in | U | — |

*How it looks.* Cast iron, engine blue, about 19.5 in long. Two rows of four runners fall away from a square plenum under the pad. Dual plane: the right pair of bores feeds 1, 4, 6 and 7, the left pair 2, 3, 5 and 8 (S2003), so the runners cross at two levels. A low rib across the middle is the exhaust crossover. A water passage joins the two heads across the front and ends in the thermostat housing's pad, right of center; bending round behind the distributor, which stands in a notch just left of that. The firing order is cast in raised figures on a runner. A thin stamped baffle closes the underside.

#### Carburetor: the castings

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.carb.layout.studs` | Mounting studs, each way from center: X, Y | 2.58, 2.81 in | U | — |
| `eng.carb.layout.flange` | Flange, front to rear; thickness at the ears | 6.27, 0.55 in | C | S2001 |
| `eng.carb.layout.joint_low` | Throttle body to main body joint, Z | 0.82 in | C | S2001 |
| `eng.carb.layout.joint_high` | Main body to air horn joint, Z | 2.39 in | C | S2001 |
| `eng.carb.layout.seat` | Air cleaner seat on the air horn, Z; diameter; center Y | 3.23, 5.13, -0.1 in | C | S2001 |
| `eng.carb.layout.body_ends` | Float bowl's front face; main body's rear face, at Y | -3.93, 2.37 in | C | S2001 |
| `eng.carb.layout.body_width` | Main body, across: the bowl; the rear half | 4.6, 4.2 in | U | — |
| `eng.carb.layout.choke_horn` | Choke horn, an oval tube: center Y; length; width; top Z | -0.66, 1.44, 2.90, 4.38 in | C | S2001 |
| `eng.carb.layout.vent_tubes` | Two vent posts at the horn's front corners: X each side; Y; top Z; diameter | 1.35, -1.60, 5.10, 0.43 in | C | S2001 |
| `eng.carb.layout.power_tower` | Short tapered post ahead of the horn, over the power valve piston: X, Y, top Z | -0.3, -2.18, 4.45 in | C | S2001 |
| `eng.carb.layout.stud` | Air cleaner stud, in a boss on the horn's rear wall: Y; from Z to Z | -0.05, 4.3, 5.7 in | C | S2001 |
| `eng.carb.layout.inlet` | Fuel inlet elbow, part of the air horn: its filter port's center, X, Y, Z. The port faces down and to the left | 0.5, -4.60, 2.40 in | C | S2001 |
| `eng.carb.layout.bores` | Bore centers: X of the primaries; X of the secondaries | 0.85, 0.90 in | U | — |
| `eng.carb.layout.wells` | Two eight-sided wells in the rear of the air horn, over the secondaries: width; floor Z | 1.75, 2.68 in | C | S2001 |
| `eng.carb.layout.secondary_venturi` | Secondary main venturi | 1.25 in | U | — |
| `eng.carb.layout.booster` | Booster tube: outside diameter; from Z to Z | 0.55, 1.55, 2.80 in | U | — |
| `eng.carb.layout.spark_port` | Distributor vacuum tube, front of the throttle body: X, Y, Z of its tip | 0.4, -3.78, 0.36 in | C | S2001 |
| `eng.carb.layout.clean_air` | Choke clean-air tube, rear of the air horn: X, Y, Z of its tip | 0.9, 3.0, 2.80 in | C | S2001 |
| `eng.carb.layout.idle_air_screw` | Idle air screw, rear of the main body: X, Y, Z of its head | 0.9, 2.90, 1.55 in | C | S2001 |
| `eng.carb.layout.mixture_screws` | Idle mixture screws, front: X each side; Y, Z of the heads | 0.85, -2.6, 0.35 in | U | — |
| `eng.carb.layout.choke_cap` | Choke cap, right side, facing right: X of its face; Y; Z; diameter | -4.70, -0.70, 1.55, 2.40 in | U | — |
| `eng.carb.layout.compensator` | Hot idle compensator, between the wells at the rear: Y, Z | 1.80, 3.35 in | C | S2001 |

#### Carburetor: what moves

Angles are as seen from the **left side of the car**, front of the carburetor to the left.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.carb.layout.primary_shaft` | Primary throttle shaft: Y, Z | -0.80, 0.28 in | C | S2001 |
| `eng.carb.layout.secondary_shaft` | Secondary throttle shaft: Y, Z | 0.95, 0.28 in | C | S2001 |
| `eng.carb.layout.shaft_ends` | Throttle shafts run from X to X: primary; secondary | -2.9, 3.0; -2.75, 2.42 in | U | — |
| `eng.carb.layout.plate_closed` | Every throttle plate, closed, from flat. Primaries with the front edge up, secondaries with the rear edge up | 15 deg | C | S2001 |
| `eng.carb.layout.plate_travel` | Every throttle plate, closed to upright | 75 deg | C | S2001 |
| `eng.carb.layout.secondary_start` | Primary opening at which the secondaries start | 56 deg | B | S2001 |
| `eng.carb.layout.throttle_stud` | Ball stud on the throttle lever, where the throttle cable (`cruise.throttle_cable`) pulls: X, Y, Z, closed; 3.2, 1.5, 30.4 in the car's frame | 3.2, -1.07, 1.50 in | C | S2001 |
| `eng.carb.layout.lever_top` | Throttle lever's top; its lower tang: Y, Z | -0.95, 2.35; -0.4, -0.75 in | C | S2001 |
| `eng.carb.layout.pickup_pin` | Pickup lever, loose on the primary shaft: its rod pin, closed: X, Y, Z | 2.3, 0.11, 1.25 in | C | S2001 |
| `eng.carb.layout.secondary_pin` | Secondary lever's rod pin, closed: X, Y, Z | 2.3, 0.57, 0.19 in | C | S2001 |
| `eng.carb.layout.secondary_rod` | Secondary rod, pin to pin | 1.155 in | C | S2001 |
| `eng.carb.layout.pump_pivot` | Pump lever's pivot, a fore-and-aft pin: X, Y, Z | 1.30, -3.10, 3.13 in | C | S2001 |
| `eng.carb.layout.pump_piston` | Pump piston, vertical: X, Y; diameter; from Z to Z | 0.40, -3.30; 0.90; 0.6, 2.4 in | U | — |
| `eng.carb.layout.pump_rod_top` | Pump rod, upper pin: X, Y, Z | 2.75, -1.30, 2.93 in | C | S2001 |
| `eng.carb.layout.pump_rod_low` | Pump rod, lower pin, on the throttle lever: X, Y, Z, closed | 2.84, -1.15, 0.28 in | U | — |
| `eng.carb.layout.choke_shaft` | Choke shaft: Y, Z | -0.73, 4.09 in | C | S2001 |
| `eng.carb.layout.choke_plate` | Choke plate, an oval with a notch in its rear edge: across; front to rear | 2.62, 1.18 in | U | — |
| `eng.carb.layout.choke_rod` | Choke rod, right side, from the choke shaft down through the air horn to the choke lever: X, Y, Z of each end | -1.6, -0.75, 4.00; -2.9, -0.6, 2.00 in | U | — |
| `eng.carb.layout.air_valve_shaft` | Air valve shaft: Y, Z | 1.38, 2.68 in | C | S2001 |
| `eng.carb.layout.air_valve_plate` | Each air valve plate: across; from its shaft to the front edge; to the rear edge | 1.55, 1.05, 0.45 in | U | — |
| `eng.carb.layout.air_valve_lever` | Air valve lever's pin, left end, closed: Y, Z | 1.33, 3.04 in | U | — |
| `eng.carb.layout.damper_pivot` | Damper lever's pivot, on a post left of the horn: X, Y, Z | 1.70, 0.29, 4.05 in | C | S2001 |
| `eng.carb.layout.damper_rear` | Damper lever's rear pin, closed (its link goes down into the casting to the air valve lever): Y, Z | 1.07, 3.78 in | C | S2001 |
| `eng.carb.layout.damper_front` | Damper lever's front pin, closed, over the damper piston's rod: Y, Z | -0.60, 4.33 in | C | S2001 |
| `eng.carb.layout.damper_well` | Damper piston's well: Y; top Z; diameter | -0.58, 3.45, 0.45 in | C | S2001 |
| `eng.carb.layout.dashpot` | Throttle dashpot on its bracket at the left front: center X, Y, Z; diameter; plunger pointing rearward and up 14° | 3.05, -2.24, 1.77; 1.60 in | C | S2001 |
| `eng.carb.layout.float` | Float, two pontoons joined across the front bowl, pivot at the rear: pivot Y, Z; length | -2.1, 2.20; 1.50 in | U | — |

How each one goes. Where a link follows from two pins above, the pins were checked together: 19° of the pickup lever swings the secondary lever 74°, which is the whole stroke.

| Part | Turns about | Motion |
| --- | --- | --- |
| Primary shaft, plates and throttle lever | Primary shaft | Clockwise 0 to 75° as the pedal goes down: the cable pulls the top of the lever rearward, the front edges of the plates rise |
| Pickup lever | Primary shaft | Stays put until the primaries reach 56°, then goes with them for the last 19° |
| Secondary shaft and plates | Secondary shaft | **Counterclockwise**, the opposite way to the primaries: 0° until the primaries reach 56°, then straight up to 75° at full pedal |
| Lockout lever | Right side | With the choke on, it hooks the secondary shaft's right end and holds it shut; a warm engine lets go |
| Air valve plates | Air valve shaft | Counterclockwise 0 to 70°: the front edges drop. They follow **air flow, not the pedal**: closed below about 2500 rpm even at full throttle, open by about 4500 (speeds U) |
| Damper lever | Its pivot | Clockwise about 20° as the air valve opens; the piston rises about 0.3 in through the fuel |
| Pump lever | Its pivot | The rod lifts its left end about 0.3 in, dropping the piston about 0.2 in. The piston is pushed down by its own spring, so it may lag |
| Vent valve | With the pump lever | Held open 0.070 in at idle by the lever; shuts as the lever's inner end comes down, by about half throttle in this drawing |
| Choke plate | Choke shaft | Counterclockwise: flat when shut, front edge down and rear edge up 80° when open |
| Fast idle cam | The choke lever's shaft, right side | Turns with the choke plate; the fast idle screw rests on its steps |
| Power valve piston | Straight up and down | Up at idle vacuum, down 0.15 in (U) below about 8 in of mercury |

*How it looks.* Bare zinc-grey castings, yellowish with age. From above: a wide round ring (the air cleaner's seat) with the oval choke horn standing in its front half and two deep wells in its rear half. A flat bimetal strip lies between the wells. In front the bowl is a rounded box with the inlet elbow crossing it to the front and the pump lever running out to the left. The left side carries all the throttle linkage: a tall plated lever, the pickup arm and curved rod behind it, the dashpot ahead of it. The right side carries the black choke cap on its housing, the fast idle parts, and above them a small numbered drum on the end of the air valve shaft. The four stud ears differ: the rear two are long arms, the front two are short and tucked under the bowl.

#### Air cleaner

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.air.layout.diameter` | Body and lid, outside diameter (carburetor frame, centered at Y -0.1) | 14.0 in | U | — |
| `eng.air.layout.body_floor` | Body floor, Z. It rises to 3.9 within 5 in of the center, to clear the pump lever at wide open throttle | 2.75 in | U | — |
| `eng.air.layout.element` | Element: outside diameter, inside diameter, height | 12.0, 10.2, 2.20 in | U | — |
| `eng.air.layout.lid` | Lid, underside at the middle, Z (the vent posts stop at 5.10) | 5.25 in | U | — |
| `eng.air.layout.nut_top` | Top of the wing nut, Z | 5.80 in | U | — |
| `eng.air.layout.snorkel` | Snorkel: width, height, length beyond the body | 3.6, 2.2, 4.5 in | U | — |
| `eng.air.layout.snorkel_angle` | Snorkel points to the right of straight ahead | 45 deg | U | — |

*How it looks.* A round pan and lid in Ford corporate blue, the lid slightly domed with a stamped wing nut and a decal naming the engine and premium fuel (Ford's D-21 style). A flat snorkel reaches to the right front. On top of the snorkel sits a round vacuum motor the size of a half dollar; under it a steel tube comes up from the right exhaust manifold's shroud. A hose nipple on the pan's left front feeds the oil filler cap. With these rows the wing nut is about half an inch under the hood; **if anything touches the hood, lower `eng.intake.layout.pad`, not the hood.**

#### Distributor, coil and leads

The distributor's axis is the engine section's: `eng.layout.distributor_x`, `…_ahead`, `…_tilt` and `…_seat`. Rows here are heights along that axis from its seat on the block. **One of those rows looks wrong:** it leans the distributor 15° to the right (an estimate, U). Ford's front view of the small block reads 4° to 7° (S2003, C), and at 15° the cap runs into the thermostat housing and the heater fitting. Six degrees puts the cap where a photograph of a 351W shows it, nearly on the engine's centerline (S2004).

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.ign.layout.gear` | Drive gear, below the seat: top, bottom; diameter | 3.08, 4.03; 1.25 in | U | — |
| `eng.ign.layout.shaft_tip` | Shaft's lower end, below the seat, where it drives the oil pump's hex shaft | 4.6 in | U | — |
| `eng.ign.layout.neck` | Housing neck, seat to bowl: length, diameter | 1.7, 1.3 in | U | — |
| `eng.ign.layout.bowl` | Bowl: from, to; diameter | 1.7, 3.3; 3.7 in | U | — |
| `eng.ign.layout.weights` | Centrifugal weights: height; each pivots at radius | 2.0; 0.85 in | U | — |
| `eng.ign.layout.plates` | Fixed plate; advance plate: height | 2.45, 2.60 in | U | — |
| `eng.ign.layout.cam` | Breaker cam, eight lobes: from, to; diameter over the flats; lift (at the rubbing block: with the arm's 0.75 and 1.20 it gives the 0.017 in gap) | 2.4, 3.2; 0.85; 0.011 in | U | — |
| `eng.ign.layout.breaker_arm` | Breaker arm: pivot to rubbing block; pivot to contact | 0.75, 1.20 in | U | — |
| `eng.ign.layout.rotor` | Rotor: from, to; blade tip radius | 3.3, 4.2; 1.05 in | U | — |
| `eng.ign.layout.cap` | Cap: base, crown, tower tops; base diameter | 3.3, 4.9, 5.7; 3.5 in | U | — |
| `eng.ign.layout.towers` | Plug towers' circle, radius; 45° apart | 1.15 in | U | — |
| `eng.ign.layout.no_1` | No. 1 tower, degrees counterclockwise from the car's left, seen from above: rear, slightly toward the driver | 72 deg | C | S2003 S2004 |
| `eng.ign.layout.vacuum_can` | Vacuum can, ahead of the bowl and 10° to the driver's side: height; middle's distance from the axis; diameter; length | 2.5; 3.2; 2.1; 1.6 in | C | S2004 |
| `eng.ign.layout.coil` | Coil, upright, tower up: middle X, Y, Z; diameter; length | 5.4, -23.0, 10.2; 2.25; 4.8 in | U | — |
| `eng.ign.layout.lead_diameter` | Plug and coil leads, outside diameter (7 mm type) | 0.28 in | U | — |
| `eng.ign.layout.plug_tips` | Plug leads' ends, where they leave the boots going up (boots bent through 90°), each side: X, Z | 12.0, 5.5 in | U | — |
| `eng.ign.layout.plugs_rh` | Right plugs, 1 to 4, at Y | -17.79, -13.41, -9.03, -4.65 in | U | — |
| `eng.ign.layout.plugs_lh` | Left plugs, 5 to 8, at Y | -16.07, -11.69, -7.31, -2.93 in | U | — |
| `eng.ign.layout.bracket` | Lead separators above the rocker covers' inner edges, each side: X, Y, Z. Each stands on a bracket under the cover's middle inner bolt | 7.9, -10.4, 14.8 in | U | — |

**Cap, seen from above.** The rotor turns counterclockwise at half crank speed. Angles are counterclockwise from the car's left (+X); the car's rear is 90°, its right 180°, its front 270°.

| Tower | 1 | 3 | 7 | 2 | 6 | 5 | 4 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Angle | 72° | 117° | 162° | 207° | 252° | 297° | 342° | 27° |

| Part | Motion |
| --- | --- |
| Shaft, weights | Counterclockwise, half crank speed. At No. 1 firing top center the rotor points at 72° |
| Breaker cam and rotor | With the shaft, plus 0 to 11° more as the weights swing out (half the crank figures above) |
| Advance plate with the points and condenser | Clockwise 0 to 10.5° as the diaphragm pulls. Ford pivots it on an off-center pin; turning it about the shaft is close enough to draw |
| Breaker arm | Rides the cam: contacts shut for 29° of every 45° of shaft, then open 0.017 in |
| Vacuum advance rod | Drawn about 0.12 in into the can at full advance, swinging about 5° on its diaphragm end. It hooks to the plate 1.0 in out along the can's line and 0.55 in to its counterclockwise side, so the pull turns the plate |

**Leads.** Right bank: 1, 2, 3 and 4 leave the cap's right side, run as a flat bundle to a bracket at the middle of the right rocker cover, then fan out over the cover's outboard edge and drop to the plugs. Left bank the same with 5, 6, 7 and 8. The brackets are held by rocker cover bolts and their plastic inserts hold each lead in its own slot. On a 351W it is **3 and 4** that the right-hand insert keeps apart (S2004; on a 302 it is 7 and 8). The coil lead runs from the cap's center tower forward and left to the coil. Leads are black with straight or angled rubber boots; a cap clip stands on each side of the bowl.

*Coil.* A black upright can in a clamp band on the front of the compressor bracket, tower up, the positive terminal toward the engine. In the car's frame its top is about (5.4, −9.6, 29.0); the electrical section's `elec.layout.coil_end` should go there.

#### Exhaust manifolds

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.exh.layout.port` | Port centers on the heads, each side: X, Z. The face looks outboard and down at 45° | 9.97, 5.59 in | U | — |
| `eng.exh.layout.ports_rh` | Right ports, cylinders 1 to 4, at Y | -16.35, -11.97, -7.59, -3.21 in | U | — |
| `eng.exh.layout.ports_lh` | Left ports, cylinders 5 to 8, at Y | -17.51, -13.13, -8.75, -4.37 in | U | — |
| `eng.exh.layout.bolts` | Two bolts a port: each way from its center along the engine; and below it on the face, clear of the spark plug | 1.0, 0.8 in | U | — |
| `eng.exh.layout.flange` | Flange thickness | 0.45 in | U | — |
| `eng.exh.layout.log` | Log's center, each side: X, Z; outside diameter. It passes under the spark plugs | 11.3, 3.75; 1.8 in | U | — |
| `eng.exh.layout.outlet_rh` | Right outlet flange, facing straight down: X, Y, Z. In the car's frame, -11.0, 4.6, 16.9 | -11.0, -7.5, 1.6 in | U | — |
| `eng.exh.layout.outlet_lh` | Left outlet flange, the same; 11.0, 4.6, 16.9 in the car. It has to stay ahead of the clutch equalizer bar | 11.0, -7.5, 1.6 in | U | — |
| `eng.exh.layout.outlet` | Outlet bore; stud spacing (studs fore and aft) | 2.0, 3.2 in | U | — |
| `eng.exh.layout.pipe_stud` | Pipe studs, two a side, 7/16-14: length. The exhaust section has the nuts and what shows below the flange | 2.25 in | B | S2011 |
| `eng.exh.layout.shroud` | Hot-air shroud over the right manifold, from Y to Y | -13.0, -8.9 in | U | — |
| `eng.exh.layout.heat_chamber` | Choke heat chamber in the right manifold: X, Y, Z | -11.3, -5.8, 4.9 in | U | — |

*How it looks.* Rusty cast iron logs, four short necks each, gathering under the rear half into a two-stud flange that faces down. The right one carries a pressed steel hood over its middle, held by two of the manifold bolts, whose heads end in studs, and a small round chamber for the choke's heat tube. There is **no gasket** between manifold and head.

#### Fuel pump

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.fuel_pump.layout.body` | Pump, outboard and ahead of its pad (`eng.layout.fuel_pump_x`, `…_z`): diameter, length | 3.0, 2.6 in | U | — |
| `eng.fuel_pump.layout.bolts` | Bolts, each way from the pad's center, front and rear; and below it | 0.70, 0.20 in | U | — |
| `eng.fuel_pump.layout.arm_pivot` | Arm's pivot: X, Y, Z | 3.3, -21.75, 3.75 in | U | — |
| `eng.fuel_pump.layout.arm_tip` | Where the arm bears up against the underside of the eccentric, at rest: X, Z | 0.1, 3.6 in | U | — |
| `eng.fuel_pump.layout.arm_travel` | Arm's end, total travel up and down, once every turn of the cam | 0.50 in | U | — |
| `eng.fuel_pump.layout.inlet` | Inlet nipple, where the tank's hose ends: X, Y, Z (6.8, -9.7, 18.1 in the car's frame) | 6.8, -21.9, 1.7 in | U | — |
| `eng.fuel_pump.layout.line_size` | Steel line, outside diameter | 0.3125 in | U | — |

*How it looks.* A dull aluminum and zinc can with a domed, crimped or screwed lower half, its arm reaching through the cover to the eccentric. The steel line climbs the engine's left front, passes left of the distributor and ends at a short hose onto the fuel filter, a small plated can that screws up into the carburetor's inlet elbow.

#### Runs

| Run | Through X, Y, Z, engine frame | Outside diameter |
| --- | --- | --- |
| Steel fuel line | 4.75, -22.35, 5.7; 4.7, -22.1, 6.2; 4.45, -21.2, 7.9; 4.1, -20.5, 11.6; 3.95, -19.2, 13.0; 3.7, -17.4, 13.3; 3.1, -16.0, 13.35 | 0.31 in |
| Hose to the filter | 3.1, -16.0, 13.35; 2.0, -15.1, 14.3 (the filter's nipple; the filter screws into the carburetor's inlet) | hose 0.6 in |
| Carburetor port to control valve | 0.4, -14.2, 13.5; -0.3, -15.8, 13.55; -1.9, -17.4, 14.6; -2.5, -19.8, 15.5 (top nipple) | 0.36 in |
| Manifold to control valve | -0.2, -3.6, 12.9; -1.6, -3.4, 13.0; -3.7, -5.6, 13.0; -4.0, -10.5, 13.0; -3.7, -15.0, 13.4; -3.1, -18.0, 13.9; -2.5, -19.8, 14.1 (bottom nipple) | 0.36 in |
| Control valve to distributor | -2.2, -21.1, 14.8 (middle nipple); -1.0, -22.1, 14.2; 0.9, -23.9, 12.6; 1.4, -23.5, 11.0 | 0.36 in |
| Manifold to air cleaner | -0.2, -4.4, 13.1; -1.4, -5.1, 13.0; -3.0, -6.4, 13.2; -5.4, -7.1, 14.3; -7.4, -7.2, 15.8; -8.0, -9.4, 16.9; -7.9, -12.6, 17.9; -5.5, -16.4, 18.6 | 0.36 in |
| PCV hose | -9.5, -4.8, 13.6; -8.0, -4.7, 15.0; -4.6, -5.0, 14.5; -1.6, -5.4, 13.3; 0, -7.0, 13.1 | 0.75 in |
| Breather hose | 10.3, -15.9, 13.0 (elbow on the filler cap); 10.9, -16.2, 14.6; 9.0, -16.9, 15.8; 7.0, -17.0, 16.3; 5.8, -16.0, 16.8 | 0.86 in |
| Choke clean-air tube | 0.9, -7.6, 16.4; 0.9, -6.4, 16.25; 0.3, -4.6, 15.6; -2.0, -3.9, 15.0; -6.0, -3.6, 14.7; -9.2, -3.4, 14.2; -11.6, -3.7, 11.2; -12.5, -4.8, 7.6; -12.4, -5.6, 5.5; -11.75, -5.8, 4.85 | 0.18 in |
| Choke heat tube | -11.3, -5.8, 5.2; -11.9, -6.3, 8.0; -11.5, -7.6, 12.0; -9.7, -8.2, 14.2; -7.4, -8.7, 15.0; -6.0, -10.6, 15.1; -4.9, -11.25, 14.9 | 0.45 in, wrapped |
| Hot-air tube to the snorkel | -12.0, -11.0, 4.55; -12.0, -11.0, 8.0; -12.0, -11.2, 11.6; -11.0, -13.6, 13.6; -9.0, -16.6, 14.1; -6.9, -17.6, 15.3 | 1.9 in |

The **control valve** is a brass post about 2.5 in tall screwed into the thermostat housing at X −2.6, Y −20.5, with three nipples one above another.

### Part tree

Castings of the carburetor are drawn as aluminum; they are zinc alloy.

```parttree
eng
  eng.air | Air cleaner | - | asset:351w_induction
    eng.air.cover | Air cleaner lid | paint_ford_blue
    eng.air.element | Filter element | gasket_paper
    eng.air.tray | Air cleaner body | paint_ford_blue
    eng.air.snorkel | Snorkel with its heat valve | paint_ford_blue
    eng.air.vacuum_motor | Snorkel vacuum motor | zinc_plated | unit
    eng.air.hot_tube | Hot-air tube, manifold to snorkel | steel_stamped
    eng.air.seal | Air cleaner gasket | rubber_black | gasket
  eng.carb | Autolite 4300 carburetor | - | asset:autolite_4300_4v
    eng.carb.air_cleaner_stud | Air cleaner stud | zinc_plated | threaded
    eng.carb.fuel_filter | Fuel filter | zinc_plated | threaded
    eng.carb.choke_plate | Choke plate | brass
    eng.carb.choke_shaft | Choke shaft and lever | steel_machined
    eng.carb.choke_link | Choke rod | zinc_dichromate
    eng.carb.dampener_lever | Air valve damper lever | zinc_dichromate
    eng.carb.dampener_link | Air valve damper link | steel_machined
    eng.carb.dampener_piston | Air valve damper piston and rod | steel_machined
    eng.carb.air_valve_{rh,lh} | {Right,Left} air valve plate | aluminum_machined
    eng.carb.air_valve_spring | Air valve spring, drum and retainer | zinc_plated
    eng.carb.air_valve_shaft | Air valve shaft and lever | steel_machined
    eng.carb.idle_compensator | Hot idle compensator | zinc_plated
    eng.carb.idle_compensator_gasket | Hot idle compensator gasket | gasket_paper | gasket
    eng.carb.pump_link | Accelerator pump lever | zinc_dichromate
    eng.carb.pump_rod | Accelerator pump rod | zinc_dichromate
    eng.carb.vent_valve | Bowl vent valve and arm | steel_stamped
    eng.carb.air_horn | Air horn, with the booster venturis | aluminum_cast
    eng.carb.pump_piston | Accelerator pump piston, cup and spring | rubber_black
    eng.carb.power_piston | Power valve vacuum piston and rod | brass
    eng.carb.float_pin | Float shaft | steel_machined
    eng.carb.float | Float and lever | brass
    eng.carb.needle_seat | Fuel inlet valve and seat | brass | threaded
    eng.carb.aux_valve | Auxiliary inlet valve | brass
    eng.carb.air_horn_gasket | Air horn gasket | gasket_paper | gasket
    eng.carb.main_body | Main body and float bowl | aluminum_cast
    eng.carb.main_jet_{rh,lh} | {Right,Left} main jet | brass | threaded
    eng.carb.power_valve | Power valve | brass | threaded
    eng.carb.pump_inlet_check | Pump inlet check ball and retainer | steel_machined
    eng.carb.pump_discharge | Pump discharge needle | brass
    eng.carb.idle_air_screw | Idle air adjusting screw and spring | zinc_plated | threaded
    eng.carb.flange_gasket | Throttle body gasket | gasket_paper | gasket
    eng.carb.dashpot_plunger | Dashpot plunger | steel_machined
    eng.carb.dashpot | Throttle dashpot and bracket | zinc_dichromate | unit
    eng.carb.choke_cap | Choke thermostat cap and retainer | plastic_black
    eng.carb.choke_cap_gasket | Choke cap gasket | gasket_paper | gasket
    eng.carb.pulldown | Choke pulldown piston and lever | brass
    eng.carb.choke_lever | Choke lever and shaft, at the housing | zinc_dichromate
    eng.carb.fast_idle_cam | Fast idle cam | steel_stamped
    eng.carb.fast_idle_lever | Fast idle lever | zinc_dichromate
    eng.carb.fast_idle_screw | Fast idle adjusting screw | zinc_plated | threaded
    eng.carb.lockout_lever | Secondary lockout lever | zinc_dichromate
    eng.carb.throttle_stop | Secondary shaft lever, right end | zinc_dichromate
    eng.carb.secondary_link | Secondary throttle rod | zinc_dichromate
    eng.carb.secondary_lever | Secondary pickup lever | zinc_dichromate
    eng.carb.secondary_spring | Secondary over-travel spring | steel_machined
    eng.carb.secondary_plate_{rh,lh} | {Right,Left} secondary throttle plate | brass
    eng.carb.secondary_shaft | Secondary throttle shaft and lever | steel_machined
    eng.carb.throttle_plate_{rh,lh} | {Right,Left} primary throttle plate | brass
    eng.carb.throttle_spring | Primary throttle spring | steel_machined
    eng.carb.throttle_shaft | Primary throttle shaft and lever | steel_machined
    eng.carb.idle_screw | Idle speed screw | zinc_plated | threaded
    eng.carb.mixture_screw_{rh,lh} | {Right,Left} idle mixture screw and spring | brass | threaded
    eng.carb.throttle_body | Throttle body, with the choke housing | aluminum_cast
  eng.intake | Intake manifold | - | asset:351w_induction
    eng.intake.carb_gasket | Carburetor gasket, upper | gasket_paper | gasket
    eng.intake.spacer | Carburetor spacer, 1 in, with the PCV nipple | aluminum_cast
    eng.intake.spacer_gasket | Spacer gasket, lower | gasket_paper | gasket
    eng.intake.carb_stud_{1..4} | Carburetor stud {left front,right front,left rear,right rear} | zinc_plated | threaded
    eng.intake.vacuum_fitting | Manifold vacuum fitting, four outlets | brass | threaded
    eng.intake.temp_sender | Coolant temperature sender | brass | threaded
    eng.intake.manifold | Intake manifold | paint_ford_blue
    eng.intake.gasket_{rh,lh} | {Right,Left} intake manifold gasket | gasket_composite | gasket
    eng.intake.seal_{front,rear} | Intake manifold {front,rear} seal | gasket_cork | gasket
  eng.exh | Exhaust manifolds | - | asset:351w_induction
    eng.exh.shroud | Hot-air shroud, right manifold | steel_stamped
    eng.exh.pipe_stud_{1..4} | Exhaust pipe stud, {right front,right rear,left front,left rear} | steel_machined | threaded
    eng.exh.manifold_{rh,lh} | {Right,Left} exhaust manifold | cast_iron
  eng.fuel_pump | Fuel pump | - | asset:351w_induction
    eng.fuel_pump.filter_hose | Fuel hose, line to filter | rubber_black | hose
    eng.fuel_pump.line | Fuel line, pump to carburetor | steel_machined
    eng.fuel_pump.pump | Fuel pump | aluminum_cast | unit
    eng.fuel_pump.arm | Fuel pump arm | steel_machined
    eng.fuel_pump.gasket | Fuel pump gasket | gasket_paper | gasket
  eng.ign | Distributor, coil, leads and plugs | - | asset:351w_induction
    eng.ign.plug_wire_{1..8} | No. {1..8} spark plug lead | rubber_black | wire
    eng.ign.coil_wire | Coil high-tension lead | rubber_black | wire
    eng.ign.wire_bracket_{rh,lh} | {Right,Left} lead bracket and separator | plastic_black
    eng.ign.plug_{1..8} | No. {1..8} spark plug | steel_machined | threaded
    eng.ign.cap | Distributor cap | plastic_black
    eng.ign.rotor | Rotor | plastic_black
    eng.ign.breaker_arm | Breaker arm and spring | steel_stamped
    eng.ign.points | Breaker point set, fixed half | steel_stamped
    eng.ign.condenser | Condenser | zinc_plated
    eng.ign.breaker_plate | Advance plate | steel_stamped
    eng.ign.sub_plate | Fixed plate | steel_stamped
    eng.ign.advance_rod | Vacuum advance rod | steel_machined
    eng.ign.vacuum_advance | Vacuum advance diaphragm | zinc_dichromate
    eng.ign.cam | Breaker cam and weight plate | steel_machined
    eng.ign.weight_{1,2} | Centrifugal weight {1,2} and spring | steel_machined
    eng.ign.dist_clamp | Distributor hold-down clamp | steel_stamped
    eng.ign.shaft | Distributor shaft and drive gear | steel_machined
    eng.ign.distributor | Distributor housing | aluminum_cast
    eng.ign.dist_o_ring | Distributor oil seal ring | rubber_black | gasket
    eng.ign.vacuum_hose | Distributor vacuum hose | rubber_black | hose
    eng.ign.coil | Ignition coil | paint_satin_black | unit
    eng.ign.coil_bracket | Coil bracket and strap | steel_stamped
  eng.vac | Vacuum and crankcase hoses | - | asset:351w_induction
    eng.vac.control_valve | Distributor vacuum control valve | brass | threaded
    eng.vac.carb_port_hose | Vacuum hose, carburetor to control valve | rubber_black | hose
    eng.vac.manifold_hose | Vacuum hose, manifold to control valve | rubber_black | hose
    eng.vac.air_cleaner_hose | Vacuum hose, manifold to air cleaner | rubber_black | hose
    eng.vac.pcv_hose | PCV hose | rubber_black | hose
    eng.vac.breather_hose | Breather hose, air cleaner to oil filler cap | rubber_black | hose
    eng.vac.choke_air_tube | Choke clean-air tube | steel_machined | hose
    eng.vac.choke_heat_tube | Choke heat tube, insulated | gasket_composite | hose
```

### Fasteners

Counts marked S2006 are the piece counts of AMK's 1969 351W kit. Ford prints no torque for the carburetor's screws: draw each casting down evenly and lightly.

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `eng.air.cover.nut` | Air cleaner wing nut | 1 | Stamped wing nut | No published torque | single | B | S2012 | Finger tight. |
| `eng.air.snorkel.screw` | Snorkel screws | 2 | Hex washer head | No published torque | any | B | S2006 S2003 | |
| `eng.carb.nut` | Carburetor nuts and lock washers, on studs | 4 | 5/16 in stud (read from Ford's stand bolts); 7/16 in wrench | 12–15 ft-lb | any | C | S2003 S2004 S2006 S2012 S2015 | Four studs and four nuts in the eight-piece kit (B). The ceiling of 15 is from a 351W rebuilding book; 12–15 is Ford's 1980 figure. Snug all four, then go round crosswise. The studs go through the spacer. |
| `eng.carb.air_horn.screw` | Air horn screws | 11 | Slotted, with lock washers; the long one goes in the left rear hole | No published torque | any | B | S2003 | Disputed: 11 in the 1968 shop manual's text and parts figure; 15 in the 1966 training book's. One also holds the vent valve. |
| `eng.carb.throttle_body.screw` | Throttle body to main body screws | 6 | Slotted, with lock washers | No published torque | any | B | S2003 | They go in from underneath, so the carburetor is off the engine. |
| `eng.carb.throttle_plate_{rh,lh}.screw` | {Right,Left} primary throttle plate screws | 2 | Not published | No published torque | any | B | S2003 | Stake new screws. Close the throttle to center the plate before tightening. |
| `eng.carb.secondary_plate_{rh,lh}.screw` | {Right,Left} secondary throttle plate screws | 2 | Not published | No published torque | any | B | S2003 | Stake new screws. |
| `eng.carb.air_valve_{rh,lh}.screw` | {Right,Left} air valve plate screws | 2 | Not published | No published torque | any | B | S2003 | Stake new screws. |
| `eng.carb.choke_plate.screw` | Choke plate screws | 2 | Not published | No published torque | any | B | S2003 | Stake new screws. |
| `eng.carb.idle_compensator.screw` | Hot idle compensator screws | 2 | Not published | No published torque | any | B | S2003 | |
| `eng.carb.air_valve_spring.screw` | Air valve spring retainer screw | 1 | Not published | No published torque | single | B | S2003 | Mark the drum before loosening it: it sets the spring. |
| `eng.carb.choke_cap.screw` | Choke cap retainer screws | 3 | Not published | No published torque | any | B | S2003 S2008 | |
| `eng.carb.choke_lever.screw` | Choke lever to shaft screw and washer | 1 | Not published | No published torque | single | B | S2003 | |
| `eng.carb.lockout_lever.screw` | Secondary lockout lever shoulder screw | 1 | Shoulder screw | No published torque | single | B | S2003 | |
| `eng.carb.fast_idle_lever.nut` | Fast idle lever nut and washer | 1 | Not published | No published torque | single | B | S2003 | On the right end of the primary shaft. |
| `eng.carb.throttle_stop.nut` | Secondary shaft lever nut and washer | 1 | Not published | No published torque | single | B | S2003 | On the right end of the secondary shaft. |
| `eng.carb.secondary_link.clip` | Secondary rod clips | 2 | 1/8 in E-clip | No published torque | any | B | S2003 | One at each end. |
| `eng.carb.choke_link.clip` | Choke rod clips | 2 | 1/8 in E-clip | No published torque | any | B | S2003 | One at each end. |
| `eng.carb.dashpot.nut` | Dashpot locknut | 1 | Not published | No published torque | single | C | S2001 | Read off the side view. |
| `eng.carb.dashpot.screw` | Dashpot bracket screws | TBD | Not published | No published torque | any | U | — | One shows in the side view. |
| `eng.intake.manifold.bolt` | Intake manifold bolts and stud nuts | 16 | 5/16-18, hex; some are 2-1/4 in long, others longer | 23–25 ft-lb | sequence | B | S2004 S2006 S2014 S2016 | Disputed: 23–25 in Motor and the usual charts; 20–22 in the text of one rebuilding book, whose own sketch says 23–25; a kit seller says the original Grade 5 bolts should not go past 17. Twelve bolts and four studs with nuts. Sealing washers under the heads. |
| `eng.exh.manifold_rh.bolt` | Right exhaust manifold bolts | 8 | Hex, ramp-locking head; size not published | 18–24 ft-lb | sequence | B | S2006 S2007 S2014 S2004 | Sixteen in the kit, eight ports, two to a port. The two in the middle have studs on their heads for the shroud. |
| `eng.exh.manifold_lh.bolt` | Left exhaust manifold bolts | 8 | Hex, ramp-locking head; size not published | 18–24 ft-lb | sequence | B | S2006 S2007 S2014 S2004 | As the right side. On some engines the end bolts carry studs. |
| `eng.exh.shroud.nut` | Hot-air shroud nuts | 2 | Not published | No published torque | any | C | S2004 S2006 | On the two stud-headed manifold bolts. The kit's four pieces for this shroud are taken as the two nuts and other small parts. |
| `eng.fuel_pump.pump.bolt` | Fuel pump bolts and lock washers | 2 | 3/8-16 × 1-1/2 in, hex | 20–25 ft-lb | any | B | S2003 S2004 S2006 | Tighten alternately. |
| `eng.fuel_pump.line.nut` | Fuel line nut, at the pump | 1 | Not published; flare nut | No published torque | single | C | S2010 | |
| `eng.fuel_pump.filter_hose.clamp` | Filter hose clamps | TBD | Not published | No published torque | any | U | — | |
| `eng.vac.choke_heat_tube.nut` | Choke heat tube nut, at the choke cap | 1 | Hex tube nut | No published torque | single | C | S2001 | Read off the rear view. |
| `eng.ign.dist_clamp.bolt` | Distributor hold-down bolt and washer | 1 | Hex with lock washer; size not published | 17–25 ft-lb | single | C | S2006 S2015 | One bolt (B). The torque is Ford's 1980 figure for other engines with the same clamp. Tighten it only after the timing is set. |
| `eng.ign.points.screw` | Point set screws | 2 | Slotted pan head | No published torque | any | B | S2003 S2006 | The ground wire goes under the one farther from the contacts. |
| `eng.ign.condenser.screw` | Condenser screw | 1 | Slotted pan head | No published torque | single | B | S2003 S2006 | |
| `eng.ign.sub_plate.screw` | Fixed plate screws | 2 | Slotted | No published torque | any | B | S2003 | The ground wire goes under the one nearer the primary lead's hole. |
| `eng.ign.vacuum_advance.screw` | Vacuum advance screws | 2 | Slotted pan head | No published torque | any | B | S2003 S2006 | |
| `eng.ign.coil_bracket.bolt` | Coil bracket bolt | 1 | Hex with lock washer; size not published | Standard Grade 5/8 fastener torque by diameter | single | C | S2006 S2012 | The three-piece kit is described as a bolt, a strap screw and a nut, which makes it one of each. The kit is for the usual bracket; an A/C car's may differ. |
| `eng.ign.coil.screw` | Coil strap screw and nut | 1 | Hex washer head | No published torque | single | C | S2006 S2012 | Snug: too tight dents the can. |

The distributor cap has no screws: two spring clips hold it. The lead brackets are held by rocker cover bolts.

Threaded parts:

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `eng.ign.plug_{1..8}` | 18 mm | 15–25 ft-lb | A | S2002 S2003 | Disputed: 15–25 from Ford; Motor prints 15–20, which is inside it. Cold engine. |
| `eng.carb.air_cleaner_stud` | Not published | No published torque | U | — | |
| `eng.carb.fuel_filter` | Not published | No published torque | B | S2003 | Screws into the inlet elbow. |
| `eng.carb.needle_seat` | Not published | No published torque | B | S2003 | New gasket. |
| `eng.carb.main_jet_{rh,lh}` | Slotted | No published torque | B | S2003 | |
| `eng.carb.power_valve` | 3/8 in deep socket | No published torque | B | S2001 | |
| `eng.carb.idle_air_screw` | Slotted | Seat lightly, then 3-1/2 turns out | B | S2001 | First setting only. |
| `eng.carb.mixture_screw_{rh,lh}` | Slotted | Seat lightly, then 1-1/2 turns out | B | S2001 | First setting only. The limiter caps stop them turning far. |
| `eng.carb.idle_screw` | Slotted | No published torque | B | S2003 | Sets idle speed. |
| `eng.carb.fast_idle_screw` | Slotted | No published torque | B | S2003 | Sets fast idle speed. |
| `eng.intake.carb_stud_{1..4}` | 5/16 in; thread not published | 5–10 ft-lb | C | S2003 S2015 | Ford's 1980 figure. |
| `eng.intake.vacuum_fitting` | Pipe thread | No published torque | C | S2005 | |
| `eng.intake.temp_sender` | Pipe thread | No published torque | B | S2003 | |
| `eng.exh.pipe_stud_{1..4}` | 7/16-14 × 2-1/4 in | No published torque | B | S2011 | Into the manifold. They break off when rusty. |
| `eng.vac.control_valve` | Pipe thread | 15–18 ft-lb | B | S2003 | Into the thermostat housing, below the water line: drain some coolant first. |

```seq
group: eng.intake.manifold.bolt
positions: right bank, front to rear: 5, 13, 1, 9, 11, 3, 15, 7; left bank, front to rear: 6, 14, 4, 12, 10, 2, 16, 8.
tighten: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16
steps: 15–17 ft-lb | 23–25 ft-lb | Again after the engine has run hot, 23–25 ft-lb
```

```seq
group: eng.exh.manifold_rh.bolt
positions: 1 to 8 from the front.
tighten: 4, 5, 3, 6, 2, 7, 1, 8
steps: Snug | 18–24 ft-lb
```

```seq
group: eng.exh.manifold_lh.bolt
positions: 1 to 8 from the front.
tighten: 4, 5, 3, 6, 2, 7, 1, 8
steps: Snug | 18–24 ft-lb
```

The intake order is the 351W's own (S2004). For the exhaust Ford says only to work from the center out (S2003); the numbers spell that out.

### Vacuum hoses

From Ford's 1969 diagram for the 351 with Imco and air conditioning (S2005), where each hose carries a colored stripe. The power brake hose, the A/C's and the speed control's all start at the manifold vacuum fitting and belong to those sections.

| Vac ID | From | To | Inside diameter | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `eng.vac.carb_port_hose` | Carburetor, front tube (yellow stripe) | Distributor vacuum control valve, top port | Not published | A | S2005 |
| `eng.vac.manifold_hose` | Manifold vacuum fitting (red stripe) | Distributor vacuum control valve, bottom port | Not published | A | S2005 |
| `eng.ign.vacuum_hose` | Distributor vacuum control valve, middle port, marked D (green stripe) | Distributor diaphragm | Not published | A | S2005 S2003 |
| `eng.vac.air_cleaner_hose` | Manifold vacuum fitting (blue stripe) | Snorkel vacuum motor | Not published | A | S2005 |
| `eng.vac.pcv_hose` | PCV valve, right rocker cover | Rear nipple of the carburetor spacer | Not published | B | S2009 S2003 |
| `eng.vac.breather_hose` | Air cleaner body | Oil filler cap, left rocker cover | Not published | B | S2003 |
| `eng.vac.choke_air_tube` | Carburetor, rear tube (filtered air) | Heat chamber, right exhaust manifold | Not published | B | S2003 |
| `eng.vac.choke_heat_tube` | Heat chamber, right exhaust manifold | Choke cap | Not published | B | S2003 |

**What the control valve does.** Cold or warm, it joins the top and middle ports: the distributor gets carburetor vacuum, none at idle. Overheating at idle, it joins bottom and middle: full manifold vacuum advances the spark, the idle rises and the fan turns faster.

### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `eng.air` | `eng.air.cover.nut eng.vac.air_cleaner_hose eng.vac.breather_hose` | — | The wing nut holds the whole air cleaner on the carburetor; two hoses end on it | B | S2003 |
| `eng.air.element` | `eng.air.cover` | — | Under the lid | B | S2003 |
| `eng.air.tray` | `eng.air.element eng.vac.air_cleaner_hose eng.vac.breather_hose eng.air.hot_tube` | `eng.air.snorkel eng.air.vacuum_motor eng.air.seal` | Lifts off the carburetor with the snorkel on it | B | S2003 |
| `eng.air.seal` | `eng.air.tray` | — | Under the body | U | — |
| `eng.carb` | `eng.air.tray eng.fuel_pump.filter_hose eng.vac.carb_port_hose eng.vac.choke_air_tube eng.vac.choke_heat_tube in the truck: cruise.throttle_cable` | — | Carburetor off the engine: air cleaner, throttle cable, fuel hose, distributor vacuum hose and both choke tubes first | B | S2003 |
| `eng.carb.nut` | `eng.air.tray` | — | Under the air cleaner | B | S2003 |
| `eng.carb.fuel_filter` | `eng.fuel_pump.filter_hose` | — | The hose is clamped to it | B | S2003 |
| `eng.carb.choke_cap` | `eng.vac.choke_heat_tube` | — | The heat tube screws into it | B | S2003 |
| `eng.carb.choke_cap_gasket` | `eng.carb.choke_cap` | — | Under the cap | B | S2003 |
| `eng.carb.pulldown` | `eng.carb.choke_cap` | — | Inside the choke housing | B | S2003 |
| `eng.carb.choke_lever` | `eng.carb.pulldown eng.carb.choke_link` | — | Its shaft is screwed to the piston's lever | B | S2003 |
| `eng.carb.choke_plate.screw` | `in the truck: eng.air.tray` | — | Inside the choke horn | B | S2003 |
| `eng.carb.choke_shaft` | `eng.carb.choke_plate eng.carb.choke_link` | — | The plate is screwed to it | B | S2003 |
| `eng.carb.dampener_piston` | `eng.carb.dampener_lever` | — | Hangs from the lever | B | S2003 |
| `eng.carb.dashpot_plunger` | `eng.carb.dashpot` | — | Inside the dashpot | B | S2003 |
| `eng.carb.dashpot` | — | `eng.carb.dashpot_plunger` | The plunger is part of it | B | S2003 |
| `eng.carb.air_valve_shaft` | `eng.carb.air_valve_{rh,lh} eng.carb.air_valve_spring eng.carb.dampener_link` | — | The plates are screwed to it and the spring is wound on its end | B | S2003 |
| `eng.carb.idle_compensator_gasket` | `eng.carb.idle_compensator` | — | Under the compensator | B | S2003 |
| `eng.carb.air_horn.screw` | `in the truck: eng.air.tray` | — | Under the air cleaner | B | S2003 |
| `eng.carb.air_horn` | `eng.carb.fuel_filter eng.carb.pump_rod eng.carb.choke_link` | `eng.carb.air_cleaner_stud eng.carb.choke_plate eng.carb.choke_shaft eng.carb.dampener_lever eng.carb.dampener_link eng.carb.dampener_piston eng.carb.air_valve_rh eng.carb.air_valve_lh eng.carb.air_valve_spring eng.carb.air_valve_shaft eng.carb.idle_compensator eng.carb.idle_compensator_gasket eng.carb.pump_link eng.carb.vent_valve` | Two rods tie it to the parts below. The choke and air valve lift off with it; the pump and floats, which hang from it, are then taken off one by one | B | S2003 |
| `eng.carb.air_horn_gasket` | `eng.carb.air_horn` | — | Under the air horn | B | S2003 |
| `eng.carb.float_pin` | `eng.carb.air_horn` | — | Under the air horn | B | S2003 |
| `eng.carb.float` | `eng.carb.float_pin` | — | Hangs on its shaft | B | S2003 |
| `eng.carb.needle_seat` | `eng.carb.float` | — | Behind the float | B | S2003 |
| `eng.carb.aux_valve` | `eng.carb.float` | — | Behind the float | B | S2003 |
| `eng.carb.pump_piston` | `eng.carb.air_horn eng.carb.pump_link` | — | Hangs from the pump lever through the air horn | B | S2003 |
| `eng.carb.power_piston` | `eng.carb.air_horn` | — | In the underside of the air horn | B | S2003 |
| `eng.carb.main_jet_{rh,lh}` | `eng.carb.air_horn` | — | In the bottom of the bowl | B | S2003 |
| `eng.carb.power_valve` | `eng.carb.air_horn` | — | In the bottom of the bowl | B | S2003 |
| `eng.carb.pump_inlet_check` | `eng.carb.air_horn` | — | In the bottom of the pump well | B | S2003 |
| `eng.carb.pump_discharge` | `eng.carb.air_horn` | — | Under the air horn | B | S2003 |
| `eng.carb.throttle_body.screw` | `in the truck: eng.carb.nut` | — | Reached from underneath | B | S2003 |
| `eng.carb.throttle_body` | `eng.carb.pump_rod eng.carb.choke_link` | — | Two rods tie it to the air horn | B | S2003 |
| `eng.carb.main_body` | `eng.carb.air_horn eng.carb.throttle_body.screw` | — | Between the other two castings | B | S2003 |
| `eng.carb.flange_gasket` | `eng.carb.main_body` | — | Between the main body and the throttle body | B | S2003 |
| `eng.carb.throttle_plate_{rh,lh}.screw` | `eng.carb.main_body` | — | In the bores, reached from above with the main body off | B | S2003 |
| `eng.carb.secondary_plate_{rh,lh}.screw` | `eng.carb.main_body` | — | In the bores, reached from above with the main body off | B | S2003 |
| `eng.carb.throttle_shaft` | `eng.carb.throttle_plate_{rh,lh} eng.carb.fast_idle_lever eng.carb.secondary_link` | `eng.carb.secondary_lever eng.carb.throttle_spring eng.carb.secondary_spring eng.carb.idle_screw` | The plates are screwed to it and it slides out to the left | B | S2003 |
| `eng.carb.secondary_shaft` | `eng.carb.secondary_plate_{rh,lh} eng.carb.secondary_link eng.carb.throttle_stop` | — | The plates are screwed to it | B | S2003 |
| `eng.intake.carb_gasket` | `eng.carb` | — | Under the carburetor | B | S2003 |
| `eng.intake.spacer` | `eng.carb eng.vac.pcv_hose` | — | Under the carburetor; the PCV hose ends on it | B | S2009 |
| `eng.intake.spacer_gasket` | `eng.intake.spacer` | — | Under the spacer | B | S2009 |
| `eng.intake.carb_stud_{1..4}` | `eng.carb` | — | The carburetor sits on it | B | S2006 |
| `eng.intake` | `eng.air.tray eng.intake.manifold.bolt eng.ign.distributor eng.ign.plug_wire_{1..8} eng.fuel_pump.filter_hose eng.vac.pcv_hose eng.vac.choke_air_tube eng.vac.choke_heat_tube eng.cool.bypass_hose in the truck: cooling.upper_hose cooling.heater_hose_intake cruise.throttle_cable brakes.vacuum_hose cruise.hose_supply_1 ac.vacuum_hose_tank elec.harness.gauge_w39_engine` | `eng.carb eng.cool.thermostat_housing eng.cool.thermostat eng.cool.thermostat_gasket eng.cool.heater_fitting eng.vac.control_valve eng.vac.carb_port_hose eng.vac.manifold_hose` | The manifold lifts off with the carburetor and thermostat housing on it. The distributor stands in its front edge, so it comes out first | B | S2003 |
| `eng.intake.manifold` | `eng.air.tray eng.ign.distributor eng.ign.plug_wire_{1..8} eng.fuel_pump.filter_hose eng.vac.pcv_hose eng.vac.choke_air_tube eng.vac.choke_heat_tube eng.cool.bypass_hose in the truck: cooling.upper_hose cooling.heater_hose_intake cruise.throttle_cable brakes.vacuum_hose cruise.hose_supply_1 ac.vacuum_hose_tank elec.harness.gauge_w39_engine` | `eng.carb eng.intake.carb_gasket eng.intake.spacer eng.intake.spacer_gasket eng.intake.carb_stud_{1..4} eng.intake.vacuum_fitting eng.intake.temp_sender eng.cool.thermostat_housing eng.cool.thermostat eng.cool.thermostat_gasket eng.cool.heater_fitting eng.vac.control_valve eng.vac.carb_port_hose eng.vac.manifold_hose` | The manifold lifts off with the carburetor and thermostat housing on it. The distributor stands in its front edge, so it comes out first | B | S2003 |
| `eng.intake.gasket_{rh,lh}` | `eng.intake.manifold` | — | Under the manifold | B | S2003 |
| `eng.intake.seal_{front,rear}` | `eng.intake.manifold` | — | Under the manifold | B | S2003 |
| `eng.exh` | `eng.air.hot_tube eng.vac.choke_air_tube eng.vac.choke_heat_tube eng.exh.shroud eng.exh.manifold_rh.bolt eng.exh.manifold_lh.bolt in the truck: exhaust.inlet_pipe.flange_nut_rh exhaust.inlet_pipe.flange_nut_lh` | — | Both manifolds: air cleaner tube, choke tubes, shroud, pipe nuts and every bolt first | B | S2003 |
| `eng.exh.shroud` | `eng.air.hot_tube` | — | The tube to the snorkel sits on it | B | S2003 |
| `eng.exh.manifold_rh` | `eng.exh.shroud eng.vac.choke_air_tube eng.vac.choke_heat_tube in the truck: exhaust.inlet_pipe.flange_nut_rh` | `eng.exh.pipe_stud_1 eng.exh.pipe_stud_2` | The shroud and both choke tubes are on the right manifold; the pipe is bolted under it | B | S2003 |
| `eng.exh.manifold_lh` | `in the truck: exhaust.inlet_pipe.flange_nut_lh` | `eng.exh.pipe_stud_3 eng.exh.pipe_stud_4` | The pipe is bolted under it | B | S2003 |
| `eng.fuel_pump` | `eng.fuel_pump.pump.bolt eng.fuel_pump.filter_hose in the truck: fuel.pump_hose` | — | Two bolts, the line and the hose from the tank | B | S2003 |
| `eng.fuel_pump.pump` | `eng.fuel_pump.line in the truck: fuel.pump_hose` | `eng.fuel_pump.arm` | The line screws into it and the hose from the tank is clamped to it | B | S2003 |
| `eng.fuel_pump.arm` | `eng.fuel_pump.pump` | — | Part of the pump | B | S2003 |
| `eng.fuel_pump.gasket` | `eng.fuel_pump.pump` | — | Behind the pump | B | S2003 |
| `eng.fuel_pump.line` | `eng.fuel_pump.filter_hose` | — | The hose joins it to the filter | B | S2004 |
| `eng.ign.plug_{1..8}` | `eng.ign.plug_wire_{1..8}` | — | The lead's boot is on the plug | B | S2003 |
| `eng.ign.wire_bracket_rh` | `eng.ign.plug_wire_{1..4}` | — | The leads run through it | B | S2004 |
| `eng.ign.wire_bracket_lh` | `eng.ign.plug_wire_{5..8}` | — | The leads run through it | B | S2004 |
| `eng.ign.cap` | — | `eng.ign.plug_wire_{1..8} eng.ign.coil_wire` | Two clips. The leads come away with it: on the car the cap is laid aside with them still on | B | S2003 |
| `eng.ign.rotor` | `eng.ign.cap` | — | Under the cap | B | S2003 |
| `eng.ign.breaker_arm` | `eng.ign.rotor` | — | Under the rotor | B | S2003 |
| `eng.ign.points` | `eng.ign.breaker_arm` | — | The arm pivots on it; the two come out as one set | B | S2003 |
| `eng.ign.points.screw` | `eng.ign.rotor` | — | Under the rotor | B | S2003 |
| `eng.ign.condenser` | `eng.ign.rotor` | — | Under the rotor | B | S2003 |
| `eng.ign.condenser.screw` | `eng.ign.rotor` | — | Under the rotor | B | S2003 |
| `eng.ign.vacuum_advance` | `eng.ign.vacuum_hose eng.ign.rotor` | `eng.ign.advance_rod` | Its rod hooks to the plate under the rotor | B | S2003 |
| `eng.ign.advance_rod` | `eng.ign.vacuum_advance` | — | Part of the diaphragm | B | S2003 |
| `eng.ign.breaker_plate` | `eng.ign.points eng.ign.condenser eng.ign.vacuum_advance` | — | The points, condenser and diaphragm rod are on it | B | S2003 |
| `eng.ign.sub_plate` | `eng.ign.breaker_plate` | — | Under the advance plate | B | S2003 |
| `eng.ign.sub_plate.screw` | `eng.ign.breaker_plate` | — | Under the advance plate | B | S2003 |
| `eng.ign.cam` | `eng.ign.sub_plate` | — | Comes up off the shaft through the plates | B | S2003 |
| `eng.ign.weight_{1,2}` | `eng.ign.cam` | — | Under the cam's plate | B | S2003 |
| `eng.ign.distributor` | `eng.ign.cap eng.ign.dist_clamp eng.ign.vacuum_hose in the truck: elec.harness.ign_points` | `eng.ign.rotor eng.ign.breaker_arm eng.ign.points eng.ign.condenser eng.ign.breaker_plate eng.ign.sub_plate eng.ign.vacuum_advance eng.ign.advance_rod eng.ign.cam eng.ign.weight_{1,2} eng.ign.shaft eng.ign.dist_o_ring` | Cap, hose and clamp off; the distributor lifts out whole, turning as its gear unmeshes | B | S2003 |
| `eng.ign.shaft` | `eng.ign.weight_{1,2} eng.ign.distributor` | — | Comes out of the bottom of the housing once the gear is off | B | S2003 |
| `eng.ign.dist_o_ring` | `eng.ign.distributor` | — | Around the housing's shank | B | S2003 |
| `eng.ign.coil` | `eng.ign.coil_wire in the truck: elec.harness.ign_w16_coil elec.harness.ign_points` | — | The lead plugs into it and two wires are on its studs | U | — |
| `eng.ign.coil_bracket` | `eng.ign.coil` | — | The coil is strapped into it | U | — |

### Supplies

| Supply ID | When | Kind | Item | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `ign_intake_gaskets` | `eng.intake eng.intake.manifold` | part | Intake gasket set: two sides, two end seals | B | S2003 |
| `ign_intake_sealer` | `eng.intake.seal_{front,rear}` | sealant | Non-hardening sealer where the end seals meet the side gaskets and the heads, four places | B | S2003 |
| `ign_intake_adhesive` | `eng.intake.seal_{front,rear}` | sealant | Contact adhesive, to hold the end seals to the block | B | S2003 |
| `ign_intake_coolant` | `eng.intake eng.intake.manifold` | fluid | Coolant, to refill after the manifold has been off | B | S2003 |
| `ign_exh_grease` | `eng.exh.manifold_{rh,lh}` | sealant | Graphite grease on the mating face; no gasket | B | S2003 |
| `ign_pump_gasket` | `eng.fuel_pump.pump` | part | Fuel pump gasket | B | S2003 |
| `ign_pump_sealer` | `eng.fuel_pump.gasket` | sealant | Oil-resistant sealer on both sides of the gasket | B | S2003 |
| `ign_carb_kit` | `eng.carb.air_horn` | part | Autolite 4300 overhaul kit: gaskets, pump cup, inlet valve | B | S2003 |
| `ign_carb_gasket` | `eng.carb` | part | Carburetor gasket | B | S2003 |
| `ign_spacer_gasket` | `eng.intake.spacer` | part | Spacer gasket | B | S2009 |
| `ign_float_gauge` | `eng.carb.float` | tool | Two 12-32 × 2 in screws in a bar 6 in apart, or any gauge, set to the float height | B | S2001 |
| `ign_pulldown_wire` | `eng.carb.pulldown` | tool | 0.036 in wire gauge, for the pulldown piston's slot | B | S2001 |
| `ign_stand_bolts` | `eng.carb` | tool | Four 5/16 in bolts about 2-1/2 in long, as legs for the carburetor on the bench | B | S2003 S2001 |
| `ign_plugs` | `eng.ign.plug_{1..8}` | part | Eight spark plugs, Autolite BF-32, gapped 0.034 in | A | S2002 |
| `ign_plug_socket` | `eng.ign.plug_{1..8}` | tool | Spark plug socket for 18 mm plugs (13/16 in) | U | — |
| `ign_points` | `eng.ign.points` | part | Point set and condenser | B | S2003 |
| `ign_cam_grease` | `eng.ign.points` | sealant | Distributor cam grease, a thin film on the lobes | B | S2003 |
| `ign_wick_oil` | `eng.ign.rotor` | fluid | Engine oil, a few drops on the wick under the rotor | B | S2003 |
| `ign_dwell_meter` | `eng.ign.points` | tool | Dwell meter and 0.017 in feeler gauge | A | S2002 |
| `ign_timing_light` | `eng.ign.dist_clamp.bolt` | tool | Timing light | A | S2002 |
| `ign_o_ring` | `eng.ign.distributor` | part | Distributor oil seal ring | B | S2003 |

### Procedures

From Ford's 1968 manual for the same carburetor and distributor and the 302 (S2003), with the 351W's own figures put in.

**Spark plugs.** Cold engine. Pull each lead by its boot and blow out the well. Gap 0.032–0.036 in. 15–25 ft-lb. Firing order 1-3-7-2-6-5-4-8, counterclockwise at the cap. Keep leads 3 and 4 in their separate slots.

**Points and condenser.**

1. Unclip the cap and lay it aside with the leads on. Pull the rotor.
2. Two point screws, one condenser screw; unhook the primary and condenser leads.
3. New set in, ground wire under the point screw farther from the contacts. Thin film of grease on the cam, a few drops of oil on the wick.
4. Turn the engine until the rubbing block is on a lobe's peak. Gap 0.017 in. Line the contacts up by bending the fixed one only.
5. Rotor and cap on. Check dwell, 26–31°, then timing. **Dwell first: changing the gap moves the timing.**

**Timing.** Hose off the distributor and plugged. Engine at its slowest idle. Loosen the clamp bolt and turn the body until 6° shows at the pointer. Clamp bolt 17–25 ft-lb. Hose back on.

**Distributor off and on.**

1. Turn the engine to No. 1 firing top center: the rotor points at the No. 1 tower. Mark the rotor on the bowl, and the bowl on the block.
2. Cap aside; hose and primary lead off; clamp bolt and clamp; lift out. Do not turn the engine.
3. New oil ring, oil on the gear. Hold the rotor about an inch counterclockwise of its mark, so that it turns back onto it as the gear meshes. The oil pump's shaft must enter the distributor too: bump the engine if it will not drop the last half inch.
4. Turn the body until the points just open. Clamp snug. Set the timing.

**Distributor, bench overhaul.** Rotor; points and condenser; diaphragm's two screws, unhook its rod; advance plate's clip and washers; fixed plate's two screws; the retainer in the top of the cam, then the cam; weights and springs, marking which goes where; drive out the gear's pin and the collar's; shaft out of the bottom. Assemble in reverse. Shaft end play no more than 0.035 in. Gear bottom 4.03 in below the mounting flange.

**Air cleaner.** Wing nut, lid, element. Breather hose and vacuum hose off, lift the body off the hot-air tube. The element goes back with TOP up.

**Carburetor off and on.**

1. Air cleaner. Throttle cable and return spring off the lever.
2. Fuel hose at the filter; distributor vacuum hose; clean-air and heat tubes at the choke.
3. Four nuts and lock washers. Lift off with the gasket.
4. New gasket both sides of the spacer if it was disturbed. Nuts finger tight, then crosswise to 12–15 ft-lb. Uneven nuts warp the flange.
5. Idle mixture screws 1-1/2 turns out, idle air screw 3-1/2. Warm up; set 650 rpm (675 in some tables).

**Carburetor overhaul.**

1. Stand it on four bolts. Filter out. Clips and choke rod; pump rod.
2. Eleven air horn screws. Lift the air horn straight up: floats, pump and power piston hang from it. Gasket.
3. Upside down: float shaft, float, inlet valve and seat, auxiliary valve. Pump piston. Power piston. Air valve, damper and choke only if worn; their screws are staked.
4. Main body: jets, power valve with a 3/8 in deep socket, pump discharge needle, check ball. Count the idle air screw's turns and take it out.
5. Six screws from underneath; throttle body off; gasket.
6. Throttle body: choke cap, pulldown piston and lever; mixture screws, counting turns. Leave the throttle shafts unless loose.
7. Clean the castings in solvent; keep rubber, plastic and the dashpot out of it. New gaskets.
8. Throttle plates, if removed, go in with their ground flat up and toward the mixture screws. Close the throttle, hold to the light, tighten, stake.
9. Set: float 13/16 in from the gasket face with the air horn upside down, both pontoons alike; auxiliary valve 1/16 in; pump stem 0.480 in; vent valve 0.070 in; pulldown 0.120 in (0.036 in wire in the piston's slot, choke cap turned rich); fast idle cam 0.090 in; dechoke at least 0.300 in; air valve spring seven marks. Choke cap back to its mark.
10. With the throttle wide open by hand, see that the secondaries open fully, that they return on their own, and that the lockout holds them shut with the choke closed.

**Intake manifold.**

1. Drain the coolant. Air cleaner. Throttle cable, fuel hose, choke tubes, vacuum and PCV hoses.
2. Coil and temperature sender wires. Leads off the plugs and brackets; cap, with the leads, off.
3. No. 1 to firing top center. Distributor out, as above.
4. Upper radiator hose, heater hose, bypass hose. Any compressor or idler bracket bolted to the manifold.
5. Sixteen fastenings. Lift the manifold with the carburetor on it. Pry only where nothing seals.
6. Rags in the valley, clean the faces. Adhesive and end seals on the block; side gaskets on the heads with their tabs locked into the seals; sealer at the four joints.
7. Lower it straight down. Run a finger round the end seals.
8. Sealing washers on the bolts. 15–17, then 23–25 ft-lb, in order.
9. Distributor back at No. 1. Refill, run hot, **tighten again hot**.

**Exhaust manifolds.** Air cleaner and hot-air tube off; shroud; choke tubes (right side). Two nuts at the pipe. Eight bolts, from the ends inward. Clean both faces; graphite grease, no gasket. Tighten from the center out, 18–24 ft-lb. Bend any lock tabs over a flat.

**Fuel pump.** Hose from the tank off and plugged; line off. Turn the engine until the arm is slack. Two bolts. New gasket, sealer both sides. Arm up onto the eccentric; hold the pump flat and tighten alternately to 20–25 ft-lb. Pressure at idle 4.5–5.5 psi.

### Check on the car

- **Distributor lean.** 15° in the engine section, about 6° read off Ford's drawing.
- **The 1969 settings for C9ZF-C.** Everything marked 1968 above is from its sister numbers. Look for a tag on an air horn screw.
- **Air horn screws:** 11, or 15.
- **Dashpot:** whether a manual-transmission C9ZF-C has one, and how its bracket is held.
- **Carburetor numbers other than C9ZF-C.** Many of these cars have lost their 4300.
- **Coil:** where it is, and its bracket's bolts.
- **Intake positions 13 to 16:** which are the four studs, and how high they sit.
- **Intake pad height,** and the clearance from wing nut to hood.
- **No. 1 tower.** Drawn at the rear, slightly left; a distributor put back a tooth out moves every lead.
- **Throttle cable's bracket at the engine, and the return spring:** not found, and not modeled.
- **Filter hose clamps:** how many.
- **Exhaust manifold bolts:** thread, and whether lock tabs are fitted.
- **Vacuum fitting:** where it is on the manifold and which outlets are in use.
- **Hose bores.** None was found printed.

### Sources

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S2001 | Ford service training handbook 9503.1, "Autolite Model 4300 Carburetor" (October 1966) | Ford training book | 1967 on | https://archive.org/details/emta-manuals-ford-mustang-carburetor |
| S2002 | Automobile Manufacturers Association specifications filed by Ford, 1969 Mustang (October 1968, revised February 1969) | Ford publication | 1969 | https://archive.org/details/emta-otherdocuments-ford-mustang-spec-sheets |
| S2003 | 1968 Ford shop manual, Mustang, Cougar, Fairlane, Falcon and Montego: engine, ignition and fuel groups | Ford shop manual | 1968 | https://archive.org/details/emta-books-mustang-books |
| S2004 | Tom Monroe, "How to Rebuild Your Small-Block Ford", HP Books (same archive page) | Specialist rebuilder | 1962–78, with the pre-1977 351W | https://archive.org/details/emta-books-mustang-books |
| S2005 | Ford vacuum diagram, 1969 351 2V and 4V with Imco and air conditioning | Ford diagram | 1969 | https://archive.org/details/emta-engine-ford-mustang-vacuum-diagrams |
| S2006 | AMK engine bolt kit 69O-351WS, by piece count (Kentucky Mustang) | Reproduction maker | 1969 351W | https://www.kentuckymustang.com/engine/engine/engine-hardware-fastener-kits/bolt-kit-engine-351w-1969-amk.html |
| S2007 | AMK exhaust manifold kit F-530 (National Parts Depot) | Reproduction maker | 1969–70 351W | https://www.npdlink.com/product/exhaust-manifold-bolt-kit/107127?year=1969 |
| S2008 | AMK choke housing retainer kit (National Parts Depot) | Reproduction maker | 1969 | https://www.npdlink.com/product/choke-housing-retainer-mounting-kit/211749?year=1969 |
| S2009 | Carburetor spacer, 1 in, with PCV fitting (National Parts Depot) | Reproduction parts | 1965–69, with the 351W 4V | https://www.npdlink.com/product/carburetor-spacer-1-inch/107442?year=1969 |
| S2010 | Fuel line, pump to carburetor, 351W 4V only (National Parts Depot) | Reproduction parts | 1969–70 | https://www.npdlink.com/product/fuel-pump-to-carburetor-fuel-line-carbon-steel/107003?year=1969 |
| S2011 | AMK exhaust pipe stud set F-523 (National Parts Depot) | Reproduction maker | 1966–73 | https://www.npdlink.com/product/exhaust-manifold-h-or-y-pipe-stud-set/107144?year=1969 |
| S2012 | East Coast Bolts, AMK 302 engine kit contents, by type of fastener | Kit contents | 1969 | https://www.eastcoastbolts.com/product-page/1969-ford-302hp-master-engine-bolt-kit-with-ac-69o-sba |
| S2014 | 351W torque figures quoted from Motor's Auto Repair Manual, 39th edition | Aftermarket manual, quoted | 1969–76 | https://itstillruns.com/351w-torque-specifications-8130287.html |
| S2015 | 1980 Ford Truck Shop Manual, engine volume (the F-150 reference's S201) | Ford shop manual | 1980 | https://archive.org/details/1980-ford-truck-bce-shop-manual |
| S2016 | Ford engine torque charts (Maine Mustang) | Retailer chart | 351W, undated | https://mainemustang.com/?p=414 |
| S2017 | Mustang Specs, 1969 tune-up table | Enthusiast site | 1969 | https://mustangspecs.com/1969-mustang-tune-up-information/ |
| S2018 | Cougar Parts Catalog, pages for C9ZF-9510-C and C9OF-12127-N | Parts catalog | 1969 | https://secure.cougarpartscatalog.com/c9zf-9510-c.html |
