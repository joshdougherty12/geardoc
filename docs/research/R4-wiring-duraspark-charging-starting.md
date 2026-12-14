# R4 - Wiring: Duraspark II ignition, charging, starting, dual-tank selector

Vehicle: 1986 Ford F-150 4x4, regular cab, short bed, 4.9L/300 six, NP435 manual, no A/C, dual tanks.
Factory ignition for this truck was EEC-IV/TFI; it has been converted to Duraspark II (DS-II) with a 1981 non-feedback Carter YFA.

Research date: 2026-12-08. Researcher scope: topic R4 only.

## How to read this file

- Source numbers like [S1] refer to the list in section 5. "p26" means the printed page number of that manual.
- Confidence: **A** = Ford factory publication (EVTM, Master Parts Catalog scan). **B** = Chilton/Haynes/specialist reference or third-party service database. **C** = forum post or single weak source.
- All EVTM values were read by eye from roughly 1035 x 800 px page scans, with zoomed crops for the wiring diagrams. Wire colors and circuit numbers in the tables were read from zoomed crops unless marked "(full-page read)".
- The EVTM scans on Gary's Garagemahal carry a few **site-owner annotations** drawn on top of the factory page. They are not factory text. Each one used here is called out where it matters and listed in section 3.
- Nothing here was measured on the actual truck. Because the truck is a conversion, every "factory DS-II" row describes how Ford built it, not necessarily how this truck was wired by whoever converted it.
- 1981 EVTM colors carry a suffix: `H` = hash marks, `D` = dots (e.g. `O/Y H`). The 1986 EVTM dropped those suffixes. The base/stripe colors agree between years.

---

## 1. Verified specs

### 1.1 Duraspark II as Ford built it (factory wiring, 1980-86 F-series)

Two factory diagrams were read: 1981 EVTM p18 "Start/Ignition (Duraspark)" for Bronco/F100-F350 [S7], and 1986 EVTM p26 "Start/Ignition (Duraspark)", marked "4.9L, 5.8L & 7.5L" [S1]. They agree on every circuit number and color below. The 1980 EVTM p17 [S11] also agrees except where noted.

Note on applicability: in 1986 the 4.9L Duraspark diagram applies to non-EEC trucks. The 1986 EVTM engine views for the Duraspark 4.9L are captioned "(Canada)" (p36), while the "50 States, under 8500 lbs GVW" 4.9L view (p43) shows the TFI module and EEC-IV [S1].

| From (component/terminal) | To (component/terminal) | Wire color (module pigtail) | Wire color (vehicle harness) | Ford circuit # | Function | Source # | Conf. |
|---|---|---|---|---|---|---|---|
| Ignition switch `I1` (RUN) via splice S401 | Connector C321 -> ignition module | R (red) | W/LB (white, light blue stripe; `W/LB H` in 1981) | 20 | Module run power. EVTM calls it "the power feed to the Ignition Module (R wire)" and "bias power feed (R wire)" | S1 p26/p33/p34, S7 p18/p25/p26 | A |
| Ignition switch `ST` (START), via clutch lockout switch on manual trans in 1986 | Connector C321 -> ignition module | W (white) | R/LB (red, light blue stripe) | 32 | Start signal to module. "Battery voltage is applied to the START (white) wire of the Ignition Module through circuit 32" | S1 p26/p31, S7 p18/p23 | A |
| Ignition module | Connector C323 -> C322 -> distributor pickup | O (orange) | O/Y (orange, yellow stripe; `O/Y H` in 1981) | 144 | Magnetic pickup signal | S1 p26, S7 p18 | A |
| Ignition module | Connector C323 -> C322 -> distributor pickup | P (purple) | P/LB (purple, light blue stripe; `P/LB H` in 1981) | 147 | Magnetic pickup signal | S1 p26, S7 p18 | A |
| Ignition module | Connector C323 -> C322 -> distributor (grounded inside distributor) | Labelled `BK/LG` at the module in 1981 and 1986 EVTM; labelled `BK` in 1980 EVTM (see conflicts) | BK/LG (black, light green stripe; `BK/LG D` in 1981) | 60 | Module/primary ground. EVTM test: "no measurable resistance" between BK/LG and engine ground | S1 p26/p33, S7 p18/p25, S11 p17 | A |
| Ignition module | Connector C323 -> ignition coil `TACH` terminal | DG (dark green; shown as `G` in 1980) | DG/Y (dark green, yellow stripe; `DG/Y D` in 1981) | 11 | Coil primary switching ("TACH TEST" side of coil) | S1 p26, S7 p18, S11 p17 | A |
| Circuit 11 branch at C323 | Tachometer (instrument cluster) | - | DG/Y | 11 | Tach signal | S1 p26, S3 p95 | A |
| Ignition switch `I1` (RUN) -> splice S401 | 1.1 ohm resistance wire -> splice S216 | - | R/LG (red, light green stripe) both sides of the resistor | 16 | Run feed to coil, reduced through resistance wire | S1 p26, S2 p16, S7 p18 | A |
| Ignition switch `I2` (START only) | Splice S216 | - | BR/PK (brown, pink stripe) | 262 | Start bypass: full battery voltage to coil while cranking | S1 p26, S2 p16, S7 p18 | A |
| Splice S216 | Connector C325 -> ignition coil `BATT` terminal | - | R/LG | 16 | Coil primary feed | S1 p26, S7 p18 | A |
| Ignition coil `BATT` terminal (branch) | Connector C221 -> radio noise capacitor -> ground | - | R/LG to C221, BK at capacitor | 16 | Radio noise suppression. 1986: "ALL EXCEPT 4.9L". 1981: "8 CYL ONLY". Not fitted on the 300 six in either year | S1 p26, S7 p18 | A |
| Ignition coil secondary tower | Distributor cap centre | - | BK (high-tension coil wire) | - | Secondary | S1 p26, S7 p18 | A |
| Battery positive | Starter relay battery stud | - | R (cable) | - | Battery cable | S1 p26 | A |
| Fuse link M (14 GA green) at starter relay | Splice S208 -> ignition switch `BATT` terminals | - | Y (yellow) | 37 | "HOT AT ALL TIMES" feed to ignition switch | S1 p26, S2 p15/p16 | A |

Factory text that fixes the function of the two-wire connector [S1 p31, S7 p23]:

> "When the Ignition Switch is in START, Battery voltage is applied to the START (white) wire of the Ignition Module through the Neutral Start Switch (automatic transmission) or Clutch Lockout Switch (manual transmission) by way of circuit 32. Full voltage is applied to the BATT terminal of the Ignition Coil. After the engine has started, Ignition Coil voltage is reduced through the 1.1 Ohm Resistance Wire." (1986 EVTM p31)

**The classic error, confirmed by the factory diagram:** at connector C321 the colors cross. The module's **white** wire mates to the harness **red**/light blue wire (circuit 32, start). The module's **red** wire mates to the harness **white**/light blue wire (circuit 20, run). Read from zoomed crops of both 1981 p18 and 1986 p26.

### 1.2 Ignition module connectors (blue-grommet module)

| Item | Value | Source # | Conf. |
|---|---|---|---|
| Number of module connectors on the non-EEC (blue grommet) module | Two. EVTM shows C323 (O, P, BK/LG, DG) and C321 (W, R) at the module. The 1981 EVTM test procedure calls C323 "C323 (4-wire connector) at Ignition Module" | S1 p26/p33, S7 p18/p25 | A |
| C323 | Black, 4 terminals, "At ignition module" | S1 p31, S7 p23 | A |
| C321 | Black, 3 terminals. 1981: "At ignition module". 1986: "LH fender apron near ignition module". Only two cavities are used by the DS-II module (W and R). On 1986 EFI trucks the third cavity carries circuit 33 W/PK, marked "C321 N.C." on the manual-transmission start diagram | S1 p30/p31, S7 p23 | A |
| C325 | Black, 4 terminals. 1981: "At ignition module". 1986: "LH fender apron near ignition module". (1980 EVTM lists C325 as "Round, 8 terminals" - see conflicts) | S1 p31, S3 p100, S7 p23, S11 p17 | A |
| C322 | Black, 3 terminals, "At distributor" | S1 p31, S7 p23 | A |
| Connector style | "rubber filled 'pull apart' connectors as are used on the Duraspark ignition connections" (site commentary, not factory text) | S17 (connectors page) | B |
| Module Ford part number, 300 six | 1980 all exc. hi-altitude: D9VZ-12A199-A (Motorcraft DY-184-C). 1981/83 E-F-U100/350 6-cyl 300: D9VZ-12A199-A, "DY-184-C - remote mounted". Module ID stampings D8VE-12A199-A1B / A2B / A1C / A2C all service to D9VZ-12A199-A | S13 (MPC group 12A199) | A |
| Grommet color = blue for that part number | Blue annotation added to the catalog scan by the site owner, who cites bzerob.com for grommet colors. Not factory text | S13, S21 | B |
| Physical cavity positions inside each connector | NOT FOUND (EVTM shows schematic order only) | - | - |

Pinout by connector, as drawn in the EVTM (schematic order, not a physical face view):

| Connector | Module-side label | Mating harness wire | Circuit # | Goes to |
|---|---|---|---|---|
| C321 | W | R/LB | 32 | Ignition switch ST (start) |
| C321 | R | W/LB | 20 | Ignition switch I1 via S401 (run) |
| C323 | O | O/Y | 144 | Distributor pickup via C322 |
| C323 | P | P/LB | 147 | Distributor pickup via C322 |
| C323 | BK/LG (1980 EVTM: BK) | BK/LG | 60 | Distributor ground via C322 |
| C323 | DG (1980 EVTM: G) | DG/Y | 11 | Coil TACH terminal, and tachometer branch |

Specialist corroboration of the module-side colors (generic DS-II, not truck-specific) [S20, conf. B]: red = module power in the 2-pin connector; white = cranking signal in the 2-pin connector; green = to coil TACH/minus; orange and purple = to distributor pickup; black = ground to a point inside the distributor. That source states: "Note that the colors of the wires shown in the diagram below are at the module itself" and "The wires in the harness tend to be different colors on different cars and years."

### 1.3 Distributor 3-wire connector (C322)

| Wire (harness side, both sides of C322 as labelled in EVTM) | Circuit # | Function | Source # | Conf. |
|---|---|---|---|---|
| O/Y | 144 | Pickup coil lead | S1 p26, S7 p18 | A |
| P/LB | 147 | Pickup coil lead | S1 p26, S7 p18 | A |
| BK/LG | 60 | Ground, terminated inside the distributor | S1 p26, S7 p18 | A |

- Pickup resistance: "Resistance between O/Y and P/LB leads should be 400-1000 ohms and between each lead and ground should be more than 70K ohms" [S1 p34, S7 p26, conf. A].
- Same 400-1000 ohm figure, plus air gap ".017 min./.43 min.", with footnote "With 250 watt heat lamp held 1 1/2 inches from coil for 5 minutes" [S19, 1983 Bronco L6-300, "Ex. EEC, 1981-88", conf. B; repeated on S18].
- Colors of the stator's own pigtail wires (commonly quoted as orange / purple / black): the EVTM labels the distributor side of C322 with the harness colors, so the pigtail colors are **not confirmed by a factory source**. Specialist source S20 describes them as orange, purple and black at the module (conf. B, generic).
- On the 6-cyl-with-MCU variant (1981), circuit 60 from both the distributor and the module joins splice S750 and grounds at G754, "LH side of engine near oil filter" [S9 p8, conf. A]. This is the 1981 MCU feedback variant; whether it applies to a non-MCU truck is not stated.

### 1.4 Ignition coil and ballast (resistance) wire

| Item | Value | Source # | Conf. |
|---|---|---|---|
| Coil terminal names as printed on EVTM schematic | `BATT` and `TACH` (text also says "TACH TEST" and "Tach-Test terminal of the coil") | S1 p26/p32/p33, S7 p18/p24/p25 | A |
| Wire on `BATT` | Circuit 16 R/LG, from splice S216 through C325 | S1 p26, S7 p18 | A |
| Wire on `TACH` | Circuit 11 DG/Y, from module DG wire at C323 | S1 p26, S7 p18 | A |
| Coil primary resistance | 1981 EVTM: "primary resistance (1.17 ohm)". 1986 EVTM: "primary resistance (1.13 to 1.23 ohm)" | S7 p25, S1 p33 | A |
| Coil secondary resistance | "(7.7 - 9.3 K ohms)" in both years | S7 p25, S1 p33 | A |
| Ballast | Resistance wire, not a ceramic block. 1981: "1.1 OHM RESISTANCE WIRE". 1986: "1.1 +/- 0.05 OHM RESISTANCE WIRE", and on the power-distribution page "(DURASPARK II ONLY)" | S7 p18, S1 p26, S2 p16 | A |
| Where the resistance wire sits electrically | In circuit 16 R/LG between splice S401 and splice S216 | S1 p26, S2 p16, S7 p18 | A |
| Where those splices are | S401 "Near headlamp switch T/O" (1986) / "In harness, near ignition switch" (1980). S216 "Near breakerless ignition module T/O" (1986) / "Near ignition module" (1980) | S2 p17, S1 p31, S11 p17 | A |
| Location, third-party database wording | "The Ballast Resistor is a wire type and is in-line with the ignition wiring harness located near the steering column. NOTE: Verify vehicle has a ballast resistor by referencing wiring diagram." | S19 (1983 Bronco L6-300) | B |
| Coil Ford part number, DS-II 300 six | 1980/83 E-F-U100/350 6-cyl 230,300: D5AZ-12029-A (Motorcraft DG-314) | S13 (MPC group 12029) | A |
| Coil the 1986 F-150 4.9L left the factory with | 1984/86 E-F-U150/350 under 8500 lb GVW, 6-cyl 300: E3FZ-12029-A (DG-325-A), replaced by E73Z-12029-A | S13 (MPC group 12029) | A |
| Markings embossed on the canister coil itself; horseshoe connector details | NOT FOUND in a factory or Chilton source. Forum source describes the harness as having "a crescent shape adapter for the coil" | S22 | C |

Caution for the overlay: the instrument panel harness contains a **second, different** resistance wire. Circuit 30 BK/LG feeds the instrument voltage regulator through an "8 TO 9 OHM RESISTANCE WIRE" to cluster connector C208A pin 1 [S3 p95, conf. A]. Do not label that one as the ignition ballast.

### 1.5 Start bypass - what the factory truck actually does

| Item | Value | Source # | Conf. |
|---|---|---|---|
| Factory start-bypass source on 1980-86 F-series | Ignition switch terminal `I2`, closed in START only, circuit 262 BR/PK, to splice S216 (downstream of the resistance wire) | S11 p17, S7 p18, S1 p26 | A |
| Starter relay "I" terminal | Not used for the coil bypass in the F-series EVTM. On 1986 p26 (Duraspark page) the relay is drawn with two contacts and the second output terminal has no wire on it. On 1986 p27 (EEC 4.9L page) the relay is drawn with a single contact | S1 p26/p27 | A |
| Generic DS-II description (other Ford models) | "During cranking, this resistance is bypassed by a wire from the 'I' terminal on the starter relay." | S20 | B |

These two disagree; see section 3. For this converted truck the bypass route must be checked on the vehicle.

### 1.6 What the 1986 EEC-IV 4.9L truck harness provides (the conversion tie-in points)

From 1986 EVTM p27 "Start/Ignition (EEC) (4.9L)" [S1], read from zoomed crops. This is the harness this truck was built with.

| From (component/terminal) | To (component/terminal) | Wire color (vehicle harness) | Ford circuit # | Function | Source # | Conf. |
|---|---|---|---|---|---|---|
| Ignition switch `I1` | Splice S401 | R/LG | 16 | Run feed out of the switch | S1 p27 | A |
| Splice S401 | Connector C321 -> splice S305 -> coil `BATT`, TFI module, EEC | W/LB | 20 | **Run feed, full voltage** (no resistor in this branch) | S1 p27 | A |
| Splice S401 | "1.100 +/- .05 OHM RESISTOR WIRE" -> splice S216 | R/LG | 16 | Resistance wire is still present in the EEC truck harness | S1 p27 | A |
| Ignition switch `I2` (START) | Splice S216 | BR/PK | 262 | Start feed | S1 p27 | A |
| Splice S216 | Connector C325; beyond C325 the wire is drawn as 262 BR/PK into splice S305 | R/LG up to C325, BR/PK after | 16 then 262 | Resistor-wire/start-bypass branch arriving at C325 | S1 p27 | A |
| Splice S216 | Connector C327, marked "NOT USED" | R/LG | 16 | Unused stub | S1 p27 | A |
| Splice S305 | Connector C221 -> radio noise capacitor | BR/PK | 262 | Noise capacitor on EEC trucks | S1 p27 | A |
| Ignition switch `ST` -> (start page) -> connector C121 | Starter relay coil terminal | R/LB | 32 | Start feed to relay | S1 p27/p30 | A |
| Circuit 32 branch after C121 | Connector C321 -> TFI module | R/LB | 32 | **Start feed** available at C321 | S1 p27 | A |
| Coil `TACH` | Splice S256 -> "TO TACHOMETER page 98", TFI module, EEC | DG/Y | 11 | **Tach lead** | S1 p27 | A |
| Splice S401 | Charge/power distribution (regulator turn-on) | LG/R | 904 | Run feed to charging system | S1 p27, S2 p16 | A |
| Battery negative | Connector C101 -> EEC grounds | BK/LG | 60 | EEC ground pigtail at battery | S1 p27, S4 p10 | A |

Key point, stated as a comparison of two factory pages rather than as a fact about this truck: the cab-side circuits at **C321** (20 W/LB run, 32 R/LB start) and **C325** (16 R/LG from S216, i.e. the resistance-wire and start-bypass node) carry the **same circuit numbers** on the 1986 Duraspark page (p26) and the 1986 EEC 4.9L page (p27). Both connectors are listed at "LH fender apron near ignition module" [S1 p31].

Other circuits sharing C325 on F150-F350 [S3 p95, conf. A]: 39 R/W (coolant temperature sender) and 31 W/R (oil pressure sender). In 1981, C325 also carried 640 R/Y H to the throttle positioner solenoid [S7 p19, conf. A]; not verified for 1986.

Tachometer cluster pins (instrument cluster connector C208A, gray, 18 terminals) [S3 p95, conf. A]: pin 13 = 640 R/Y feed (hot in start or run), pin 11 = 11 DG/Y, pin 12 = 60 BK/LG. Circuits 11 and 60 both pass through C169 (brown, 2 terminals, "Near fuel pump relay"). Whether a base-trim truck without a tachometer has circuit 11 run to the cluster is NOT FOUND.

### 1.7 Distributor, cap, rotor, firing order

| Item | Value | Source # | Conf. |
|---|---|---|---|
| Firing order | 1-5-3-6-2-4. "The firing order is: 153624." | S19 (1983 Bronco L6-300) | B |
| Firing order, second source | "1-5-3-6-2-4", credited on that page to "Ford Motor Company, F-Series owners manual" | S25 | B |
| Cylinder numbering | 1 at the front, 6 at the rear, as drawn in the firing order diagram | S19 | B |
| Distributor rotation | Clockwise, as shown by the arrow in the firing order diagram (top view, "FRONT OF CAR" at bottom). No text statement of rotation was found | S19 | B |
| Which cap tower is #1 | The diagram marks one tower with a solid dot. With the front of the vehicle at the bottom of the page and the distributor drawn beside cylinders 3-4, the dotted tower is the one toward the rear and away from the block. This is a small low-resolution diagram; treat the exact clock position as approximate | S19 | B |
| Distributor side of engine | LH (driver) side. 1981 EVTM figure "LH Side Of 4.9 L Engine With MCU" shows distributor and coil; 1986 figure "LH View 4.9L Engine (Canada)" shows coil, C322, G208 | S7 p28, S1 p36 | A |
| Cap / adapter / rotor construction | Large cap (12106) on a separate adapter ring (12A217, "ADAPTER") over the housing, rotor 12200, armature 12A099, stator/pickup 12A112 with 3-wire pigtail, vacuum diaphragm 12370, base O-ring 12143. Illustration P-16612 "Distributor (Breakerless) - Typical, 1980/ 6 cyl 230 (3.8L) and 300 (4.9L)" | S13, S18 | A |
| Cap part number, DS-II 300 six | 80/82: D7DZ-12106-A (DH-367), replaced by E5DZ-12106-A. 83, and 84-85 over 8500 lb GVW: E5DZ-12106-A (DH-367-B) | S13 (MPC 12106) | A |
| Cap the EEC-IV 4.9L used instead | 84, 85/ E-F-U150/350 under 8500 lb GVW 6-cyl 300: E6AZ-12106-A (DH-434) | S13 (MPC 12106) | A |
| Adapter part number | 80/ E-F-U100/350 6-cyl 300: E3DZ-12A217-A (DJ-1-A) | S13 (MPC 12A217) | A |
| Rotor part number, DS-II 300 six | 80/83 E-F-U150/350 6-cyl 230,300: E6TZ-12200-D (DR-379-A) | S13 (MPC 12200) | A |
| Advance mechanisms | Vacuum diaphragm (12370) shown on the breakerless 300 distributor. Forum how-to: "The DSII distributor has a single vacuum advance that takes 3/16" hose." | S13; S22 | A; C |
| Hold-down | "removed the distributor hold-down bolt and clamp" (forum how-to on an '84 F150 300). No factory or Chilton text found; torque NOT FOUND | S22 | C |

### 1.8 Charging circuit - 1986 gasoline, as printed in the 1986 EVTM (p15-17)

The 1986 EVTM text says: "The Battery and Alternator with integral Voltage Regulator make up the Charging System." [S2 p17]. Only an ammeter version is printed for 1986 gasoline trucks; there is no warning-lamp diagram in that section. The same page's text describes ammeter behaviour only.

| From (component/terminal) | To (component/terminal) | Wire color (vehicle harness) | Ford circuit # | Function | Source # | Conf. |
|---|---|---|---|---|---|---|
| Battery positive | Starter relay battery terminal | R (cable) | - | Battery cable | S2 p15 | A |
| Starter relay battery terminal | Fuse link J -> splice S203 | Fuse link J: "14 GA with 70 amp alternator, 16 GA with 40 or 60 amp alternator" | - | Charge circuit protection | S2 p15 | A |
| Splice S203 | Splice S202 ("SHUNT") | BK/O (black, orange stripe) | 38 | Ammeter shunt: the length of circuit 38 between S203 and S202 | S2 p15 | A |
| Splice S202 | Splice S204 -> alternator connector C185, both `B+` terminals | BK/O | 38 | Alternator output (two parallel wires into C185) | S2 p15 | A |
| Alternator C185 terminal `S` (stator) | Connector C233 -> C231 -> choke heater | W/BK (white, black stripe) | 4 | Stator voltage to electric choke. Branch at C231 "TO ELECTRONIC ENGINE CONTROL ... 4.9L ONLY" | S2 p15 | A |
| Splice S203 | Alternator/regulator connector C186 terminal `A` | Y/W (yellow, white stripe) | 36 | Battery sense / field supply | S2 p15 | A |
| Ignition run feed at splice S401 | Connector C610 -> regulator connector C186 | LG/R (light green, red stripe) | 904 | Regulator turn-on from ignition switch. **Terminal is disputed - `S` vs `I` - see section 3** | S2 p15/p16 | A (wire), disputed (terminal) |
| Splice S203 side of shunt | Connector C610 -> C208A -> ammeter | R/O (red, orange stripe) | 655 | Ammeter lead | S2 p15 | A |
| Splice S202 side of shunt | Connector C610 -> C208A -> ammeter | Y/LG (yellow, light green stripe) | 654 | Ammeter lead | S2 p15 | A |
| Splice S202 | Connector C610 -> splice S101 | Y | 37 | Feed toward fuse links L and M | S2 p15 | A |
| Splice S101 -> fuse link M (14 GA green) -> S102 | Ignition switch BATT via S208 | Y | 37 | Ignition switch supply | S2 p15/p16 | A |
| Splice S101 -> fuse link L (16 GA orange) -> S103 -> S220 | Main light switch terminal B, and fuse panel | BK/O | 38 | Headlamp switch supply | S2 p15/p16 | A |
| Battery negative | G203 | BK | 57 | Battery ground | S2 p15 | A |

Other fuse links drawn at the starter relay on 1986 p15 [S2, conf. A]: S = 20 GA blue, circuit 37 Y, electric fuel pump control; N = 18 GA red, circuit 38 BK/O, "START/IGNITION (EEC)"; F = 16 GA orange, circuit 284 R, trailer; AX = 20 GA blue, circuit 37 Y, carburetor circuit. On p16: B = 16 GA yellow, trailer; P = 18 GA red, trailer lamps; C = 18 GA red, body marker lamps. On p26: T = 20 GA blue, circuit 787 PK/BK, electric fuel pump control.

Fuse link color code [S5 p12, conf. A]: blue = 20 GA, red = 18 GA, orange = 16 GA, green = 14 GA.

Alternator connector terminals as printed on 1986 p15 [S2, conf. A]:

| Connector | Terminals printed | Listed as |
|---|---|---|
| C185 | `B+`, `B+`, `S` | "Attached to alternator", 3 terminals |
| C186 | `A`, `S`, `I` | "Attached to alternator", 3 terminals |

Connector C610 (ammeter/charge connector) [S17 factory connector face view, conf. A for contents]: 4 cavities, brown, joining harness 14401 to harness 14305, carrying 655 R-O, 654 Y-LG, 904 LG-R, 37 Y. EVTM lists C610 as "Below voltage regulator" [S2 p17] and shows it at "Top Of RH Front Wheel Well (Gasoline Engine)" [S2 p20].

### 1.9 Charging circuit - external-regulator version (1985 EVTM p17, "With Ammeter", Bronco/F150-F350)

Included because the 1986 EVTM's own location figures still label a "VOLTAGE REGULATOR" on the RH fender apron, and the site owner documents uncertainty about exactly when F-series changed over (section 3).

| From (component/terminal) | To (component/terminal) | Wire color (vehicle harness) | Ford circuit # | Function | Source # | Conf. |
|---|---|---|---|---|---|---|
| Fuse link J -> splice S203 | Shunt -> splice S202 -> alternator `B` | BK/O | 38 | Alternator output | S12 p17 (full-page read) | A |
| Splice S203 | Voltage regulator terminal `A`; branch to radio noise capacitor | Y/W D (yellow, white dots) | 36 | Battery sense | S12 p17 (full-page read) | A |
| Voltage regulator terminal `F` | Alternator `F` (field) | O/LB (orange, light blue stripe) | 35 | Field | S12 p17 (full-page read) | A |
| Ignition run feed | Connector C610 -> voltage regulator terminal `S` | LG/R | 904 | Regulator turn-on on ammeter trucks | S12 p17 (full-page read) | A |
| Alternator `S` (stator) | C233 -> C231 -> choke heater | W/BK | 4 | Stator voltage to choke | S12 p17 (full-page read) | A |
| Ammeter leads | C610 / C208A | R/O and Y/LG | 655 and 654 | Ammeter | S12 p17 (full-page read) | A |

Regulator terminal names printed in the EVTM: `A`, `F`, `S`, and (warning-lamp version only) `I` [S10 p12/p14, S12 p15/p17, conf. A].

Ammeter vs warning lamp, how the wiring changes (1981 and 1985 EVTM print both versions) [S10 p12/p14/p16, S12 p15/p17, conf. A]:

- With warning indicator: circuit 904 LG/R runs from the indicator lamp (in parallel with a "500 OHMS" resistor, fed by 16 R/LG) through C612 to regulator terminal `I`. Regulator `S` gets circuit 4 W/BK from the alternator stator.
- With ammeter: no lamp. Circuit 904 LG/R runs from the ignition run feed through C610 to regulator terminal `S`. Regulator `I` is not drawn. Circuits 654/655 and the circuit 38 shunt are added.
- 1981 connector naming confirms the split: "C610 (WITH AMMETER) / C612 (WITHOUT AMMETER)" [S9 p9].

1981 vs 1985 difference worth knowing if an older harness section is ever grafted in: on 1981 p14 the regulator `A` wire is 38 BK/O and the alternator `B` wire is 36 Y/W D; on 1985 p17 it is the other way round (regulator `A` = 36 Y/W D, alternator `B` = 38 BK/O) [S10, S12, conf. A].

Alternator and regulator part data [S14 Master Parts Catalog scans, conf. A]:

| Item | Value |
|---|---|
| External regulator | 1982-on, all without IRA alternator: E2PZ-10316-A (GR-540-A), replaced by F0PZ-10316-A |
| Integral regulator | "85/ All - w/IRA alt., 4&6 cyl": E6TZ-10316-A (GR-784-A), "use with IRA alt." |
| Integral-regulator alternator, F-series | "E-F-U150/350 - w/integral regulator, 6&8, 60 amp": E6TZ-10346-A (GL-237), replaced by E9PZ-10346-A. The catalog chart gives no year for this row |
| External-regulator alternator, 60 amp | "E-F-U100/350 - w/o integral regulator, from 12/80": E2GZ-10346-C (GL-212) |
| Standard output | 40 amp standard on F-Series; 60 amp optional (site owner summarising Ford Truck Facts Books) - conf. B |

### 1.10 Starting circuit (1986 EVTM p26, p27, p30, p31)

| From (component/terminal) | To (component/terminal) | Wire color (vehicle harness) | Ford circuit # | Function | Source # | Conf. |
|---|---|---|---|---|---|---|
| Battery positive | Starter relay battery stud | R (cable) | - | Main feed. Cable: D1PZ-14300-AG, "10" long", 1980/86 F-U100/350 single battery | S1 p26, S15 | A |
| Starter relay starter stud | Starter motor | Cable (drawn R on p27, BK on 1981 p18) | - | Cranking current. Cable: E1TZ-14431-B, "45 1/2" long", 1980/86 F-U150/350 6-cyl 300 | S1 p27, S7 p18, S15 | A |
| Ignition switch `ST` | Clutch lockout switch (connector C190) | R/LB | 32 | Start command | S1 p30 | A |
| Clutch lockout switch | Connector C121 -> C128 -> C128 -> back to start/ignition page | R/LB | 32 | "CLOSED WITH CLUTCH DEPRESSED" | S1 p30 | A |
| Circuit 32 after C121 | Starter relay coil (small) terminal | R/LB | 32 | Energises relay. EVTM test: "touch a jumper between the R and R/LB terminals of the Starter Relay" | S1 p26/p33 | A |
| Starter relay case/bracket | Ground through mounting | - | - | "Make sure Starter Relay brackets are grounded tightly." | S1 p32 | A |
| Battery negative | G203, "RH side of engine" | BK | 57 | Main ground cable | S1 p26, S4 p11 | A |

Starter relay terminal names: the EVTM does not print letter names on the relay. It identifies terminals by wire ("R" battery and "R/LB"). The names "S" (start signal) and "I" (ignition bypass) come from specialist source S20 (conf. B).

Clutch safety switch on a 1986 manual-transmission truck [S1 p30/p31/p35, conf. A]:

- Diagram p30, column "WITH MANUAL TRANSMISSION": "CLUTCH LOCKOUT SWITCH - CLOSED WITH CLUTCH DEPRESSED", in circuit 32 R/LB.
- Location: "On bracket mounted on top of clutch pedal". Figure caption: "Clutch Starter/Interlock Switch".
- Connector C190: "At clutch lockout switch", gray, 2 terminals.
- Connector C128: "Near dual brake warning switch, on LH side of crossmember", gray, 18 terminals.
- Not established: whether every 1986 manual truck was actually built with the switch, or whether this truck still has it. 1981 EVTM text mentions only the automatic's steering-column interlock.

Battery cables and grounds:

| Item | Value | Source # | Conf. |
|---|---|---|---|
| Battery to starter relay | D1PZ-14300-AG (WC-8118), 10" long | S15 | A |
| Starter relay to starter, 300 six | E1TZ-14431-B (WC-8509), 45 1/2" long | S15 | A |
| Battery to ground, 300 with EEC under 8500 GVW, 1984/87 | E4TZ-14301-C (WC-8579), "49 1/2" long w/4" long ground lead, includes ground strap" | S15 | A |
| Battery to ground, alternate catalog row, 1984/86 F-U100/350 w/EEC 6-cyl 300 | E1TZ-14301-A (WC-8500), "38 3/4" long includes ground strap". Two rows overlap for this truck; which applies is not resolved | S15 | A |
| Cable gauge (any of the three) | NOT FOUND - catalog gives lengths only | - | - |
| Cable routing | Catalog illustration P-15439 "Battery Wiring and Related Parts", inset "Installation 300 C.I.D. Eng.": starter cable 14431 runs from relay to starter, ground cable 14301 bolts to the engine near the starter area with bolt 20330-S, clip 12A690 retains the cable | S15 | A |
| Engine-to-dash ground wire (14303) | 1984/86 F-U100/350: E4TZ-14303-A. 1980/83: no service part; "improvise from ... 8 ga. wire 20" long" with two eyelet terminals | S16 (MPC 14303) | A |
| Engine end of that wire | G208, "Near throttle position solenoid"; shown on the LH side of the 4.9L in p36 Fig. 4 | S4 p11, S1 p36 | A |
| Body end of that wire | G710, "LH side of dash panel" (firewall). The printed diagram says "FRAME"; the site owner's annotation corrects it to "Firewall" | S4 p10/p11, S16 | A / B |
| Battery-to-frame strap on gas trucks | Not shown. Site owner: "the only combined engine/frame ground cable is shown for the diesels" | S16 | B |
| G209 | "Forward of center of dash panel"; drawn on p26 as a BK wire between G208 (ENGINE) and G209 (FRAME) | S1 p26/p31 | A |
| Other body grounds | G701 "Behind I/P near RH side of radio" (main interior ground); G801 "On LH inner fender behind headlamps"; G802 "On RH inner fender behind headlamp" | S4 p11 | A |

### 1.11 Dual-tank selector, carbureted 4.9L (1986 EVTM p95, header "4.9L / 5.8L 4V W/8500")

| From (component/terminal) | To (component/terminal) | Wire color (vehicle harness) | Ford circuit # | Function | Source # | Conf. |
|---|---|---|---|---|---|---|
| Fuse panel position 15 (10 A), "HOT IN START OR RUN" | Fuel tank selector switch terminal 2 | R | 973 | Switch supply. Fuse 15 = "Auxiliary Fuel Tank Selector" | S3 p95, S5 p13 | A |
| Selector switch terminal 1 | Connector C127 -> fuel tank selector valve solenoid | BR/W (brown, white stripe) | 674 | Energises the valve solenoid. Diagram note: "OPERATES WHEN FRONT TANK IS SELECTED" | S3 p95 | A |
| Selector valve solenoid | Splice S155 -> C127 -> G701 | BK | 57 | Solenoid ground | S3 p95 | A |
| Selector switch terminal 5 | Connector C208A pin 4 -> fuel gauge | Y/W (yellow, white stripe) | 29 | Gauge signal (common) | S3 p95 | A |
| Selector switch terminal 4 ("FRONT") | Connector C127 -> front tank fuel gauge sender | DB/Y (dark blue, yellow stripe) | 673 | Front sender | S3 p95 | A |
| Selector switch terminal 6 ("REAR") | Connector C127 -> rear tank fuel gauge sender | Y/LB (yellow, light blue stripe) | 675 | Rear sender | S3 p95 | A |
| Both senders | Splice S154 -> S155 -> C127 -> G701 | BK | 57 | Sender grounds | S3 p95 | A |
| Ignition feed "HOT IN RUN OR ACCY" | 8 to 9 ohm resistance wire -> C208A pin 1 -> instrument voltage regulator | BK/LG then circuit 48 | 30, 48 | Gauge supply | S3 p95 | A |

Selector switch connector, as printed in the "Fuel Tank Selector Switch Terminals" inset (5 wires): 675 Y/LB, 29 Y/W, 973 R, 673 DB/Y, 674 BR/W [S3 p95, conf. A].

Selector valve connector on this engine: two wires, 674 BR/W and 57 BK (a solenoid, not a motor) [S3 p95, conf. A].

Factory description [S3 p99, conf. A]:

> "The selector valves for the 6.9L, 5.0L and 7.5L engines are motor driven valves, used to switch the Fuel Gage between front and rear sending units as well as to switch fuel sources. The 4.9L and 5.8L engines use a solenoid valve to switch fuel sources. The Selector Switch switches the sending units."

So on the 4.9L the dash switch itself switches the gauge between senders; the valve only switches fuel.

Do not use p96 for this truck: it is headed "F150-F350 7.5L engine with dual tanks / 5.8L 4V O/8500" and shows a 6-terminal switch and a motor-driven valve with circuits 786 and 789.

### 1.12 Firewall ("bulkhead") connectors

No single bulkhead connector is identified in the EVTM. The harness passes through the dash panel and breaks at a group of inline connectors on the engine side, at the LH (driver) side of the dash panel [S2 p14 Figs 1-2, p19 Fig 4; conf. A].

| Connector | EVTM location text | Color / terminals | Circuits from this file that pass through | Source # | Conf. |
|---|---|---|---|---|---|
| C121 | "Below junction block" (LH dash panel) | 8 terminals | 32 R/LB start circuit, drawn at C121 on two pages: p30 (after the clutch lockout switch, heading to C128) and p26/p27 (coming back from p30, heading to the starter relay). With EFI also 33 W/PK | S1 p26/p27/p30/p31 | A |
| C127 | "Below junction block" / "At LH dash" (F150-F350) | Gray, 4 terminals | 673 DB/Y, 675 Y/LB, 674 BR/W, 57 BK (fuel senders, selector valve, ground). On single-tank trucks 29 Y/W | S3 p95/p100, S4 p10 | A |
| C124 | "Lower side of LH dash panel" (Bronco equivalent of C127) | Black, 8 terminals | Fuel sender circuits on Bronco | S3 p95/p100 | A |
| C610 | "Below voltage regulator"; "Top Of RH Front Wheel Well (Gasoline Engine)" | Brown, 4 terminals | 655 R/O, 654 Y/LG (ammeter), 904 LG/R (regulator turn-on), 37 Y | S2 p17/p20, S17, S10 p16 | A |
| C321 | "LH fender apron near ignition module" | Black, 3 terminals | 20 W/LB (run), 32 R/LB (start), 33 W/PK on EFI | S1 p26/p27/p31 | A |
| C325 | "LH fender apron near ignition module" | Black, 4 terminals | 16 R/LG (coil feed), 39 R/W (temp sender), 31 W/R (oil pressure sender) | S1 p26/p31, S3 p95/p100 | A |
| C332 | 1986 p19 Fig 4 draws it on the LH side of the dash panel with the label "DURASPARK IGNITION SYSTEMS ONLY". The 1981 list says "Forward of RH side of dash panel" (years differ) | Black, 2 terminals (1981) | 1981 diagram: 640 R/Y H and 934 T/W to the "Throttle Kicker Vacuum Valve Solenoid" (6 cyl) or "Carburetor Vacuum Valve Solenoid" (8 cyl). 1986 circuits through C332 not read | S2 p19, S7 p19/p23 | A |
| C208A | "Attached to instrument cluster" | Gray, 18 terminals | Ammeter 654/655, fuel gauge 29, tach 11/60, gauge feed 48 | S2 p17, S3 p95/p100 | A |

Other items drawn at the LH dash panel in p19 Fig 4: windshield wiper motor, LH junction block, C751, C232, C901, C787, C417, C145, C146, and grounds G209 and G710.

Site-owner note [S13, conf. B]: circuit 37 is "a large yellow wire that is usually dead-ended below the brake master cylinder."

### 1.13 Ford wire-color abbreviations

Identical table in the 1981 EVTM p2 [S8] and the 1986 EVTM p1 [S6]. Conf. A.

| Code | Color | Code | Color |
|---|---|---|---|
| BL | Blue | N | Natural |
| BK | Black | O | Orange |
| BR | Brown | PK | Pink |
| DB | Dark Blue | P | Purple |
| DG | Dark Green | R | Red |
| GR | Green | T | Tan |
| GY | Gray | W | White |
| LB | Light Blue | Y | Yellow |
| LG | Light Green | | |

Convention, 1981 EVTM p2:

> "Where two colors are shown for a wire, the first color is the basic color of the wire. The second color is the dot, hash, or stripe marking. If D or H is given, the second color is dots or hash marks. If there is no letter after the second color, the wire has a stripe."
> Examples given: "BR/O is a brown wire with an orange stripe. R/Y D is a red wire with yellow dots. BK/W H is a black wire with white hash marks."

Convention, 1986 EVTM p1:

> "Where two colors are shown for a wire, the first color is the basic color of the wire. The second color is the stripe marking. It should be noted that the use of dots and hashes for circuit identification has been eliminated. Dots may still be encountered as an additional identification where the wire harness manufacturer has encountered multiple wires with the same identification colors (solid or stripe) in a connector and requested a deviation."

Also from the 1981 symbols page (p3): on component connector end views, "WIRE COLORS ARE LABELED FOR MATING HARNESS CONNECTOR". Fuse links are drawn as e.g. "20 GA BLUE".

Fuse color code for the blade fuses [S5 p13, conf. A]: 4 A pink, 5 A tan, 10 A red, 15 A light blue, 20 A yellow, 25 A natural, 30 A light green.

### 1.14 How a Duraspark II conversion is normally wired into a 1984-86 EEC-IV 4.9L truck

What the factory documents support (conf. A, from comparing 1986 EVTM p26, p27 and p31 [S1]):

1. The EEC truck's cab-side harness ends at two connectors on the LH fender apron near the module position: C321 (20 W/LB run, 32 R/LB start) and C325 (16 R/LG coil feed from splice S216, plus the temperature and oil pressure sender circuits).
2. Those are the same connector numbers and circuit numbers the factory Duraspark harness uses.
3. The 1.1 ohm resistance wire and the circuit 262 start bypass are present in the EEC truck's harness upstream of C325.
4. On the EEC page, circuit 20 (full run voltage, through C321) and the circuit 16/262 branch (through C325) both end at splice S305, which feeds the coil BATT terminal, the TFI module and the EEC. As drawn, S305 is beyond C321 and C325, i.e. in the engine-side harness rather than the cab-side harness. The diagram does not say which physical harness assembly contains S305; that is a reading of the schematic.

What conversion write-ups say (forum sources, conf. C):

- A donor DS-II engine harness is the usual method. "The wiring harness is quite simple. Typically, on one end, it has three plugs, one for the module, two that plug into the truck using the plugs that are already there. It has a crescent shape adapter for the coil, plug ins for the water temp. and oil pressure senders, and finally a plug for the distributor." Author's truck: '84 F150, 300 six, 4-speed, 4WD [S22].
- Parts added: DS-II distributor, blue-grommet module "on the inner driver's side fender", canister coil, 1976-83 style plug wires. "the wire that goes from the distributor to the coil on the '84-'86 TFI ignition is not compatible with the DSII coil" [S22].
- Reused: the truck's own connectors "that comes out of the firewall" [S22], and the factory resistance wire: "The consensus seems to be that the resistor wire is found in all bullnose trucks" [S24].
- Warning from the same thread: "A bigger and more important issue is the resistor bypass wire which was added on TFI trucks ... Very few people that do the DS2 conversion test the coil positive voltage to see if it is correct." [S24]. Electrically this is the same point as item 4 (TFI trucks feed the coil full voltage in RUN). The poster places the bypass at the splice next to the resistor wire ("3 in 1 out splice"); the factory p27 diagram draws the full-voltage tie at S305, beyond C321/C325. The two do not agree on where the tie physically is, so coil BATT voltage in RUN should be measured on the truck.
- Site-owner summary of trade-offs: "Plug-And-Play: If you find all the parts it is plug-and-play" and "Wire harness: These are becoming harder to find in usable form." The site's own DS-II wiring tab is marked under construction [S13, conf. B].

How this particular truck was converted (donor harness vs hand-spliced, where its coil feed and bypass actually come from) is NOT KNOWN from any source and must be traced on the vehicle.

---

## 2. Geometry & layout facts (for 3D modelling)

| Component | Location / mounting | Source # | Conf. |
|---|---|---|---|
| Ignition module (DS-II) | "Attached LH inner fender well" (1981, 1986). 1980: "LH fender apron". 1981 EVTM p9 Fig. 2 "At LH Inner Fender Well" shows the module with connectors C323, C321, C311 and C325 clustered beside it on short leads | S1 p31, S7 p23, S9 p9, S11 p17 | A |
| Module fastener count | NOT FOUND. Forum note: some owners "stack rubber washers between the module and the fender" | S22 | C |
| Ignition coil | On the engine, LH side, in a bracket (catalog items 12029 coil, 12043 bracket). EVTM location text reads "At distributor". 1981 p28 Fig. 1 and 1986 p36 Fig. 4 show it low on the LH side, forward of the distributor | S13 (P-15427), S7 p23/p28, S1 p31/p36 | A |
| Distributor | LH side of block, roughly mid-length, beside cylinders 3-4 in the firing-order diagram. Connector C322 hangs just rearward of it | S7 p28, S1 p36, S19 | A / B |
| Oil pressure switch/sender | LH side near the distributor ("LH rear of engine at oil filter", 4.9L) | S1 p36, S3 p99 | A |
| Coolant temperature sender (4.9L) | "Rear RH side of cylinder head" | S3 p99 | A |
| Engine ground G208 | LH side of engine below/behind the distributor area; text "Near throttle position solenoid" | S1 p36, S4 p11 | A |
| Starter relay | "On RH fender apron". Catalog illustration shows it screwed to the apron beside the battery, studs horizontal, with self-tapping screws (item 610957-S) through its bracket | S1 p31, S2 p14/p19, S15 (P-15439) | A |
| Fuse links | Bundled at the starter relay battery stud ("Fuse Links D,E,F,G,H and I" in p14 Fig. 3; "F, N, S, T" and "J" in p19 Fig. 1). Fuse links L and M: "Near RH fender apron and dash panel" | S2 p14/p17/p19 | A |
| Voltage regulator (if external) | "Mounted on RH fender apron", drawn just below/behind the starter relay. Radio noise capacitor "Attached to voltage regulator" | S2 p14/p17/p19, S10 p16 | A |
| C610 | Below the regulator, on top of the RH front wheel well | S2 p17/p20 | A |
| Battery | RH front of engine compartment (single-battery gas truck). An auxiliary battery, when fitted, is "LH front fender well behind headlights" | S15 (P-15439), S10 p16 | A |
| Alternator | RH side of the 4.9L, low front; bracket set in illustration P-15397 "Alternator Mounting Brackets 1980/86 E-F100/350 and U150 - 6 cyl. 300 (4.9L)". 1981 p28 Fig. 2 "RH Side Of 4.9 L Engine" shows it there | S14, S7 p28 | A |
| Starter motor | "Rear lower RH side of engine"; 1986 p19 Fig. 2 "Lower RH Side of Engine" shows it below the exhaust manifold with G203 beside it "(4.9L 6 CYL ONLY)" | S7 p23, S2 p19 | A |
| G203 (battery ground on engine) | "RH side of engine" | S4 p11 | A |
| G710 (engine-to-body ground, body end) | LH side of dash panel, next to C332 and above C787 in p19 Fig. 4 | S2 p19, S4 p11 | A |
| Firewall connector group | LH side of dash panel: round harness grommet with C121 and C127 immediately below it, LH junction block above and outboard, wiper motor at upper left | S2 p14/p19 | A |
| Clutch lockout switch | On a bracket on top of the clutch pedal, plunger type, with 2-wire connector C190 | S1 p31/p35 | A |
| C128 | LH side of center crossmember (p35 Fig. 3) | S1 p31/p35 | A |
| Fuel tank selector switch | "Center of I/P" | S3 p99 | A |
| Fuel tank selector valve (solenoid) | "Mounted on LH side frame member behind cab". Figure: "LH Side of Mainmember Aft of Cab - 3-Port Fuel Selector Valve", bolted to the outside face of the frame rail with two bolts shown | S3 p99/p100 | A |
| Front tank sender | "On tank in front of rear axle" | S3 p99 | A |
| Rear tank sender | "On tank behind rear axle" | S3 p99 | A |
| Fuse panel | Behind LH instrument panel; turn signal flasher plugs into its upper left corner | S2 p14, S5 p13 | A |
| Ignition resistance wire | Inside the instrument-panel harness between the headlamp-switch takeout (S401) and the ignition-module takeout (S216). Forum: "the pink wire with a rubbery feel to it" | S2 p17, S1 p31; S24 | A; C |

Harness routing facts supported by sources:

- Start circuit 32 leaves the cab at C121 (LH dash panel), goes down to C128 on the LH side of the center crossmember and returns, then crosses to the starter relay on the RH apron and also branches to C321 on the LH apron [S1 p27/p30/p35].
- Charge circuits 37/654/655/904 cross between cab and RH apron through C610 [S2 p15, S17].
- Fuel sender and selector-valve wires leave the cab at C127 and run rearward along the LH frame rail to the valve and tanks [S3 p95/p100].
- The DS-II engine-side harness (catalog item 14289) runs from the LH apron connectors to the coil, distributor and senders on the LH side of the engine [S13 P-15427].

---

## 3. Conflicts between sources

1. **Start bypass source.** Factory F-series EVTM (1980, 1981, 1986): ignition switch terminal I2, circuit 262 BR/PK, into splice S216 [S11, S7, S1]. Generic specialist description: "bypassed by a wire from the 'I' terminal on the starter relay" [S20]. Both are recorded. The EVTM is the authority for how Ford built these trucks; a converted truck could have either.

2. **Ballast resistance value.** EVTM: 1.1 ohm (1981) / 1.1 +/- 0.05 ohm (1986) [S7, S1, S2]. Specialist source: "a length of resistance wire (0.8 to 1.6 ohms)" [S20]. A search result also attributed "0.8 to 1.6 ohms" to coil primary resistance in a forum post; that post was not opened. EVTM coil primary: 1.17 ohm (1981) vs 1.13-1.23 ohm (1986).

3. **Module ground wire color at the module.** 1980 EVTM p17 labels the module wires BK, P, O, G [S11]. 1981 p18 and 1986 p26 label the same wire BK/LG at the module [S7, S1]. Specialist sources call the module wire black [S20, S21]. Harness side is BK/LG, circuit 60, in all three years.

4. **Module green wire label.** 1980: "G". 1981/1986: "DG". Same wire.

5. **1986 alternator type.** The 1986 EVTM schematic and text describe an alternator "with integral Voltage Regulator" with connectors C185/C186 on the alternator [S2 p15/p17]. The same manual's location figures (p14 Fig. 3, p19 Fig. 1) and component list still show a "Voltage Regulator ... Mounted on RH fender apron" and a "Radio Noise Capacitor ... Attached to voltage regulator". Site owner: the 1G external-regulator unit was used "from about 1965 to 1985"; TSB 96-21-4 "shows the 2G was used in the F-Series trucks from 1986 through 1994"; but "I can't point to any entry in the MPC that shows when the 2G was introduced on the F or U-series trucks ... I have heard that some 86's came with it" [S14]. Two forum owners of 1986 F-150 300 trucks report a factory 2G [S23]. Conclusion: not resolved for this specific truck; look at the alternator.

6. **Regulator turn-on terminal for circuit 904 LG/R on the 1986 integral unit.** The scan of 1986 p15 on Gary's site has been edited (file name "page-15-edited-for-lg-r") and carries a red note: "The 1986 EVTM incorrectly shows the LG/R wire connected to terminal 'I'." In the edited image the LG/R wire lands on `S` of C186 and `I` is empty. So: unedited factory page = `I`; site-owner correction = `S`. Forum corroboration of the correction: "The 2G harness has two wires from the voltage regulator: A (yellow) and S (green/red). In it's original configuration, the 'I' terminal on the alternator has no wire, and the stator wire runs to the electric choke." (1986 F-150 300) [S23]. A second poster in that thread says in general terms "'I' is the lightgreen/red wire", then allows "Possibly the 86's with the ammeter where different". The original poster closes the thread saying his harness is correct because "My truck does not have an idiot light but a ammeter." The 1985 external-regulator ammeter diagram puts 904 LG/R on regulator `S` [S12], consistent with the correction.

7. **1981 vs 1985 colors on regulator A and alternator B** (36 Y/W and 38 BK/O swap) - see 1.9. Year difference, not an error.

8. **Ignition coil location text.** EVTM lists "Ignition Coil ... At distributor" [S1 p31, S7 p23]; the catalog illustration and EVTM engine views show it in its own bracket on the LH side of the block, forward of the distributor [S13, S1 p36].

9. **C325 description.** 1980 EVTM: "Near ignition module ... Round, 8 terminals" [S11]. 1981 and 1986: black, 4 terminals [S7, S1]. Likely a year change; not resolved.

10. **C610 location.** Factory connector face view text reads "IN ENG. COMPARTMENT L.H. FORWARD BELOW ALTERNATOR REGULATOR" as best it can be read [S17; year of that drawing not stated]. EVTM puts C610 on the RH fender apron / top of RH front wheel well [S2 p20, S9 p9]. EVTM figures are clearer; the face-view text is a low-resolution read.

11. **G710 "FRAME" vs firewall.** Printed diagram label says FRAME; the ground list says "LH side of dash panel"; the site owner calls FRAME "a mis-print" [S4, S16].

12. **Tach lead note on 1986 p26.** The printed page marks the circuit 11 tachometer branch "8 CYL ONLY"; the site owner has crossed that out and written "Wrong". Unedited factory text = 8 cyl only; site-owner view = applies to the six as well.

13. **Fuel selector operation text vs diagram.** p99 text: "Current flows from Fuse 15 through the switch to energize the motor driven Tank Selector Valve. Fuel is now drawn from the rear tank." p95 diagram for the 4.9L solenoid valve: "OPERATES WHEN FRONT TANK IS SELECTED". The p99 sentence describes the motor valve; for the 4.9L solenoid the p95 diagram note is the specific statement, and the p99 troubleshooting hint agrees with it: "FUEL TANK SELECTOR SOLENOID DOES NOT WORK - Check power at solenoid with switch in FRONT position." Which tank is the de-energised default on the 4.9L follows from those two statements (rear), but is not separately stated in words.

13a. **Year differences in location text (not errors).** G701: 1981 "Behind I/P near LH side of radio", 1986 "Behind I/P near RH side of radio". C332: 1981 "Forward of RH side of dash panel", 1986 figure shows it at the LH side of the dash panel. Oil pressure unit on the six: 1981 "Oil Pressure Switch ... LH front of engine at oil pump", 1986 "Oil Pressure Sender (4.9L) ... LH rear of engine at oil filter". Use the 1986 values for this truck's body harness; the engine-side DS-II harness on this truck may follow the earlier layout.

14. **Battery ground cable.** Two overlapping catalog rows for a 1986 300 with EEC: E1TZ-14301-A (38 3/4") and E4TZ-14301-C (49 1/2", "U/8500 GVW") [S15].

15. **Firing order sources.** Both sources found agree on 1-5-3-6-2-4. A search summary mentioned one forum poster writing "153624" for an inline six, which is the same order.

---

## 4. NOT FOUND / unverified

- Physical cavity layout (face view) of module connectors C321 and C323, and of distributor connector C322.
- Stator (pickup) pigtail wire colors from a factory source. Commonly quoted, unverified by factory text: orange, purple, black.
- Markings embossed on the DS-II canister coil and the horseshoe connector's terminal assignment by position. Commonly quoted, unverified: coil towers marked "BAT" and "DEC" (or "TACH"). EVTM schematic names are BATT and TACH.
- Module mounting fastener count, size and torque.
- Distributor hold-down bolt size and torque; factory statement of rotation direction in words.
- Exact clock position of the #1 cap tower relative to the engine from a high-resolution factory figure.
- Battery cable and ground cable wire gauges.
- Where the "4" long ground lead" on battery ground cable E4TZ-14301-C terminates. (The EVTM does show a one-terminal connector C101 "At battery ground pigtail" feeding EEC ground circuit 60 BK/LG; a link between the two is not stated anywhere.)
- Starter relay terminal letter names from a factory source ("S"/"I" come from a specialist page).
- Whether every 1986 manual-transmission F-150 was built with the clutch lockout switch.
- Whether a base-cluster 1986 F-150 (no tachometer) has circuit 11 DG/Y routed to the cluster connector.
- Fuel gauge sender resistance for the gasoline 4.9L. (The 1986 diesel page p98 prints "8 OHMS FULL / 85 OHMS EMPTY"; the gasoline page p95 prints no value. p100 gives gauge test resistors of "10 ohm (high) and 73 ohm (low)".)
- Chilton/Haynes text: none could be retrieved. AutoZone-hosted Chilton guides were not found in search.
- Ford factory shop manual sections on Gary's Garagemahal (1985 shop manual DS-II/TFI section, 1986 "Alternator - Integral Regulator" section, 1985 1G alternator/regulator section, 1980 Engine Diagnosis, TSB 96-21-4, Light Truck Facts Book spec sheets): these are embedded OneDrive PDFs whose download links require a sign-in, and they **were not read**. Anything they would settle (module pin views, alternator terminal names in words, IAR ammeter wiring, torque values) remains open. A person can open them in a browser from the pages listed under S13 and S14.
- 1986 EVTM p147 ignition switch terminal table (would confirm exactly which positions energise I1, I2, ST): not read.
- 1986 full wiring diagram (Google Drive embed on Gary's site): not read.
- Gary's "Bullnose Library" standard wire/circuit-number page: page returned no content.
- How this specific truck's conversion was wired.

---

## 5. Sources

Image URLs are given for the pages actually read. Base for all Garagemahal uploads: `https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/`

| # | URL | Title | What it is | Years covered |
|---|---|---|---|---|
| S1 | https://www.garysgaragemahal.com/start--ignition.html | 1986 EVTM: Start & Ignition for Gasoline Engines, pp. 26-46 | Scans of Ford Electrical & Vacuum Troubleshooting Manual, Bronco/F150-F350. Pages read: p26 `1986-bronco-f150-350-evtmjpg-page28-wrong_orig.jpg` (carries a site-owner "Wrong" mark), p27 `688612_orig.jpg`, p28 `6916859_orig.jpg`, p29 `3623547_orig.jpg`, p30 `8895698_orig.jpg`, p31 `1516451_orig.jpg`, p32 `4811535_orig.jpg`, p33 `6679795_orig.jpg`, p34 `9208415_orig.jpg`, p35 `2858853_orig.jpg`, p36 `3568956_orig.jpg`, p43 `9161771_orig.jpg` | 1986 |
| S2 | https://www.garysgaragemahal.com/charge--power-distribution---gasoline-engines.html | 1986 EVTM: Charge and Power Distribution - Gasoline Engines, pp. 14-20 | Same manual. p14 `9210476_orig.jpg`, p15 `page-15-edited-for-lg-r_orig.jpg` (site-owner edited), p16 `9058145_orig.jpg`, p17 `3441215_orig.jpg`, p18 `1458357579.png`, p19 `3350969_orig.jpg`, p20 `5062877_orig.jpg` | 1986 |
| S3 | https://www.garysgaragemahal.com/fuel-tank-selector--gauges1.html | 1986 EVTM: Fuel Tank Selector & Gauges, pp. 95-101 | Same manual. p95 `2630970_orig.jpg`, p96 `1431222_orig.jpg`, p98 `1809531_orig.jpg`, p99 `2572875_orig.jpg`, p100 `8470040_orig.jpg`, p101 `6242051_orig.jpg` | 1986 |
| S4 | https://www.garysgaragemahal.com/grounds1.html | 1986 EVTM: Grounds, pp. 5-11 | Same manual. p10 `page-10_orig.jpg` (site-owner annotated), p11 `3393280.jpg` | 1986 |
| S5 | https://www.garysgaragemahal.com/fuse-panel--circuit-protection.html | 1986 EVTM: Fuse Panel and Circuit Protection, pp. 12-13 | Same manual. `3237433_orig.jpg`, `2247669_orig.jpg` | 1986 |
| S6 | https://www.garysgaragemahal.com/introduction--general-information.html | 1986 EVTM: Introduction & General Information | Same manual. p1 `9719909.jpg` (color abbreviations) | 1986 |
| S7 | https://www.garysgaragemahal.com/start-ignition--carb-circuits.html | 1981 EVTM: Start, Ignition, & Carb Circuits, pp. 18-29 | Ford EVTM, Bronco/F100-F350. p18 `7020620_orig.jpg`, p19 `2052434_orig.jpg`, p22 `8872157_orig.jpg`, p23 `8617245_orig.jpg`, p24 `1362479_orig.jpg`, p25 `5710318_orig.jpg`, p26 `5702605_orig.jpg`, p28 `3742964_orig.jpg`, p29 `5756035_orig.jpg` | 1981 |
| S8 | https://www.garysgaragemahal.com/how-to-use-this-manual.html | 1981 EVTM: How To Use This Manual, pp. 2-5 | Same manual. p2 `_9929889_orig.jpg`, p3 `9455803_orig.jpg` | 1981 |
| S9 | https://www.garysgaragemahal.com/grounds.html | 1981 EVTM: Grounds, pp. 6-9 | Same manual. p8 `7185593_orig.jpg`, p9 `1777534_orig.jpg` | 1981 |
| S10 | https://www.garysgaragemahal.com/charge--power-distribution.html | 1981 EVTM: Charge and Power Distribution, pp. 12-17 | Same manual. p12 `8392841_orig.jpg`, p14 `7584698_orig.jpg` (carries site-owner gauge notes in red), p16 `6206309_orig.jpg` | 1981 |
| S11 | https://www.garysgaragemahal.com/startingignition-systems.html | 1980 EVTM: Starting/Ignition Systems, pp. 15-19 | Ford EVTM, 1980 Bronco & F-Series. p15 `1980-evtm-color-17_orig.jpg`, p17 `1980-evtm-color-19_orig.jpg` | 1980 |
| S12 | https://www.garysgaragemahal.com/charge--power-distribution-gas.html | 1985 EVTM: Charge & Power Distribution (Gas), pp. 14-22 | Ford EVTM. p15 `1985-etm-page15_orig.jpg`, p17 `1985-etm-page17_orig.jpg` | 1985 |
| S13 | https://www.garysgaragemahal.com/ignition.html | Gary's Garagemahal - Ignition | Ford Master Parts Catalog scans (illustration P-15427 `ignition-wiring-300-six_orig.jpg`, P-16612 `six-cylinder-distributor-illustration_orig.jpg`; listings `published/ignition-module-1_1.jpg`, `published/identification-chart_1.jpg`, `published/12029-coil.jpg`, `12106-dist-cap_orig.jpg`, `12200-rotor_orig.jpg`, `12a217-adaptor_orig.jpg`) plus site-owner commentary and blue annotations | 1980-86 (catalog rows run to 1989) |
| S14 | https://www.garysgaragemahal.com/alternators.html and https://www.garysgaragemahal.com/96-21-04-2g-alternator-repair.html | Gary's Garagemahal - Alternators; TSB 96-21-4 summary | Master Parts Catalog scans (`alternator-application-1_1_orig.jpg`, `-3_1_orig.jpg`, `-4_1_orig.jpg`, `regulator_2_orig.jpg`, `300-six-mounting_orig.jpg` = illustration P-15397) plus site-owner commentary. The TSB PDF itself was not readable | 1980-86+ |
| S15 | https://www.garysgaragemahal.com/battery-cables.html and https://www.garysgaragemahal.com/battery-to-ground.html | Gary's Garagemahal - Battery Cables; Battery to Ground Cables | Master Parts Catalog scans, groups 14300/14301/14431 (`3984359.jpg`, `3197569.jpg`, `7096922.jpg`, `9026400.jpg`) and illustration P-15439 (`published/starter-cable-routing.jpg`) | 1980-86+ |
| S16 | https://www.garysgaragemahal.com/ground-wires.html and https://www.garysgaragemahal.com/engine-to-firewall-ground.html | Gary's Garagemahal - Ground Wires; Engine to Firewall Ground Wire | Site-owner summary table of EVTM grounds (`1459016481.png`), Master Parts Catalog group 14303 scan (`8624053_orig.jpg`), annotated EVTM crop (`487396.jpg`) | 1980-86 |
| S17 | https://www.garysgaragemahal.com/electrical-connectors.html and https://www.garysgaragemahal.com/connectors.html | Gary's Garagemahal - Electrical Connectors; Connectors | Factory wiring-diagram connector face views (`c-610_orig.jpg` read) and site-owner notes on connector families | 1980-86 (drawing year not stated) |
| S18 | https://www.garysgaragemahal.com/distributors.html | Gary's Garagemahal - Distributors | Catalog illustrations and pickup coil spec text | 1980-86 |
| S19 | https://workshop-manuals.com/ford/bronco/l6-300_4.9l_vin_y_1-bbl/powertrain_management/ignition_system/firing_order/component_information/specifications/ ; .../ignition_system/ignition_ballast_resistor/component_information/locations/ ; .../ignition_system/pick-up_coil_ignition/component_information/specifications/electrical_specifications/ ; image `https://workshop-manuals.com/ford/bronco/l6-300_4.9l_vin_y_1-bbl/Page-640001.png` | 1983 Ford Bronco L6-300 4.9L VIN Y 1-bbl | Third-party hosted service-information database (site describes it as "factory manual"; format resembles an aftermarket service database). Same engine family, Bronco not F-150 | 1983 (pickup spec row says 1981-88) |
| S20 | https://www.therangerstation.com/tech/duraspark-ii-ignition-basics/ | Wiring The Duraspark II | Specialist tech article, generic DS-II, cites no sources | Generic |
| S21 | http://bzerob.com/library/ford/ford-DS2morenotes.html | Bob's Garage Library - More Duraspark notes | Specialist notes; source of the grommet color identifications reused on S13 | Generic |
| S22 | https://www.ford-trucks.com/forums/1012000-duraspark-ii-conversion-how-to.html | "Duraspark II Conversion - How To" | **Forum post** (user dyingtolive, 2010-11-20), '84 F150 300 six 4x4 | 1984-86 |
| S23 | https://www.ford-trucks.com/forums/989548-86-f150-and-3g-alternator-wiring.html | "86' F150 and 3G alternator wiring" | **Forum thread** (users SoloF150, Franklin2, JimsRebel; 2010-09-06), 1986 F-150 300 six | 1986 |
| S24 | https://www.ford-trucks.com/forums/1321084-idendify-this-plug-actually-this-socket-2.html | "Identify this plug... actually this socket", page 2 | **Forum thread** (users JimsRebel, ArdWrknTrk; 2014-06-20) | 1980-86 |
| S25 | https://www.f150hub.com/specs/ford-300.html | Ford 300 cid (4.9L) I-6 specs | Enthusiast spec page; credits "Ford Motor Company, F-Series owners manual" | 1965-96 |

Site-owner annotations present on factory scans used in this file (none are factory text):

- S2 p15: LG/R wire redrawn to terminal `S`, with red note about terminal `I`.
- S1 p26: "8 CYL ONLY" on the circuit 11 tachometer branch crossed out, marked "Wrong".
- S4 p10: header "EEC ONLY" struck and replaced with "Gas Engines"; "FRAME" under G710 struck and replaced with "Firewall"; note "Used with EEC only" with a pointer line into the G710 / C787 area (exactly which wire it refers to is not clear from the scan).
- S10 p14: red "10 gauge" / "12 gauge" notes beside fuse links M and L.
- S13/S14 catalog scans: blue grommet-color and "Internal regulator" notes, yellow/green highlighting.
