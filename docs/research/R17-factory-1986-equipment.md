# R17 - Factory 1986 equipment: TFI-IV ignition, feedback Carter YFA, Thermactor (4.9L, under 8500 GVW)

Research date: 2026-12-11. Purpose: the FACTORY position of the app's three conversion toggles.

Confidence: **A** Ford or component maker; **B** service database, Chilton/Haynes, catalog, or a count read off a Ford drawing; **C** forum, single weak source, or a position read off a drawing. "Derived" marks my reading across two sources rather than something one page prints. Already in R2, R3 and R4, not repeated: Thermactor torques, feedback screw torques, the cab side of the ignition feed.

## 0. Cautions

1. **Two Ford publications disagree on the idle motor's wires** (section 2.2). Do not animate it from either alone.
2. **The vacuum decal (F6) is from another 1986 4.9L truck**, catalyst, below 4000 ft, code E6AE-9C485-ABU. This truck's calibration is unknown. Treat its hose colours as that decal's.
3. **The catalog figure (F5) covers E-150/250, F-150/250 and Bronco, 1984-86.** Bolt numbers in it are parts drawn, not printed quantities.

## 1. TFI-IV / EEC-IV ignition

### 1.1 Wires at the TFI module (six terminals)

Colours, circuits and ECA pins are printed on EVTM pages 27 and 57 (F1, F2). **The terminal number column is derived**: the Ford test page prints only no. 3 = run and no. 4 = start (T3); another gives the module pin order PIP, SPOUT, START, TFI PWR, TACH, IGN GND (T5); EVTM page 27 draws the wires in that same order reversed.

| Terminal | Ford name | Wire | Circuit | Goes to | Conf | Src |
|---|---|---|---|---|---|---|
| 1 (derived) | IGN GND | BK | 57 | ECA pin 16 | A | F1 F2 T5 |
| 2 (derived) | TACH (coil negative) | DG/Y | 11 | Splice S256, which joins coil TACH, the tachometer, and a resistor to ECA pin 4 (IDM) | A | F1 F2 T5 |
| 3 (printed) | TFI PWR (run) | W/LB | 20 | Splice S305; hot in RUN and START | A | F1 T3 |
| 4 (printed) | START | R/LB | 32 | C321, then C121 at the starter relay circuit; hot in START | A | F1 T3 |
| 5 (derived) | SPOUT (computer to module) | Y/LG | 324 | In-line connector C170, then ECA pin 36 | A | F1 F2 F4 |
| 6 (derived) | PIP (module to computer) | DB | 349 | ECA pin 56 | A | F1 F2 |

| Other wiring | Value | Conf | Src |
|---|---|---|---|
| Shield | Drawn around 324, 349 and 57; drain circuit 48 to splice S820, then 60 BK/LG, C787, 57 BK to ground G208 | A | F2 |
| IDM resistor value | No value on the 4.9L page. The 5.0L page prints 22K; not shown to apply | NOT FOUND | F2 |
| SPOUT in-line connector | C170: black, 2 terminals, near the ignition module. Circuit 324 is the only circuit drawn through it (that C170 is the decal's "in-line SPOUT connector" is derived) | A | F2 F3 F6 |

### 1.2 Wires at the coil

| Terminal | Wire | Circuit | From | Conf | Src |
|---|---|---|---|---|---|
| BATT | W/LB | 20 | Splice S305 (full voltage in RUN, see R4 1.6) | A | F1 |
| TACH | DG/Y | 11 | Splice S256 | A | F1 |
| High tension | Coil wire | - | Distributor cap centre | A | F1 |

### 1.3 Parts and positions

| Item | Finding | Conf | Src |
|---|---|---|---|
| Distributor | Hall-effect vane switch; rotary vane cup on the shaft. Typical exploded view: shaft, housing with two cap ears, O-ring, gear, octane rod with one screw | B | T1 T2 |
| Vacuum advance | None: the exploded view has no diaphragm and the 1986 decal has no distributor hose. No page says "none" in words | A (drawings) | T2 F6 |
| TFI module | Bolted flat to a flange on the outside of the distributor bowl; 3 pins plug into the bowl | B | T2 T4 |
| Module screws | **2**, 9-35 in-lb; silicone grease about 1/32 in thick on the metal base | B | T4 |
| Module side | Outboard (left) face of the bowl, harness plug toward the rear | C | F3 |
| Coil position | LH side of the engine, forward of the distributor, above the fuel pump | C | F3 |
| Coil type name, bracket, screws, torque | "E-coil" was not printed on any page read | NOT FOUND | - |
| Computer (ECA) | Under the rear centre of the instrument panel, in the cab; EEC power relay mounted to it | A | F3 F4 |
| Cap | E6AZ-12106-A, from R4 | A | R4 |
| Base timing | 10 deg BTDC, SPOUT connector unplugged. The decal is torn beside the number | A, check | F6 |
| Spark plug, gap | BSF-42, .042-.046 in | A | F6 |
| Wiring location labels | Coolant sensor at heater outlet; G208 at LH rear of engine | A | F3 F6 |

### 1.4 Test values

| Test | Value | Conf | Src |
|---|---|---|---|
| Coil primary | 0.3-1.0 ohm at 75 F | B | T6 |
| Coil secondary | 8,000-11,500 ohm at 75 F | B | T6 |
| Harness terminals 3 and 4 | At least 90 percent of battery voltage (3 in RUN and START, 4 in START), meter negative on the distributor base | B | T3 |
| Module, GND to PIP IN | More than 500 ohm | B | T5 |
| Module, PIP PWR to PIP IN | Less than 2,000 ohm | B | T5 |
| Module, PIP PWR to TFI PWR | Less than 200 ohm | B | T5 |
| Module, GND to IGN GND | Less than 2 ohm | B | T5 |
| Module, PIP IN to PIP | Less than 200 ohm | B | T5 |
| Reading the result | All five good: replace the stator. Any bad: replace the module | B | T5 |
| Stator/PIP and module running check | Ford uses a TFI tester: PIP light should blink while cranking, then the Tach light. No stator resistance or PIP voltage is printed on the pages read | B | T5 T7 |
| Spark with SPOUT unplugged | Spark present while cranking sends you to the PIP and ground wires; no spark sends you to the supply voltage test | B | T8 |

The T pages carry a note that TSB 87-21-10 updated them.

## 2. Factory feedback Carter YFA

### 2.1 Added parts

Screw torques are R3's (Ford section 24-06): solenoid 45-50 in-lb, TPS 11-16 in-lb, ISC motor 32-40 in-lb. Screw counts and threads: NOT FOUND.

| Part | Position | Conf | Src |
|---|---|---|---|
| Feedback control solenoid | On the air horn (R3). Drawn upright on the valve-cover side of the carburetor | A; side C | R3 F3 |
| Throttle position sensor | At the lower throttle body; drawn on the passenger side | A; side C | F3 F4 |
| ISC DC motor with idle tracking switch | On the carburetor; plunger bears on the throttle lever. Exact position not printed | A; position NOT FOUND | F4 T9 |
| Bowl vent solenoid | Separate part, forward of the carburetor | A | F3 F4 |
| Throttle kicker | Not on the 4.9L: Ford lists it for the 5.8L only | A | F4 |

### 2.2 Wires

| Part | Wire | Circuit | Goes to | Conf | Src |
|---|---|---|---|---|---|
| Feedback solenoid, feed | R | 361 | Splice S271, from the EEC power relay | A | F2 |
| Feedback solenoid, control | T/LG | 97 | ECA pin 58 | A | F2 |
| TPS, reference | O/W | 351 | Splice S277, ECA pin 26 | A | F2 |
| TPS, signal | DG/LG | 355 | ECA pin 47 | A | F2 |
| TPS, return | BK/W | 359 | Splice S276, ECA pin 46 | A | F2 |
| ISC motor assembly | T/R | 95 | ECA pin 41 | A | F2 |
| ISC motor assembly | T/O | 96 | ECA pin 21 | A | F2 |
| ISC motor assembly | T/LB | 98 | ECA pin 28 | A | F2 |
| ISC motor assembly, return | BK/W | 359 | Splice S276 | A | F2 |
| Bowl vent solenoid, feed | R/Y | 640 | Fuse 18 (15 A), S404, C325; hot in START and RUN | A | F2 |
| Bowl vent solenoid, ground | BK/LG | 60 | Splice S272 | A | F2 |

**Disputed, ISC motor.** EVTM page 57 draws the motor between 96 and 98, with the tracking switch on 95 and 359. Ford's pinpoint test KF2 retracts the motor by feeding pin 41 (95) and grounding pin 21 (96), which makes 95 and 96 the motor pair. The four wires and pins agree; their functions do not.

### 2.3 Test values

| Test | Value | Conf | Src |
|---|---|---|---|
| TPS closed-throttle voltage | 0.90-1.00 V, EEC-IV 1984-88, adjustable units only. Whether the 4.9L unit is adjustable is not stated | B | T10 |
| Feedback solenoid resistance, 1986 | A search extract gives about 38 ohm for the 1985 2.3L/4.9L unit and 22 ohm for 1981-82. The page would not open | C | S1 |
| ISC motor resistance | - | NOT FOUND | - |
| Idle, manual transmission in neutral | 550-650 rpm, computer controlled | A | F6 |
| 1986 carburetor settings | Float 21/32 in; fast idle cam 0.14; unloader 0.22; pulldown 0.26. IDs read as E6ZE-DA and -EA; a truck prefix would normally be E6TE, so check the ID | B | T11 |

## 3. Thermactor air pump

### 3.1 Layout, from Ford catalog figure P-18483 (F5)

| Item | Finding | Conf |
|---|---|---|
| Side | Passenger (RH) side, front, with the manifolds. Viewed from that side in the figure | C |
| Pump 9A486 | Hangs on bracket 10A313, which R2 lists as the alternator bracket. Same base number; same part not confirmed | A (parts); C (position) |
| Height against the alternator | Appears above it: EVTM figure 17 draws the alternator low | C |
| Pivot bolt | 389012-S, long; **1 drawn**, with spacer 387336-S | B |
| Bracket-to-engine bolts | 372305-S, **2 drawn** (3/8-16 x 1-3/4 per R2), plus 300880, **1 drawn** | B |
| Adjusting arm 9B452 | Curved, slotted. 57494-S, **2 drawn**: arm to pump, arm to bracket | B |
| Shield 10A346 | Sheet-metal shield between bracket and engine | B |
| Pulley screws | One drawn detached; count not printed | NOT FOUND |
| Belt | 1/2 in x 38-1/8 in, one, R2 | A |
| Pulley groove that drives it | - | NOT FOUND |

### 3.2 Air valve, check valves, hoses

| Item | Finding | Conf | Src |
|---|---|---|---|
| Control valve 9F491 | **One** combined valve with two vacuum diaphragms (decal "ACV"), not separate bypass and diverter valves. Behind and below the pump | A | F5 F6 |
| Valve bracket 9G426 | Valve held by 388407-S, **3 drawn**; bracket to engine by 372305-S, **1 drawn** | B | F5 |
| Ports | In: air pump. Out: ENG (exhaust ports) and CAT (catalyst) | A | F6 |
| Check valves 9A487 | **Two drawn**: upper, beside the air cleaner; lower, with a pipe running rearward | B | F5 |
| Which check valve feeds ENG and which CAT | Upper = air manifold, lower = catalyst is my inference; no label | C | F5 F6 |
| Hose 9B460 | Pump outlet elbow down to the top of the valve | A | F5 |
| Hose 9G459, long | Upper check valve, down, U-bend at the bottom, back up to a valve outlet | A | F5 |
| Hose 9G459, short | Lower check valve to the other valve outlet | A | F5 |
| Clamps 8287 | One at each hose end drawn | B | F5 |
| Hose inside diameters | - | NOT FOUND | - |
| Air manifold on the head | External, tubes screw into the head (R2). Not drawn in F5. Tube count | NOT FOUND | R2 |
| Pipe 9D477, fitting 387285-S | In the same figure but looks like the EGR tube, not Thermactor; no name printed | C | F5 |

This settles R2's open question: a 49-state-type 1986 4.9L **did** have catalyst (downstream) air.

### 3.3 Control

| Solenoid | Feed | Control wire | ECA pin | Hose to the valve (decal) | Conf | Src |
|---|---|---|---|---|---|---|
| TAB (bypass) | 361 R | 190 W/R | 51 | Red hatched | A | F2 F6 |
| TAD (diverter) | 361 R | 200 W/BK | 11 | Black | A | F2 F6 |

| TAB | TAD | Air goes to | Conf | Src |
|---|---|---|---|---|
| On | On | Exhaust ports | A | F4 |
| On | Off | Catalyst | A | F4 |
| Off | Off | Atmosphere | A | F4 |

Solenoid position: in a row at the rear of the valve cover, EGR, TAB, TAD front to rear (F3 figure 16, C). Ford's text list gives other places but mixes engines.

## 4. Factory vacuum routing (decal F6, conf. A for that truck)

| Circuit | Route |
|---|---|
| Distributor | Not on the decal |
| Solenoid supply | Intake manifold, check valve (VCKV), TAB and TAD solenoids (red) |
| EGR | Carburetor port E (white) to the EGR solenoid; EGR solenoid (green) to the EGR valve. The white hose also tees to a bowl vent valve (V-CBV, black) |
| EGR solenoid wires | 361 R feed, 360 DG to ECA pin 53 (F2) |
| MAP sensor | Intake manifold (red); sensor on the RH fenderwell (F4) |
| Choke pulldown motor | Intake manifold (red) |
| Air cleaner | Intake manifold, bimetal sensor, delay valve (VRDV), duct motor |
| Canister purge | Canister to purge valve (CPRV) to the PCV line. Solenoid 361 R / 101 GY/Y, ECA pin 35 (F2) |
| Brake booster | Not on the decal |

## 5. Not found or not read

- Not found: pump drive groove; air manifold tube count; hose diameters; coil mounting; ISC motor position and resistance; feedback solenoid resistance for 1986; IDM resistor value; TFI stator resistance.
- Not read: 1986 Engine/Emissions Diagnosis sections 10, 20 and 21 (page text holds no content; they are embedded documents); EVTM "Carburetor Circuits" and "Vacuum" sections; EVTM page 59 (5.8L); Ford calibration parts list; Chilton and Haynes for these systems.

## 6. Sources

Garagemahal image base: `https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/`. CHARM base: `https://charm.li/Ford%20Truck/1986/F%20150%204WD%20Pickup%20L6-300%204.9L/Repair%20and%20Diagnosis/`; CHARM images: `https://charm.li/images/DM05Q313/ford10/`.

| # | Source | URL |
|---|---|---|
| F1 | 1986 EVTM p27, Start/Ignition (EEC) (4.9L) | base + `688612_orig.jpg`; redrawn at CHARM images `719002316/` |
| F2 | 1986 EVTM p56-57, EEC (4.9L only) | base + `4210292_orig.jpg`, `1974700_orig.jpg`; 5.0L p60 `7468130_orig.jpg` |
| F3 | 1986 EVTM p43 figures 16-17, p63 location list, p65 figure 1 | base + `9161771_orig.jpg`, `5278321_orig.jpg`, `6986308_orig.jpg` |
| F4 | 1986 EVTM p63-65, how the system works | base + `5278321_orig.jpg`, `5804532_orig.jpg`, `6986308_orig.jpg` |
| F5 | Ford Master Parts Catalog P-18483, Thermactor, 1984/86, 4.9L under 8500 GVW | base + `1984-86-300-six-under-8500_orig.jpg`, on https://www.garysgaragemahal.com/thermactor-systems.html |
| F6 | 1986 4.9L underhood decal (owner's photo) | base + `86-300-ci-vacuum-routing-1_orig.jpg`, `-2_orig.jpg`, on https://www.garysgaragemahal.com/300-six.html |
| T1 | TFI IV distributor description | CHARM + `Maintenance/Tune-up%20and%20Engine%20Performance%20Checks/Distributor/Description%20and%20Operation/TFI%20IV/` |
| T2 | Distributor exploded view (typical) | CHARM images `196131910/` |
| T3 | TFI-IV test 3, harness | CHARM images `714030555/` |
| T4 | Module service | CHARM + `Powertrain%20Management/Ignition%20System/Ignition%20Control%20Module/Service%20and%20Repair/` |
| T5 | TFI-IV tests 4 and 5, stator | CHARM images `714050126/`, `714059928/` |
| T6 | Coil specification | CHARM + `Powertrain%20Management/Ignition%20System/Ignition%20Coil/Specifications/` |
| T7 | TFI-IV test 6, module | CHARM images `714072339/` |
| T8 | TFI-IV test 9 | CHARM images `714091681/` |
| T9 | Pinpoint test KF1-KF2, ISC motor | CHARM images `564050853/` |
| T10 | TPS specification | CHARM images `153083879/` |
| T11 | Carburetor specification | CHARM + `Powertrain%20Management/Fuel%20Delivery%20and%20Air%20Induction/Carburetor/Specifications/` |
| S1 | Feedback solenoid interchange note, seen only as a search extract | https://manuals.autorepairshq.com/ (connection refused) |
