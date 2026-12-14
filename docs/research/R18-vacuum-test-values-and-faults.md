# R18 - Vacuum, electrical test values, faults and shop prep

Research date: 2026-12-11. Vehicle and rules: `docs/VEHICLE_SPEC.md`. Values already in the spec or R1-R16 are only pointed to.

## How to read this file

- **Conf.**: **A** = Ford or component maker. **B** = Chilton, catalog, service database, or a site restating a Ford book. **C** = forum or general reference. **NOT FOUND** = no value; do not fill it in.
- **Read**: **P** = the page's text was read through a web reader that summarises. The Chilton and Ford 1987 texts are OCR and the reader cannot see drawings or scans, so **check a P value against the page image before it goes into the spec**. **X** = only a search engine's excerpt was seen; the page itself was not opened. **R** = from this project's earlier research.
- **Calc** marks arithmetic done here. It is not a printed value.
- The Ford 1987 manual is one year newer than the truck and covers all engines unless a row says otherwise.
- Two texts were cut off by the reader. Chilton stops at page 7-3 (no brakes, axles or most of the transmission chapter). Ford 1987 stops early in group 15 (no clutch/transmission 16, charging 31 or instruments 33).

## A. Vacuum

### A1. Hose inside diameters

| Hose | Value | Conf. | Read | Source |
|---|---|---|---|---|
| Distributor vacuum advance | 3/16 in (already in the spec, forum only); nothing better found | C | R | spec S422 |
| PCV | NOT FOUND | - | - | - |
| Power brake booster | NOT FOUND | - | - | - |
| Choke pulldown | 5/32 in | A | R | spec S301, S302 |
| Canister purge, bowl vent | NOT FOUND | - | - | - |

### A2. Gauge readings

| Condition | Gauge shows | Conf. | Read | Source |
|---|---|---|---|---|
| Normal, warm, idle, neutral | 18-21 in-Hg. Printed as the brake vacuum system test for the 1987 light-truck line, not for the 4.9L alone | A | P | [Ford 1987, 12-01-5/6][F87] |
| Below 18-21 in-Hg at idle | Ford's reading: the engine needs a tune-up | A | P | [Ford 1987, 12-01-6][F87] |
| Any 4.9L-specific figure | NOT FOUND | - | - | - |
| General range in trade references | 17-22 in-Hg, steady needle | C | X | [search result, e.g. Motor][MOTOR] |
| Altitude | Subtract about 1 in-Hg per 1000 ft above 2000 ft | C | X | same search |
| Steady vacuum leak | Low and steady; no number printed | C | X | same search |
| Late ignition or valve timing | Low and steady, so it looks like a leak; no number printed | C | X | same search |
| Sticking valve | Normal, with an intermittent flick down of about 4 in-Hg | C | X | same search; the excerpt did not say which page |
| Leaking valve | Fluctuates at idle, steadies as speed rises | C | X | same search |
| Opening the throttle | NOT FOUND | - | - | - |
| Engine off, booster circuit | More than 1 in-Hg lost in one minute is a failure | A | P | [Ford 1987, 12-01-6][F87] |

### A3. Distributor vacuum source and advance

| Item | Value | Conf. | Read | Source |
|---|---|---|---|---|
| YFA distributor port: ported or manifold | NOT FOUND | - | - | - |
| Clue | A ported vacuum switch, where fitted, swaps the "normal source" for an alternate one during prolonged idle or overheating. That suggests a ported normal source, but it is an **inference** and Chilton does not say it of this engine | B | P | [Chilton 4-9][CH] |
| Advance start, full in-Hg and degrees, 1981 300 six | NOT FOUND as a Ford figure | - | - | - |
| Same, unofficial | Parts listing: starts at 5 in-Hg. One owner's bench log: 10 degrees of vacuum advance in all | C | X | [ford-trucks thread][FT-ADV] and others; the site refuses automated reading |
| Where the real one probably is | Service database page for the 1983 4.9L: the chart is an image, not read | - | P | [distributor timing advance][WM-ADV] |

### A4. Booster check (Ford)

| Step | Value | Conf. | Read | Source |
|---|---|---|---|---|
| Function test | Engine off, pump out all vacuum, hold the pedal, start: the pedal must move down. No movement: do the vacuum test | A | P | [Ford 1987, 12-01-5][F87] |
| Supply | 18-21 in-Hg at warm idle in neutral | A | P | [Ford 1987, 12-01-5/6][F87] |
| Hold | Not more than 1 in-Hg lost in one minute after shut-off; otherwise suspect the check valve and plumbing | A | P | [Ford 1987, 12-01-6][F87] |
| Check valve on a hand pump | 15-20 in-Hg applied, must hold. From a later Ford, not this truck | B | X | [service database, other Fords][WM-CV] |

## B. Electrical test values

| Item | Value | Conf. | Read | Source |
|---|---|---|---|---|
| Battery open-circuit, full charge | NOT FOUND as a Ford figure | - | - | - |
| Battery, general | Well charged is over 12 V; under 11.5 V may be insufficient | B | P | [Chilton 6-6][CH] |
| Battery specific gravity | 1.20-1.26. The limit between cells is an OCR error in the text; ignored | B | P | [Chilton 1-14][CH] |
| Regulated voltage, absolute range | NOT FOUND. Both sources print a rise over the battery's own voltage, measured first ("base") | - | - | - |
| Charging, no load | 1500 rpm: base plus not more than **2.5 V** | B | P | [Chilton 3-4/3-5][CH] |
| Same, disputed | Off idle: base plus not more than **2.0 V** | B | P | [service database, 1983 4.9L][WM-REG] |
| Charging, loaded | About 2000 rpm, headlamps on, blower high: base plus at least **0.5 V** | B | P | [Chilton 3-5/3-6][CH]; [database][WM-REG] agrees |
| External regulator F terminal to ground | More than 2.4 ohm | B | P | [Chilton 3-6][CH] |
| Alternator ratings, F-series | 40 A standard, 60 A optional. 70 A on Bronco only; 100 A not offered on either | B | P | [site text from Ford Facts books][GG-ALT] |
| Same, disputed | Ford's 1986 wiring manual sizes fuse link J for 40/60 A or 70 A | A | R | R4, S402 |
| Which type in 1986 | Integral-regulator in the 1986 shop manual, external in 1985; the site could not date the F-series change. Still open in the spec | B | P | [same][GG-ALT] |
| Engine-to-alternator pulley ratio, 300 six | 2.52:1 (60 A), 2.40:1 (70 A) | B | P | [same][GG-ALT] |
| Starter current draw, cranking voltage | NOT FOUND | - | - | - |
| Drop, battery + to starter terminal | 0.5 V maximum | B | X | [Motorcraft positive-engagement starter, filed for a 1982 3.3L car][ARHQ]; the site refused the connection |
| Drop, battery + to relay battery stud | 0.1 V maximum | B | X | same |
| Drop, starter ground | NOT FOUND | - | - | - |
| Starter relay pull-in coil resistance | NOT FOUND | - | - | - |
| Choke heater resistance; voltage at the stator tap | NOT FOUND | - | - | - |
| Fuel sender, full / empty | Gauge test resistors: 10 ohm (high), 73 ohm (low). These are test resistors, not a printed sender range | A | R | R4, 1986 EVTM p100 |
| Same, unofficial | 8-12 ohm full, 70-73 ohm empty, Fords through 1986 | C | X | [Fordification][FORDIF] |
| Instrument voltage regulator output | NOT FOUND | - | - | - |
| Tank selector valve solenoid resistance | NOT FOUND | - | - | - |
| Tank selector fuse | Position 15, 10 A, hot in START or RUN | A | R | R4, 1986 EVTM |
| Mechanical fuel pump pressure | 5 psi; replace outside 4-6 psi. The engine it applies to was not confirmed | B | P | [Chilton 5-18/5-19][CH] |

### B2. Duraspark II readings

Chilton's own caution: never probe the module side of the connectors.

| Test | Good reading | Conf. | Read | Source |
|---|---|---|---|---|
| Module white wire, cranking | 8-12 V (circuit test). The start-mode test says within 1 V of battery instead | B | P | [Chilton 2-11, 2-14][CH] |
| Module red wire, RUN | Battery voltage, plus or minus 0.1 V. The run-mode test allows 1 V | B | P | [Chilton 2-11, 2-14][CH] |
| Module green wire, RUN | Battery voltage, plus or minus 0.1 V | B | P | [Chilton 2-11][CH] |
| Module black wire to ground | No measurable resistance | B | P | [Chilton 2-11, 2-14][CH] |
| Orange to purple | 400-1000 ohm. The other Chilton page is an OCR error ("400-8000"); Ford's figure is in the spec | A | R | spec S401; [Chilton 2-13/2-14][CH] agrees |
| Orange or purple to ground | Over 70,000 ohm each | A | R | spec S401; Chilton agrees |
| Coil BATT, RUN, coil negative jumpered to ground | **4.9-7.9 V**. Below: primary wiring. Above: resistance wire | B | P | [Chilton 2-12][CH] |
| Coil BATT, RUN, as fitted | Calc: 12.6 V x 1.17 / (1.1 + 1.17) = 6.5 V, from the spec's two resistances, ignoring the rest of the wiring. Inside Chilton's window | Calc | - | spec |
| Coil BATT, cranking | Within 1 V of battery | B | P | [Chilton 2-14][CH] |
| Coil resistances | Use Ford's, in the spec. Chilton prints 0.3-1.0 ohm and 8,000-11,500 ohm, which disagree | A | R | spec S401; [Chilton 2-12][CH] |
| Plug wire | 5000 ohm per foot maximum | B | P | [Chilton 2-12][CH] |
| Pickup needle swing when cranking | NOT FOUND (OCR reads "72 V") | - | P | Chilton 2-14 |

## C. Faults

| Fault | Cause and printed test | Conf. | Read | Source |
|---|---|---|---|---|
| No spark, run mode | RUN, tap the distributor, look for a spark. If none: unplug the green/black connector and jumper the two leads; a spark should follow each time the jumper opens. Spark: look at the pickup (orange/purple) or the module's supply. No spark: look at the black ground and the green coil path | B | P | [Chilton 2-13/2-14][CH] |
| Bad pickup coil | Outside 400-1000 ohm, or under 70,000 ohm to ground | A | R | spec S401 |
| Bad module | No direct test found; by elimination once wiring, pickup and coil pass | B | P | [Chilton 2-11 to 2-14][CH] |
| Fires in START, dies in RUN | In START, circuit 262 feeds the coil round the resistance wire; in RUN only circuit 16, through the wire, does. So an open resistance wire, or no RUN feed, gives this. **Inference** from Ford's diagram. Tests: coil BATT in RUN under 4.9 V; module red wire not at battery voltage in RUN | A wiring, B test | R, P | R4; [Chilton 2-11, 2-12][CH] |
| Conversion error: coil fed 12 V in RUN | Coil BATT above 7.9 V in the same test | B | P | [Chilton 2-12][CH]; spec warning |
| No crank | Circuit 32 runs through the clutch switch to the relay (R4). Printed test for the relay or switch: NOT FOUND | A wiring | R | R4 |
| Not charging | No-load and loaded tests in section B; below base + 0.5 V loaded is a failure | B | P | [Chilton 3-4 to 3-6][CH] |
| Hard brake pedal | Ford's list, in order: overload; low vacuum or leaking hose; blocked booster air filter; binding booster or pedal linkage; worn booster; worn, glazed, contaminated or wrong linings; shoes fitted wrongly; seized wheel cylinder or caliper; restricted line or hose. Tests: A4 | A | P | [Ford 1987, 12-01-8][F87] |
| Stumble on acceleration | The YFA pump is a **diaphragm**, not a piston. A printed stumble test: NOT FOUND | A construction | R | R3 |
| Rough idle, vacuum leak | Low steady gauge (A2). PCV: a finger over the valve inlet should feel strong vacuum | B | P | [Chilton 4-2][CH] |
| NP435 grinds into 2nd | 2nd, 3rd and 4th are synchronized; 1st and reverse are not, so grinding into those is normal. What wears and Ford's diagnosis chart: NOT FOUND | A | R | spec S502 |
| Manual hub will not lock | Six-capscrew hub with a knob. FREE is counterclockwise with the transfer case in 2H. Ford says **do not pack the cap with grease**. A printed fault test: NOT FOUND | A | P | [Ford 1987, 11-12-2/3][F87] |
| Selector draws from one tank | Fuse 15, switch, valve wiring (R4). Printed test and valve resistance: NOT FOUND | A wiring | R | R4 |
| Clutch will not release | Reservoir on DOT 3 fluid. Bleeding and printed diagnosis: NOT FOUND (text cut off) | B | P | [Chilton 1-26/1-27][CH] |

## D. Shop prep

| Item | Value | Conf. | Read | Source |
|---|---|---|---|---|
| NP435 lubricant | SAE 85W/90 gear oil, "all models". Fills the gap beside Ford's ESP-M2C83-C | B | P | [Chilton 1-23][CH] |
| BW1345 fluid | Dexron II automatic transmission fluid | B | P | [Chilton 1-25][CH] |
| BW1345 capacity | NOT FOUND (chart unreadable); fill to the filler hole | B | P | [Chilton 1-25][CH] |
| Clutch fluid | DOT 3 brake fluid | B | P | [Chilton 1-26/1-27][CH] |
| Brake fluid | Ford Heavy Duty C6AZ-19542-A or -B, ESA-M6C25-A | A | P | [Ford 1987, 12-01-5][F87] |
| Engine oil | Multigrade detergent; SG on one page, SF on another. Viscosity chart not legible | B | P | [Chilton 1-21/1-22][CH] |
| Power steering, 1983-86 | Dexron II. Not checked against the spec's C-II pump | B | P | [Chilton 1-28][CH] |
| Wheel bearing grease | Lithium Multi-Purpose Long-Life, C1AZ-19590-B, ESA-M1C75-B; never mixed with sodium grease | A | P | [Ford 1987, 11-10-2, 11-12-6][F87] |
| Wheel bearing nut wrench, Dana 44 | Ford spanner T86T-1197-A for the 1987 nut. D78T-1197-A is listed for F-150 to F-350. Whether either fits 1986 is not stated | A | P | [Ford 1987, 11-12-2, 11-01-14][F87] |
| Spindle nut socket size, prong count | NOT FOUND | - | - | - |
| 1987 Dana 44 bearing procedure | 50-60 ft-lb, back off 90 degrees, 15 ft-lb, end play 0.000-0.006 in. It is for a **ratcheting nut**; do not use it for 1986 without a match | A | P | [Ford 1987, 11-12-2][F87] |
| Companion flange holder | T57T-4851-B, from the general axle section | A | P | [Ford 1987, 15-01-3][F87] |
| Spark plug socket | 5/8 or 13/16 in "depending on engine"; which fits this engine is not stated | B | P | [Chilton 2-2][CH] |
| Damper, steering wheel, Pitman arm pullers; ball joint and tie rod tools; spring compressor; flare-nut sizes; sealants | NOT FOUND | - | - | - |

## Unread places that probably hold the missing values

1. [Vacuum system testing][GG-VAC]: 1980 Ford shop manual scans (images only).
2. [300 six vacuum routing][GG-300]: under-hood stickers for 1980-83 and 1986 (images). Likely to settle the distributor port.
3. [1983 4.9L distributor advance chart][WM-ADV] (image).
4. [Ford 1987 manual][F87], groups 16, 31 and 33: past the point where the reader cuts the text off; readable as page images. It should cover charging, gauges, clutch and NP435 diagnosis.
5. ford-trucks.com refused automated reading (403); autorepairshq.com refused the connection.

## Sources

[CH]: https://archive.org/stream/chiltons-ford-pick-ups-and-bronco-1976-86-repair-manual-chilton-book-company/Chilton%27s%20Ford%20Pick-Ups%20and%20Bronco%201976-86%20Repair%20Manual_Chilton%20Book%20Company_djvu.txt
[F87]: https://archive.org/stream/ford1987broncoeconolinelighttrucke150e250e350f150f250f350bodychassiselectricalsh/Ford%20-%201987%20-%20Bronco%20Econoline%20Light%20Truck%20E150%20E250%20E350%20F150%20F250%20F350%20-%20Body%20Chassis%20Electrical%20-%20Shop%20Manual%20A%20-%20OCR%20-%201627%20pages_djvu.txt
[WM-REG]: https://workshop-manuals.com/ford/f_150_4wd_pickup/l6-300_4.9l/starting_and_charging/charging_system/voltage_regulator/component_information/specifications/
[WM-ADV]: https://workshop-manuals.com/ford/f_150_4wd_pickup/l6-300_4.9l/powertrain_management/tune-up_and_engine_performance_checks/distributor_ignition/distributor_advance_unit/component_information/specifications/
[WM-CV]: https://workshop-manuals.com/ford/escort/l4-122_2.0l_sohc/brakes_and_traction_control/power_brake_assist/vacuum_brake_booster_check_valve/component_information/testing_and_inspection/
[GG-ALT]: https://www.garysgaragemahal.com/alternators.html
[GG-VAC]: https://www.garysgaragemahal.com/vacuum-system-testing.html
[GG-300]: https://www.garysgaragemahal.com/300-six.html
[ARHQ]: https://manuals.autorepairshq.com/Mercury/1982/Capri%20L6-200%203.3L/Repair%20and%20Diagnosis/Starting%20and%20Charging/Starting%20System/Starter%20Motor/Testing%20and%20Inspection/Ford%20Motorcraft%20Starter%20With%20Integral%20Positive%20Engagement%20Drive
[FORDIF]: https://m.fordification.com/tech/fuel-sending-units.htm
[MOTOR]: https://www.motor.com/magazine-summary/mastering-the-basics-reading-a-vacuum-gauge/
[FT-ADV]: https://www.ford-trucks.com/forums/1483316-vacuum-advance-can-chart.html

- **CH**: Chilton's Ford Pick-Ups and Bronco 1976-86 (spec S603), OCR text. B
- **F87**: Ford 1987 truck shop manual, body, chassis, electrical (spec S602), OCR text. A
- **WM-***: workshop-manuals.com service data, 1983 F-150 4WD 4.9L (CV: Escort). B
- **GG-***: garysgaragemahal.com. B where the site restates Ford; its scans are A but were not read here
- **ARHQ, FORDIF, MOTOR, FT-ADV**: search excerpts only
