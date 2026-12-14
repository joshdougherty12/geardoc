# R2 - Engine externals, cooling, exhaust, mounts, engine removal

Vehicle: 1986 Ford F-150 4x4, regular cab, short bed, 4.9L / 300 CID inline six (retrofitted Carter YFA non-feedback carb, Duraspark II, AIR pump deleted, no A/C), power steering, NP435, BW1345, Dana 44 TTB, 8.8 rear.

Researched 2026-12-08. Every value below carries a source number (see section 6). Nothing in this file was filled from memory; where a source was not found the entry says NOT FOUND.

## How to read this file

**Important limitation.** No 1981-1986 Ford factory shop manual text could be opened directly. The 1985 factory-manual sections hosted on Gary's Garagemahal are OneDrive embeds that require a Microsoft sign-in and could not be extracted. The factory evidence therefore comes from:

- the **1980** factory shop manual (same Bullnose body/engine family, first year) - sources S1, S2;
- the **1987** factory shop manual (4.9L became EFI and the front mounts changed in 1987) - source S3;
- Ford **Master Parts Catalog (MPC)** scans whose printed coverage includes 1986 - source S7;
- Operation CHARM's **1986 F-150 4WD 4.9L** data set (Motor/ALLDATA-derived, reproduces Ford tables) - source S6.

**Confidence grades**

| Grade | Meaning |
|---|---|
| A | Ford factory publication whose printed coverage includes 1986 (MPC scan marked 1980/86 etc.), or a Ford table reproduced in the 1986-specific data set S6 and matching the 1987 factory print |
| A* | Ford factory shop manual, but 1980 or 1987 edition only - correct for that year, NOT confirmed for 1986 |
| B | Chilton / Haynes / Motor-derived text, or specialist reference site |
| C | Forum, single weak source, or read off a drawing (figure-derived) |

**Wrench sizes.** No source consulted prints across-flats (wrench) sizes for any of these fasteners. The tables give thread, length and head style as printed. Wrench size is NOT FOUND throughout. (Commonly quoted, unverified: plain SAE hex heads are 1/2 in. for 5/16 in. bolts, 9/16 in. for 3/8 in., 5/8 in. for 7/16 in.; Ford washer-head and flange-head screws often differ. Measure on the truck.)

**Torque is given as printed**, N·m first where the source printed both.

---

## 1. Verified specs

### 1.1 Master torque table for the 4.9L (as printed)

Source S6 files this Ford table under the 1986 F-150 4WD 4.9L; it is text-identical to the 1987 factory manual S3 page 21-11-39 (Ford table CA4969-2B). The 1980 factory table (S1 page 21-11-39, table CA4970-1A) agrees except where the last column says otherwise.

| Item | Torque as printed (S6 / S3) | 1980 factory (S1) if different | Conf. |
|---|---|---|---|
| Water outlet housing | 17-24 N·m (12-18 ft-lb) | same in engine table; 17-20 N·m (12-15 ft-lb) in cooling table p. 27-04-7 | A |
| Water pump to block / front cover | 17-24 N·m (12-18 ft-lb) | same | A |
| Alternator bracket to cylinder block - bolt | 41-61 N·m (30-45 ft-lb) | same | A |
| Alternator adjusting arm to cylinder block bolt | 26-36 N·m (19-27 ft-lb) | same | A |
| Alternator adjusting arm to alternator bolt | 33-54 N·m (24-40 ft-lb) | same | A |
| Thermactor pump pivot bolt | 41-48 N·m (30-35 ft-lb) | same | A |
| Thermactor pump adjusting arm to pump | 30-43 N·m (22-32 ft-lb) | same | A |
| Thermactor pump pulley to pump hub | 17-24 N·m (150-220 in-lb) | same | A |
| Thermactor pump bracket to cylinder block | 30-43 N·m (22-32 ft-lb) | same | A |
| Thermactor air manifold to cylinder head (nut and ferrule assy.) | 19-22 N·m (14-16 ft-lb) | row absent | A |
| Thermactor air check valve to air manifold | 22-26 N·m (16-19 ft-lb) | row absent | A |
| Fuel pump to cylinder block / front cover | 17-24 N·m (12-18 ft-lb) | same in engine table; fuel group says 26-36 N·m (19-27 ft-lb) - see Conflicts | A |
| Fuel filter to carburetor / pump | 10-11 N·m (80-100 in-lb) | same | A |
| Fuel line nuts | 20-25 N·m (15-18 ft-lb) | row absent | A |
| Carburetor attaching nuts | 17-20 N·m (12-15 ft-lb) | same | A |
| Carburetor mounting stud | 7-13 N·m (5-10 ft-lb) | same | A |
| Distributor clampdown | 24-33 N·m (17-25 ft-lb) | same | A |
| Intake manifold vacuum fittings | 8-13 N·m (6-10 ft-lb) | same | A |
| Timing pointer to front cover | 17-24 N·m (12-18 ft-lb) | row absent | A |
| Manifold to cylinder head - intake | 30-43 N·m (22-32 ft-lb), "Follow bolt tightening sequence" | not compared | A |
| Manifold to cylinder head - exhaust | 30-43 N·m (22-32 ft-lb) | 38-44 N·m (28-33 ft-lb) | A |
| Pressure plate and cover assy. to flywheel | 16-25 N·m (12-18 ft-lb) | row absent | A |
| Flywheel to crankshaft | 102-115 N·m (75-85 ft-lb) | not compared | A |
| Damper to crankshaft | 177-203 N·m (130-150 ft-lb) | not compared | A |
| Pulley to damper bolt | 48-67 N·m (35-50 ft-lb) | not compared | A |
| Oil filter insert to block / adaptor | 20-48 N·m (15-35 ft-lb) | 28-40 N·m (20-30 ft-lb) | A |
| Oil filter adaptor to block | 55-67 N·m (40-50 ft-lb) || not compared | A |
| Oil filter | "1/2 turn after gasket contacts sealing surface - oiled gasket" || not compared | A |
| Oil pan drain plug | 21-33 N·m (15-25 ft-lb) || not compared | A |
| Spark plug | 14-20 N·m (10-15 ft-lb) || not compared | A |
| Valve rocker arm cover | 7.9-11.9 N·m (70-105 in-lb) | 5-9 N·m (4-7 ft-lb) | A |
| Push rod cover | 2.8-3.9 N·m (25-35 in-lb) | 1.7-2.25 N·m (15-20 in-lb) | A |
| Cylinder front cover | 17-24 N·m (12-18 ft-lb) | not compared | A |
| EGR valve to carburetor spacer | 17-24 N·m (12-18 ft-lb) || not compared | A |
| Pipe thread 1/8-27 | 7-11 N·m (5-8 ft-lb) | same | A |
| Pipe thread 1/4-18 | 17-24 N·m (12-18 ft-lb) | same | A |
| Pipe thread 3/8-18 | 30-44 N·m (22-33 ft-lb) | same | A |
| Pipe thread 1/2-14 | 34-47 N·m (25-35 ft-lb) | same | A |

### 1.2 Fasteners by assembly

Columns: Item | Qty | Thread/size & head | Torque (as printed) | Sequence/notes | Source # | Confidence

#### A. Water pump, fan clutch, fan

| Item | Qty | Thread/size & head | Torque (as printed) | Sequence/notes | Source | Conf. |
|---|---|---|---|---|---|---|
| Water pump to block bolt, Ford 304664-S | 4 | 5/16"-18 x 7/8", hex head | 17-24 N·m (12-18 ft-lb) | MPC: "304664-S Bolt (water pump to block) - hex. head - 5/16"-18 x 7/8"", listed "80/ ... 6 ... 300", qty 4. New gasket coated both sides with sealer; bolt threads coated with sealer (S1, 1980). Chilton prints 14-18 ft-lb. | S7a, S6, S1, S4 | A |
| Water pump plug, Ford 371485-S (PP-48-A) | 1 | 3/4"-14, hex countersunk head | NOT FOUND | MPC, 300 six | S7a | A |
| Water pump plug, Ford 87710-S (P-16) | 1 | 3/8"-18 pipe | 30-44 N·m (22-33 ft-lb) by the generic pipe-thread row | MPC "6 & 8 All" | S7a, S6 | A |
| Fan clutch to water pump hub screw | 4 | NOT FOUND for 1986. MPC 1980/87 illustration calls out 377937-S (BB-210-B) "fan clutch instal"; 1987 factory figure calls out 57632-S2 | 17-24 N·m (12-18 ft-lb) | 1987 Fig. 6: "SCREW AND WASHER ASSEMBLY-57632-S2 (4 REQ'D) TIGHTEN TO 16.2-24.4 N·m (12-18 FT-LB)". Qty 4 is from the 1987 figure and from Chilton text for other engines. Haynes: "Fan clutch-to-water pump bolts 12 to 18". | S3, S7b, S4, S5 | A* |
| Fan to fan clutch bolt, Ford 20326-S (B-49) | NOT FOUND (Chilton says 4 for other engines) | 5/16-18 x 5/8" (size from the 1980 manual key for 20326-S) | 17-24 N·m (12-18 ft-lb) ("Fan to Water Pump", 1980 cooling table); Chilton "18 ft. lbs." | | S7b, S1, S4 | A* |
| Fan + spacer screw (1980-82 trucks only, no clutch) | NOT FOUND | 379212-S (2.12" long), 379206-S (2.75"), 379192-S (3.50") | 17-24 N·m (12-18 ft-lb) | NOT this truck: MPC lists spacer 8546 for the 300 only 80/82 | S7b, S1 | A |

Parts (MPC, S7a/S7b): water pump 85/86 4.9L = E5TZ 8501-B (Motorcraft PW-207, includes gasket C5AZ 8507-A). Fan clutch 83/86 300 without A/C = E3TZ 8A616-U (#E3TA-PA). Fan 84/86 F150/350 300 = E3TZ 8600-G, #E3TA-JA; the row reads "5 ... 18 1/2 ... 2 3/8" (the column headers were not captured, so "5 blades, 18 1/2 in. diameter" is probable but unconfirmed - grade C).

#### B. Thermostat housing

| Item | Qty | Thread/size & head | Torque (as printed) | Sequence/notes | Source | Conf. |
|---|---|---|---|---|---|---|
| Water outlet connection (8592) bolts, Ford 376256-S | 2 (figure-derived: 2 drawn in the 1980 exploded view) | 5/16-18 x 1", washer head | 17-24 N·m (12-18 ft-lb) (engine table). 1980 cooling table: 17-20 N·m (12-15 ft-lb). Chilton: "15 ft. lbs."; Chilton Fig. 37 "BOLT 17-24 N·m (12-18 ft-lb)". Haynes: 12 to 18 | Thermostat 8575 locks into the outlet elbow: "Turn the thermostat clockwise to lock it". Gasket 8255 goes on the head first, with sealer. | S1, S6, S4, S5 | A* (bolt size), A (torque) |

Thermostat rating: 192 °F for the 1986 4.9L. Gary's Garagemahal thermostat page (MPC-based): all engines 192 °F except "the 1982 - 84 4.9L inline six cylinder engines take a 197 degree 'stat" (S7c, grade B). Part number NOT captured.

#### C. Alternator

| Item | Qty | Thread/size & head | Torque (as printed) | Sequence/notes | Source | Conf. |
|---|---|---|---|---|---|---|
| Bracket (10A313) to block bolt, code 51 = 372305-S (BB-429-A) | "Quantity As Required" (not printed); 2 callouts in illustration P-15397 | 3/8"-16 x 1 3/4" | 41-61 N·m (30-45 ft-lb) | MPC mounting list, 4.9L F-U150/250 1985/86, 40/60 A: bracket E5TZ 10A313-A, attaching codes 51 and 60 | S7d, S6 | A |
| Bolt code 60 = 371741-S (BB-160) | not printed | 3/8"-16 x 2 1/2", hex head | 41-61 N·m (30-45 ft-lb) only if it is a bracket-to-block bolt; the list does not say which joint it serves, and the torque table has no separate alternator pivot-bolt row | Same list. 1980/84 trucks also list code 50 = 383273-S2 (BB-552-CC) 3/8"-16 x 5" pivot bolt; the 1985/86 row lists only 51 and 60 | S7d | A |
| Adjusting arm (10145) attaching bolt, code 42 = 381649-S2 (BB-563-AH) | not printed | 3/8"-16 x 1", hex head | Arm to block is 26-36 N·m (19-27 ft-lb); arm to alternator is 33-54 N·m (24-40 ft-lb). Which end this bolt serves is NOT printed | Arm C9AZ 10145-C, attaching codes 22 and 42. The list does not say which code is the block end and which the alternator end | S7d, S6 | A (size) |
| Adjusting arm (10145) attaching bolt, code 22 = 42961-S7-8 (B-227-E) | not printed | 5/16"-18 x 1 5/8", hex head locking | as above - end not identified | See note above | S7d, S6 | A (size) |

Illustration: MPC P-15397 "ALTERNATOR MOUNTING BRACKETS 1980/86 E-F100/350 and U150 - 6 CYL. 300 (4.9L)" shows bracket 10A313, shield/brace 10A346, adjusting arm 10145, spacer 387336-S (S7d).

Alternator type and rating - see Conflicts 4.6. Evidence found: MPC application chart lists, for E-F-U100/350 "From 12/80", all engines except 230, Motorcraft 40 A alternator E1ZZ 10346-A (GL-204-A) with a separate regulator D9PZ 10316-A (GR-540) - an external-regulator (1G) unit, no end year printed (S7d, A). S6 (1986) shows a VOLTAGE REGULATOR and STARTER RELAY on the RH fender apron and includes external-voltage-regulator tests.

#### D. Power steering pump (Ford C-II)

Type: "The C-II corporate power steering pump applies to all F-100-F-350 light trucks and Bronco" (S2, 1980, Part 13-53; the Saginaw pump Part 13-52 "APPLIES TO E-100 THROUGH E-350"). MPC illustration P-17485 "POWER STEERING HOSE and PUMP INSTALLATION 1980/86 F-U100/350 - 6 CYL. 300 (4.9L)" shows the same installation through 1986 (S7e). Grade A for 1980, A for the unchanged 1980/86 installation drawing; the pump model name for 1986 specifically rests on these two together.

| Item | Qty | Thread/size & head | Torque (as printed) | Sequence/notes | Source | Conf. |
|---|---|---|---|---|---|---|
| Pivot bolt | NOT FOUND | NOT FOUND | 41-61 N·m (30-45 ft-lb) | "CII POWER STEERING PUMP TORQUE SPECIFICATIONS", 4.9L column | S2 p. 13-53-15 | A* |
| Pump to adjustment bracket (3A732) | NOT FOUND | NOT FOUND | 41-61 N·m (30-45 ft-lb) | Fig. 3 (1980): "BOLT-800199 41-61 N·m (30-45 FT-LBS)", drawn at the adjustment bracket. MPC 1980/86 calls out N800199-S (AB-119-CY) | S2, S7e | A* |
| Adjustment bracket to support bracket (3C511) | NOT FOUND | NOT FOUND | 41-61 N·m (30-45 ft-lb) | | S2 | A* |
| Support bracket to water pump housing | NOT FOUND | NOT FOUND | 16-23 N·m (12-17 ft-lb) | Fig. 3: "BOLT-57638 17-23 N·m (12-17 FT-LBS)" (matched to this table row by its torque value). Table and figure differ by 1 N·m at the low end | S2 | A* |
| Long bolt through support bracket, Ford 386198 (1980 figure) | NOT FOUND | NOT FOUND | 34-54 N·m (25-40 ft-lb) | Fig. 3: "BOLT-386198 34-54 N·m (25-40 FT-LBS)"; spacer 389198 shown with A/C bracket 2882 | S2 | A* |
| Pressure hose quick-connect tube nut | 1 | tube nut; O-rings 388749-S (3/8 tube end), 388748-S (5/16 tube end) | 14-20 N·m (10-15 ft-lb) | "a tube nut wrench, not an open end wrench, is recommended" | S2 | A* |
| Pressure hose to rear (gear) fitting | 1 | NOT FOUND | 19-39 N·m (14-29 ft-lb) | | S2 | A* |
| Return hose to gear fitting | 1 | NOT FOUND | 23-43 N·m (17-32 ft-lb) | | S2 | A* |
| Return line to frame | NOT FOUND | NOT FOUND | 15-21 N·m (11-16 ft-lb) | | S2 | A* |
| Return hose to pump (hose clamp) | 1 | clamp 3B416 (1980 fig.), 2344 (MPC) | 1.3-2.7 N·m (12-24 in-lb) | | S2, S7e | A* |
| Pump outlet fitting to pump valve cover | 1 | NOT FOUND | 34-46 N·m (25-34 ft-lb) in the table; text says "34-36 N·m (25-34 ft-lbs)" | Text value looks like a misprint of the table value | S2 | A* |

MPC parts and fastener callouts, illustration P-17485 (1980/86): pump 3A674, pulley 3A733, front and rear support brackets 3C511, adjustment bracket 3A732, pressure hose 3A719, return hose 3A713, clamp 2344, fasteners 56577-S (B-321-T), 57636-S (two leader lines), 370608-S (BB-579), N800199-S (AB-119-CY), N802546-S (AV-27-B, two leader lines), 56161-S (B-230-U). Sizes for these numbers were NOT decoded. MPC part numbers: brackets 83/86 300 = E3TZ 3C511-E (front), E0TZ 3C511-D (rear); 3A732 = D8AZ 3A732-A; pulley 80/86 F-U150/250 4WD 300 without A/C = E0TZ 3A733-H (#E0TC 3D673-BA) (S7e, A).

Pulley fit (1980): "PULLEY WITH PULL OFF GROOVE FACING FRONT TO BE PRESSED ON FLUSH WITH END OF SHAFT + 0.25mm (0.010 INCH)" (S2 Fig. 3, A*).

#### E. Starter and starter relay

| Item | Qty | Thread/size & head | Torque (as printed) | Sequence/notes | Source | Conf. |
|---|---|---|---|---|---|---|
| Starter mounting bolts | NOT FOUND for the 300 with manual transmission | NOT FOUND | 21-27 N·m (15-20 ft-lb) | 1980 factory, positive engagement starter: "Snug all bolts while holding the starter squarely against its mounting surface and fully inserted into the pilot hole. Tighten the bolts to 21-27 N·m (15-20 ft-lbs)". Starter mounts to the flywheel housing. | S1 p. 28-02 | A* |
| Same, Chilton | 2 or 3 | - | "12-15 ft. lbs. on starters with 3 mounting bolts and 15-20 ft. lbs. on starters with 2 mounting bolts" | Does not say which the 300 has. | S4 | B |

Starter type and part (MPC application chart, S7f, A): E-F-U150/350, M/T, 1984/ "From 12/83", 6 & 8 cyl 300/302/351: ident E4TF 11001-AA, service starter E4TZ 11002-A (SA-738-A), drive E2PZ 11350-A (SD-320). S6 (1986): 4 in. diameter starter, 150-200 A draw, 9.6 V minimum, 180-250 rpm cranking (B).

Starter relay: "On RH fender apron" (S6, 1986, with figure; B).

#### F. Mechanical fuel pump

| Item | Qty | Thread/size & head | Torque (as printed) | Sequence/notes | Source | Conf. |
|---|---|---|---|---|---|---|
| Fuel pump (9350) attaching screw, Ford 358805-S | NOT FOUND (count not printed) | 5/16-18 x 1-1/4", screw and washer assembly | 17-24 N·m (12-18 ft-lb) per the engine torque table; 26-36 N·m (19-27 ft-lb) per the 1980 fuel group - see Conflicts | "alternately tighten". New gasket 9417, oil-resistant sealer on both sides of gasket and on bolt threads. "Make sure the rocker arm is riding on the camshaft eccentric. (Turn engine over until the fuel pump eccentric is on the low side of the stroke.)" | S1, S6 | A* (size), A (12-18) |

Specs (1980 factory, S1 p. 24-30-3, A*): 4.9L static pressure 5.0-7.0 psi; minimum volume 1 pint in 20 seconds; eccentric total lift .290-.310 in. Pump is a "Carter Permanently-Sealed Fuel Pump for Six Cylinder Engines" with separate in-line filter.

#### G. Engine mounts and rear support

| Item | Qty | Thread/size & head | Torque (as printed) | Sequence/notes | Source | Conf. |
|---|---|---|---|---|---|---|
| Front insulator to cylinder block bolt | NOT FOUND per side | NOT FOUND. 1980 bolt = 387811-S2 | 1981-87: 82-108 N·m (60-80 ft-lb). 1980: 68-94 N·m (50-70 ft-lb) | 1981-87 value is from S6 "Fig. 5 Engine mounts. 1981-87 F-100-350 & Bronco w/6-300" (low-resolution figure; a SHIELD is shown at this joint). 1980 manual: "Install new insulator-to-engine bolts and lockwashers." | S6, S1 | B (1981-87), A* (1980) |
| Insulator stud nut to intermediate support bracket | 1 per side | NOT FOUND. 1980 nut = 388049-S2 | 1981-87: 73-100 N·m (54-74 ft-lb). 1980: 55-81 N·m (40-60 ft-lb). Chilton: "70 ft. lbs." | S3 (1987 text): "install the engine LH and RH support insulator-to-intermediate support bracket attaching nuts and washers. Tighten the nuts to 73-100 N·m (54-74 ft-lb)". Qty from S1: "Remove the insulator to intermediate support bracket nut from each engine front support". | S6, S3, S1, S4 | A* |
| Support bracket (6028 RH / 6029 LH) to frame crossmember | NOT FOUND | NOT FOUND. 1980: bolt N605932-S2, nut N620483-S2 | 1981-87: 70-100 N·m (52-73 ft-lb). 1980: 65-88 N·m (48-64 ft-lb) | | S6, S1 | B (1981-87), A* (1980) |
| Rear (transmission) support, 4x4 | see notes | 1980 figure: bolts 56771-S2, 56782-S2, N605891-S2 | 1980: none printed. 1987: "NUT N621945-S2 TIGHTEN TO 96-128 N·m (71-94 FT-LB)" for "F-150-F-350, BRONCO (4x4)" | 1980 Fig. 11 "INSTALLATION U-150, F-150,250,350 (4x4)": heat shield 7A434, bracket 7108, upper absorber 6A037, support (crossmember) 5060, lower absorber 6A061, retainer assembly 6054. | S1, S3 | A* |

Bracket part numbers (MPC, S7g, A): 300 six, 82/88 "From 5/3/82": RH E2TZ 6028-B, LH E2TZ 6029-C.

Do not use the 1987 "Double Front Mount" values (S3 Fig. 8: 65-85, 80-110, 96-127 N·m); that is a new 1987 design.

#### H. Exhaust

| Item | Qty | Thread/size & head | Torque (as printed) | Sequence/notes | Source | Conf. |
|---|---|---|---|---|---|---|
| Inlet pipe (5246) to exhaust manifold nut, Ford 34672-S (M-55), on stud 378921-S (WW-46-A) | 2 (figure-derived: two-ear flange drawn; quantity not printed) | 7/16-14 (1980 exhaust torque table: "Inlet Pipe to Exhaust Manifold, Light Trucks, 7/16-14") | 34-52 N·m (25-38 ft-lb). Chilton: "25-35 ft. lbs." | "Tighten the exhaust manifold to inlet pipe attaching nuts evenly and alternately". Lockwashers and nuts; new gasket 9450 on the inlet pipe. S6 (1986): "torque attaching bolts to 25-38 ft. lbs." | S7h, S1, S6, S4 | A (parts), A* (thread, torque) |
| Pipe joint U-bolt clamp (5A231) nuts | 2 per clamp (figure-derived) | 3/8-16 | Figure: 41-61 N·m (30-45 ft-lb). Table on p. 26-01-9: "Pipe Joint U-Bolt, Light Trucks, 3/8-16, 30-90" ft-lb | Figure and table disagree on the upper limit | S1 | A* |
| Hanger / bracket screws and nuts | - | 5/16-18 and 3/8-16 | Figure: 23-33 N·m (17-24 ft-lb). Table: bracket to frame side rail 5/16-18 12-17 ft-lb, 3/8-16 23-32 ft-lb | MPC fasteners: N605787-S (AB-122-AA), N620481-S (AM-18-M), W611635-S (AU-50-GG), W611633-S (AU-50-GH), N800296-S (AM-50-F) | S1, S7h | A* |
| Exhaust manifold to cylinder head | NOT FOUND | manifold-to-head bolt 359088-S = 3/8-16 x 1-1/4" (1980 key) | 1982 on: 30-43 N·m (22-32 ft-lb). 1980-81: 38-44 N·m (28-33 ft-lb) | Haynes prints the same year split ("1980 and 1981 ... 28 to 33; 1982 on ... 22 to 32"). Follow tightening sequence (not captured). | S6, S3, S1, S5 | A |
| Intake manifold to exhaust manifold | "2 new bolts (part No. 374047-S) and a new stud (part No. 381733-S)" | NOT FOUND | 22-32 ft-lb (S6); Haynes 28 to 32 | | S6, S5 | B |

#### I. Cooling system

| Item | Qty | Thread/size & head | Torque (as printed) | Sequence/notes | Source | Conf. |
|---|---|---|---|---|---|---|
| Radiator top brackets to radiator support | 2 brackets (1980 Fig. 5) | screw N606676-S43B | 11-14 N·m (8-11 ft-lb) | Radiator 8005 sits in lower pads 8B370/8125; two upper brackets with pad 8124 | S1 p. 27-04-5, -7 | A* |
| Shroud (or fan guard) to radiator | "retaining bolts at each of the 4 corners" (Chilton) | screw 383152-S2 with nut/clip 383375-S2 | 7-10 N·m (5-8 ft-lb) | 1980 text: "Fiberglass shrouds are attached to the radiator support with bolts having a flat washer". See 2.4: this truck's cooling package probably has a fan guard, not a full shroud | S1, S4 | A* |
| Radiator support to frame insulator bolts | NOT FOUND | NOT FOUND | 41-47 N·m (30-35 ft-lb) | | S1 | A* |
| Radiator hose clamp | NOT FOUND (not printed) | clamp 379995-S8 | 2.26-3.39 N·m (20-30 in-lb) | | S1 | A* |
| Transmission oil line fitting to radiator (automatic only) | - | - | 24-31 N·m (18-23 ft-lb) | Not applicable to NP435 | S1 | A* |

Capacities and settings:

| Spec | Value as printed | Source | Conf. |
|---|---|---|---|
| Cooling system capacity, 4.9L manual trans, no A/C | 13 qt (1986, S6); 1980: 13 US qt / 10 Imp qt / 12 L for standard and extra cooling | S6, S1 p. 27-02-9 | A |
| Radiator cap release pressure | 13 psi (S6). 1980: operating 13 psi, minimum test 10 psi | S6, S1 | A |
| Thermostat | 192 °F | S7c | B |
| Engine oil | 5.0 qt (4.7 L), add 1 qt with filter | S6, S1 | A |
| Belt tension, 3/8", 15/32" and 1/2" belts | minimum 75 lb; used belt 90-120 lb; new belt 120-160 lb. "Any belt that has operated for ten minutes or more is considered a used belt" | S1 p. 27-04-7 | A* |
| Belt tension, 1/4" belt | minimum 40 lb; used 40-60; new 50-80 | S1 | A* |

Parts (MPC, A): radiator 85/86 F150/350 300, standard and extra cooling = E5TZ 8005-E (r/b E9TZ 8005-E 2/90); M/T with super cooling or A/C = E5TZ 8005-K (S7i). Upper hose 85/86 F150/350,U150 300 = E5TZ 8260-J (Motorcraft KM1525), 1 1/2" I.D.; lower hose = E5TZ 8286-G (KM1523), 1 3/4" I.D., same for all cooling options (S7j). Fan shroud 85/86 F150/350 300 = E5TZ 8146-F, height 18 11/32", width 26 31/32", bolt hole opening 24", #E6TA-DA - listed only in the super cooling and A/C columns (S7k).

#### J. Drive belts (MPC 1986 300-six chart, S7l, A)

| Belt | Part / Motorcraft no. | Size | Notes |
|---|---|---|---|
| Alternator, 40/60 A, without A/C | E4PZ 8620-K (r/b D1PZ 8620-A), JB-430-LB | 15/32" x 43" | Chart shows "2" in the ALT quantity column. Whether that means two belts or something else was not confirmed. |
| Alternator, 70/100 A, without A/C | E5PZ 8620-A, JB-436-LA | 15/32" x 43 3/4" | same "2" |
| Power steering, without A/C, 4WD | C9PZ 8620-CB, JC-460 | 1/2" x 46" | qty 1. 2WD uses D7PZ 8620-M, 1/2" x 46 7/8" |
| Thermactor pump, F150/250/U150 without A/C, under 8500 GVW | C9PZ 8620-BK, JC-387 | 1/2" x 38 1/8" | qty 1. Absent on this truck (AIR pump deleted) |

Belt code key (MPC): J = V-belt; second letter B = 15/32" top width, C = 1/2"; digits = outside circumference in inches and eighths.

#### K. Other engine-bay fasteners

| Item | Qty | Thread/size & head | Torque (as printed) | Sequence/notes | Source | Conf. |
|---|---|---|---|---|---|---|
| Distributor hold-down (clamp 12270) bolt, Ford 20386-S, lock washer 34806-S | 1 | 5/16-18 x 1" bolt, 5/16 lock washer | 24-33 N·m (17-25 ft-lb). Chilton: "25 ft. lbs." | | S1, S6, S3, S4 | A |
| Accelerator cable bracket (9728) screws, Ford 57632-S2 | NOT FOUND | NOT FOUND | 14-19 N·m (10-14 ft-lb) | 1980 Fig. 3, F-series 4.9L, manual trans view | S1 p. 24-60-4 | A* |
| Accelerator cable to bracket screw, Ford N611057 | 1 | NOT FOUND | 5.4-11 N·m (4-8 ft-lb) | same figure | S1 | A* |
| Flywheel (clutch) housing to engine block bolt, Ford 20508-S with lock washer 34808-S | NOT FOUND | 7/16-14 x 1-3/4", 7/16 lock washer | 40-50 ft-lb (54-67 N·m) | 1980 factory T-18 table: "Clutch Housing to Engine Block 7/16-14 40-50 54-67"; 1980 3.03 table: "Flywheel Housing to Engine 40-50 55-67". The 1980 NP435 section has no such row. Chilton engine install: "50 ft. lbs." Dowels in the block locate the housing. | S1, S2 p. 16-23-12, 16-11-14, S4 | A* |

---

## 2. Geometry & layout facts

### 2.1 Which side things are on

| Component | Position | Evidence | Source | Conf. |
|---|---|---|---|---|
| Fuel pump | "mounted on the lower, left-center of the engine cylinder block" | text, 1980 | S1 p. 24-30-1 | A* |
| Oil filter (6731) and mounting insert (6890) | LH side of block | 1980 exploded view | S1 | A* (figure) |
| Oil pressure sender | "LH Rear Of Engine" | text + figure, 1986, 4.9L less EEC-IV | S6 | B |
| Distributor, ignition coil | LH side of engine; coil beside the distributor | 1986 figure (factory EEC-IV layout). The Duraspark II retrofit may have moved the coil - check the truck | S6 | C (figure) |
| Thermostat / water outlet housing | front of cylinder head | 1980 exploded view; S6 figure shows the ECT sensor at the housing | S1, S6 | A* (figure) |
| Alternator | low, front of engine, on the manifold (RH) side | 1986 EEC-IV component figure; MPC P-15397 | S6, S7d | C (figure) |
| Power steering pump | front of engine above the steering gear; 1980 figure shows the hoses dropping straight to the gear on the frame rail. Side not stated in words (the steering gear side implies LH) | 1980 Fig. 3, MPC P-17485 | S2, S7e | C (figure) |
| Starter | bolts to the flywheel housing. Side NOT FOUND in text. Commonly quoted, unverified: RH (passenger) side, under the manifolds | text for the mounting only | S1 | A* / unverified |
| Starter relay | RH fender apron | text + figure, 1986 | S6 | B |
| Voltage regulator | RH fender apron | figure, 1986 | S6 | C (figure) |
| Battery | RH side, inferred: MPC P-15404 "FENDERS, APRONS and RELATED PARTS 1980/86 F100/350 and U150" labels the LH tray views "L.H. BATTERY SUPPORT FOR DIESEL ENGINES" and "L.H. SIDE (AUXILIARY BATTERY SUPPORT)", and the starter relay is on the RH apron | inference from labels, not a direct statement | S7m, S6 | C |
| PCV valve | in a grommet in the rocker arm cover; vent hose to an "inlet tube in the intake manifold"; fresh-air hose from the oil fill cap to the air cleaner. Front/rear position conflicts - see 4.9 | text, 1980 | S1 | A* |
| Coolant temperature gauge sender | NOT FOUND | - | - | - |

### 2.2 Belt-driven accessories on this truck

Present: crank pulley, water pump/fan pulley with fan clutch, alternator, C-II power steering pump. Absent: A/C compressor, Thermactor pump (deleted). The power steering support bracket bolts to the water pump housing on the 4.9L (S2 torque table row "Support Bracket to Water Pump Housing", A*). Chilton says for water pump removal on the six: "Remove the alternator pivot arm from the pump" (S4, B), which suggests the alternator arm anchors at the water pump; the Ford torque table instead names an "Alternator Adjusting Arm to Cylinder Block Bolt". Not resolved - check the truck. Belt routing diagram: NOT FOUND.

### 2.3 Exhaust routing (single system)

From MPC illustration "EXHAUST SYSTEM - PAGE A/B, 1980/86 F100/350 - 6 CYL. 300 (4.9L) (REG. CAB and SUPERCAB)", view "6 CYL. 300 w/ CONVERTER - 49 STATES" (S7h, A for parts order, C for positions):

1. Manifold outlet flange: stud 378921-S, donut gasket 9450, nut 34672-S.
2. Inlet pipe 5246 runs down and rearward along the frame rail, past a deflector 5E287 (view E, screws W611633-S; the 1980 manual labels it "DEFLECTOR-5E287").
3. U-bolt clamp 5A231 joins the inlet pipe to the catalytic converter 5E212. The converter hangs from bracket 5A246 with shields 5E258 (view B).
4. U-bolt clamp 5A231 (view G) joins the converter to the muffler 5230 (the 1980 manual labels it "MUFFLER AND OUTLET PIPE ASSEMBLY-5K214").
5. Hanger 5260 at the muffler (view D, with shield 5A273). The outlet pipe is then drawn with an upward S-bend (the axle is not drawn) to a rear hanger: bracket 5260 screwed to the frame side rail with W611635-S (view A). Exit side is not stated.

The same sheet has a separate "1981/ 6 CYL. CALIF. ONLY" view with two converter sections and a Thermactor air tube 5F235 and check valve 9A487 entering between them. Which layout a 1986 49-state feedback-carb truck had was not confirmed.

Dimensioned positions of the converter and muffler: NOT FOUND. "Only single exhaust systems ... are available with gasoline engine equipped trucks" (S1, 1980). Brush shields "are positioned on the underside of the catalytic converter and the muffler assembly" (S1).

### 2.4 Radiator, shroud, recovery bottle

- Radiator is crossflow: "tubes arranged for horizontal flow ... Two header tanks, one on each end" (S1, A*). Haynes: "horizontal flow radiator" (S5, B).
- Mounting (1980 Fig. 5 "Radiator Installation - F-100-F-350 and Bronco - 6 Cylinder"): radiator rests in two lower rubber pads and is held by two upper brackets with pads, screwed to the radiator support (S1, A*). Chilton: "Remove the radiator retaining bolts at the upper supports and lift the radiator" (S4, B).
- Shroud vs guard: the MPC lists a full shroud for the 85/86 300 only with super cooling or A/C, and heads the list "Also see 8A611" (fan guard) (S7k, A). The 1980 figure shows "FAN GUARD 8A611" with screw 383152-S2 for standard and extra cooling (S1, A*). A base, non-A/C truck therefore probably has a fan guard rather than a full shroud. Confirm on the truck. Fan guard part number for 1986: NOT captured.
- Hose list: upper radiator hose (thermostat housing to radiator, 1 1/2" I.D.), lower radiator hose (radiator to water pump, 1 3/4" I.D.), heater hoses at the water pump and at the coolant outlet housing ("Disconnect the heater hose from the water pump and coolant outlet housing", S1), overflow hose 381440 to the recovery bottle, plus a "radiator supply line at the water pump" named in the 1980 water pump procedure (S1). Heater hose sizes: NOT FOUND.
- Recovery bottle: gas trucks use one combined coolant recovery and windshield washer reservoir (17618) on a bracket (17651) "that bolts to the fender", screws N611057-S (AU-9-L). The 85-86 version has the coolant hose entering at the bottom (S7n, B; MPC illustration P-15471). Which side of the engine bay: NOT FOUND. "Coolant recovery systems are standard on F-100-F-350 and Bronco" (S1).
- Core size for the non-A/C radiator: NOT FOUND (the MPC radiator list gives part numbers only).

### 2.5 Thermactor (AIR) on the 4.9L - what a delete leaves behind

- Air goes "to the exhaust port near the exhaust valve, by either an 'external' air manifold, or through 'internal' drilled-passages" (S1, 1980 general text). For the six, both torque tables have a row "Thermactor Air Manifold to Cylinder Head (Nut and Ferrule Assy.)" and Chilton says "Loosen all of the air manifold-to-cylinder head tube coupling nuts (compression fittings) ... Screw each coupling nut into the cylinder head" (S4). So the 4.9L uses an external air manifold whose tubes thread directly into the cylinder head, one per exhaust port, with air nozzles in the head ("Air Nozzle - 6-CYLINDER ENGINES ONLY ... may be replaced ... by removing the air manifold and using a hooked tool", S4).
- The check valve screws onto the air manifold: "The valve has a standard, right hand pipe thread"; removed with a 1 1/4 in. crowfoot wrench (S4; S6 says "a 1.25 inch crow-foot wrench").
- With the pump and manifold removed, the open points are the threaded air-manifold holes in the cylinder head (count not printed; one per coupling nut) and, if fitted, the converter air tube connection.
- S6's 1986 EEC-IV figure for the carbureted 300 shows TAB and TAD Thermactor solenoids. Downstream (converter) air on this truck was not confirmed.
- Thread size of the head ports and plug size: NOT FOUND in any manual. See section 5.
- Brackets left over after a delete, by torque table: pump bracket to block, pump pivot bolt, adjusting arm.

### 2.6 Battery tray and hold-down (MPC P-15404, 1980/86, S7m)

Hold-down clamp 10718, hold-down bolts 10756 (drawn as long hook-ended bolts), nuts 55734-S (M-96-EJ), tray/support 10732 (shown in the LH auxiliary views), 16C186 and 16A236 in the main view, radiator support 16138. Battery: BCI group 64 (535 A) or 62 (380 A) per S6 (B).

---

## 3. Procedures

### 3.1 Engine removal - factory (1980 manual, S1, "ENGINE ASSEMBLY F-100-F-350 and Bronco")

Scope stated by Ford: the procedure is "for the engine only without the transmission attached". The 1987 factory text (S3) is the same sequence with a viscous fan drive and EEC harness. Steps are paraphrased closely; quoted words are verbatim.

Removal

1. Drain the cooling system and the crankcase. Remove the hood. Remove the air cleaner. (A/C trucks: remove compressor and condenser - not this truck.)
2. Disconnect the battery ground cable. Disconnect the heater hose from the water pump and the coolant outlet housing. Disconnect the flexible fuel line from the fuel pump.
3. Remove the radiator.
4. Remove the cooling fan, spacer (1980; fan clutch on later trucks), water pump pulley and fan drive belt.
5. Disconnect the accelerator cable and choke cable at the carburetor. Remove the cable retracting spring. Power brakes: disconnect the vacuum line at the intake manifold.
6. Disconnect the exhaust manifold from the muffler inlet pipe. Disconnect the body ground strap and the battery ground cable at the engine.
7. Disconnect the engine wiring harness at the ignition coil, the coolant temperature sending unit and the oil pressure sending unit.
8. Remove the alternator mounting bolts and position the alternator aside with wires attached. Power steering: remove the pump from the mounting brackets and position it right side up to one side, lines attached.
9. Raise the vehicle. Remove the starter. "Remove the engine rear plate upper right bolt." Manual transmission: "remove all the flywheel housing lower attaching bolts. Disconnect the clutch retracting spring." (1980 mechanical linkage; this truck has a hydraulic clutch.)
10. "Remove the insulator to intermediate support bracket nut from each engine front support."
11. Lower the vehicle. Put a transmission jack under the transmission. Remove the remaining flywheel housing to engine bolts.
12. Attach an engine lifting sling. Raise the engine slightly, pull it forward off the transmission, and lift it out.

Installation

1. Put a new gasket on the muffler inlet pipe.
2. Lower the engine; the dowels in the block must engage the flywheel housing. Manual: start the input shaft into the clutch disc. "If the engine hangs up after the shaft enters, turn the crankshaft slowly (with the transmission in gear) until the shaft splines mesh".
3. Install the flywheel housing upper bolts. Remove the jack.
4. Lower the engine onto the supports. Remove the sling.
5. Install the insulator-to-bracket nuts and washers: 1980 55-81 N·m (40-60 ft-lb); 1981-87 73-100 N·m (54-74 ft-lb).
6. Install the remaining housing bolts (40-50 ft-lb per the 1980 transmission tables). Connect the clutch return spring (1980).
7. Install the starter (21-27 N·m / 15-20 ft-lb, 1980) and its cable.
8. Install the exhaust manifold to inlet pipe lockwashers and nuts: "Tighten the nuts to 34-51 N·m (25-38 ft-lbs)".
9. Connect the ground strap and battery ground cable.
10. Connect the accelerator linkage, retracting spring, choke cable and brake vacuum line.
11. Connect the coil primary wire, oil pressure and temperature sender wires, fuel line, heater hoses and battery positive cable.
12. Install the alternator. Install the power steering pump on its brackets.
13. Install the water pump pulley, spacer/clutch and fan (12-18 ft-lb) and belt. Adjust belts.
14. Install the radiator; lower hose to water pump, upper hose to coolant outlet housing.
15. Install the hood.
16. Fill and bleed the cooling system. Fill the crankcase.
17. Adjust idle. (1980: adjust clutch pedal free travel - mechanical linkage only.)
18. Install the air cleaner.

Other versions on file: S6 (Motor, 1986) has a 26-step version; S4 (Chilton) a longer version that adds "Remove the rear engine plate upper right bolt", "Remove the nut from each of the two front engine mounts", bellhousing bolts 50 ft-lb, engine mount nuts 70 ft-lb, exhaust pipe nuts 25-35 ft-lb.

Hoist points / lifting brackets: the factory text says only "engine lifting sling". Lifting-eye locations: NOT FOUND. Engine weight: NOT FOUND in any manual (see section 5).

### 3.2 Water pump (1980 factory, S1; S6 1986 agrees in outline)

1. Drain the cooling system.
2. Loosen the alternator adjusting arm bolt and remove the alternator belt.
3. Remove the fan, spacer/clutch and pulley.
4. "Disconnect the heater hose, radiator lower hose and radiator supply line at the water pump".
5. Remove the pump bolts and the pump. Chilton adds: "Remove the alternator pivot arm from the pump".
6. Install with a new gasket coated on both sides with sealer; coat the bolt threads with sealer; torque 17-24 N·m (12-18 ft-lb).

### 3.3 Thermostat (S1, S4)

Only these points were captured from the sources: the thermostat locks into the outlet elbow ("Turn the thermostat clockwise to lock it"); the gasket goes on the head first, with sealer; bolts 12-18 ft-lb (Chilton: 15 ft-lb). The full numbered factory procedure was not transcribed.

### 3.4 Mechanical fuel pump (S1 p. 24-30-2)

1. Disconnect the inlet and outlet lines at the pump.
2. Remove the attaching screws, the pump and the gasket. Discard the gasket.
3. Clean the pad and flange. Sealer on both sides of a new gasket and on the bolt threads.
4. Turn the engine until the eccentric is on the low side. Hold the pump tight to the pad with the rocker arm on the eccentric, install the screws and tighten alternately.
5. Connect the lines, run the engine, check for leaks.

### 3.5 Starter (S1 p. 28-02)

1. Disconnect the negative battery cable. 2. Raise the vehicle. 3. Disconnect the starter cable at the starter terminal. 4. Remove the mounting bolts and the starter. Install: position to the flywheel housing, start the bolts, snug while holding the starter square and fully in the pilot hole, tighten 21-27 N·m (15-20 ft-lb). Chilton adds that on many models the steering idler arm or a frame brace must come off for access (written mainly for 4x2 trucks).

### 3.6 Power steering pump, C-II (S2 p. 13-53-2/3, 1980; S6 1986 agrees)

1. Disconnect the return hose at the reservoir and drain into a container.
2. Remove the pressure hose from the pump (tube nut wrench).
3. Remove the bolts from the pump adjustment bracket, slacken and remove the belt, and remove the pump (still on its adjustment bracket) from the support bracket.
4. Remove the pulley from the pump (special tool list: T69L-10300-A Pulley Removal Tool, T65P-3A733-C Pulley Installation Tool).
5. Remove the bolts holding the adjustment bracket to the pump.

Install in reverse; press the pulley on flush with the shaft end (+0.25 mm); adjust the belt by loosening "the adjusting and pivot bolts on the front face of the pump support bracket" and prying on the pump housing boss with tool T70P-3D643-A and a 1/2 in. drive ratchet. "Do not pry against the reservoir". Fill, start, turn lock to lock, check for leaks.

### 3.7 Exhaust alignment (S1 p. 26-01-8)

Loosen all clamps and the manifold nuts; tighten the manifold-to-inlet-pipe nuts evenly and alternately first; then work rearward aligning and tightening each joint.

---

## 4. Conflicts between sources

| # | Item | Source A says | Source B says | Comment |
|---|---|---|---|---|
| 4.1 | Water outlet housing bolts | 17-24 N·m (12-18 ft-lb): S1, S3, S6 engine tables, Haynes | 17-20 N·m (12-15 ft-lb): S1 cooling table (1980). Chilton text: 15 ft-lb | 15 ft-lb satisfies all three |
| 4.2 | Water pump bolts | 12-18 ft-lb: S1, S3, S6 | 14-18 ft-lb: Chilton | Overlapping ranges |
| 4.3 | Fuel pump screws | 17-24 N·m (12-18 ft-lb): engine torque table in S1 (1980), S3 (1987), S6 (1986) | 26-36 N·m (19-27 ft-lb): S1 fuel group, text and spec page (1980) | Ford contradicts itself inside the 1980 manual. The later tables repeat 12-18 |
| 4.4 | Exhaust manifold to head | 28-33 ft-lb: S1 (1980); Haynes "1980 and 1981" | 22-32 ft-lb: S3, S6; Haynes "1982 on" | A year split, not an error. 1986 = 22-32 |
| 4.5 | Front mount fasteners | 1980 (S1): 50-70 / 40-60 / 48-64 ft-lb | 1981-87 (S6 figure, S3 text for the nut): 60-80 / 54-74 / 52-73 ft-lb. Chilton: nut 70 ft-lb. Haynes scan reads roughly "70 to 9x" for two mount rows and is not legible | Year split. Only the 54-74 ft-lb nut value is confirmed in factory text (1987). The other two 1981-87 numbers come from a low-resolution S6 figure |
| 4.6 | Alternator type for 1986 | External-regulator 1G: MPC 40 A listing "From 12/80" with separate regulator and no end date; S6 1986 shows a voltage regulator on the RH apron and EVR tests | Gary's Garagemahal: "TSB 96-21-4 ... shows the 2G was used in the F-Series trucks from 1986 through 1994"; "I have heard that some 86's came with it" | Unresolved by documents. Ratings per Gary's (Truck Facts Books): 40 A standard on F-Series, 60 A optional. Check the truck: a 1G has a separate fender-mounted regulator |
| 4.7 | Exhaust pipe to manifold nuts | 25-38 ft-lb: S1, S6 | 25-35 ft-lb: Chilton | Overlap |
| 4.8 | Pipe joint U-bolt | 30-45 ft-lb: S1 Fig. 1 | 30-90 ft-lb: S1 table p. 26-01-9; same table gives "Outlet Pipe Clamps Light Trucks U Bolt 3/8-16 10-15" | Same manual, three numbers |
| 4.9 | PCV valve / oil fill cap position on the rocker cover | S1 (1980 "typical" photo): PCV toward the front, oil fill cap toward the rear | S6 (1986 figures): oil fill cap toward the front | Unresolved. Check the truck |
| 4.10 | Distributor hold-down | 17-25 ft-lb: S1, S3, S6 | 25 ft-lb: Chilton | Chilton is the top of the factory range |
| 4.11 | Starter bolts | 15-20 ft-lb: S1 (1980) | 12-15 ft-lb (3-bolt) or 15-20 ft-lb (2-bolt): Chilton | Depends on bolt count, which was not found for the 300 |
| 4.12 | Coolant capacity with A/C (not this truck) | 17 qt: S1 (1980) | 14 qt, 15 with super cooling: S6 (1986) | The 13 qt non-A/C figure agrees in both |
| 4.13 | Rocker cover / push rod cover / oil filter insert | 1980 values (S1) | Later values (S3, S6) | See table 1.1. Use the later values for 1986 |
| 4.14 | PS pump outlet fitting | 34-46 N·m: S2 table | 34-36 N·m: S2 text, same ft-lb (25-34) | Text looks like a misprint |
| 4.15 | Fan clutch to hub screw part number | 377937-S: MPC 1980/87 illustration | 57632-S2: 1987 factory figure | Sizes not decoded for either |

---

## 5. NOT FOUND / unverified

Not found in any A or B source:

- **1981-1986 factory shop manual text.** The 1985 sections on Gary's Garagemahal are OneDrive embeds behind a Microsoft sign-in; not extracted. All "A*" entries above would be upgraded or corrected by that manual.
- **Wrench (across-flats) sizes** for every fastener.
- **Engine weight** and lifting-eye locations. Forum-sourced, unverified (seen only in a search-result summary, thread not opened): a ford-trucks.com poster says Ford Power Products lists the industrial 300 at 495 lb dry with alternator, flywheel and bellhousing - https://www.ford-trucks.com/forums/229134-weight.html
- **Thermactor head-port thread size and plug size.** Forum-sourced only, and the forums disagree (seen in search-result summaries, threads not opened): 5/8"-11, 14 mm, 1/2"-20 (Ford plug C6AZ-6052-A), and 3/8" NPT are all claimed, and at least one of those posts concerns a V8. Do not model a plug size from this. Threads: https://www.ford-trucks.com/forums/1154350-air-injection-ports.html , https://www.ford-trucks.com/forums/1730992-air-delete-plug-head.html
- Number of air-manifold ports in the head (not printed; one per coupling nut).
- Whether a 1986 49-state 4.9L had a converter air tube (downstream air).
- **Starter:** which side, bolt count, bolt thread for the 300 with NP435.
- **Fuel pump** screw count.
- **Front mount** bolt counts per side and thread sizes; rear support fastener counts and 1986 torque.
- **Exhaust:** stud count at the manifold flange (2 is read off a drawing), which frame rail the pipe follows, dimensioned converter/muffler positions, tailpipe exit side, manifold tightening sequence.
- **Radiator** core dimensions for the non-A/C truck; fan guard part number; radiator support fastener count.
- **Recovery bottle** side; battery side (RH is an inference); battery tray fastener sizes.
- **Coolant temperature gauge sender** location.
- **Belt routing diagram**; water pump pulley part number; meaning of the "2" in the alternator belt quantity column.
- **Power steering** fastener thread sizes and counts; which side in words.
- **Alternator** fastener counts ("Quantity As Required"); 1G vs 2G for this truck.
- **Thermostat** part number and opening temperatures.
- **Heater hose** sizes and routing.
- Fan blade count/diameter column headers (values probable, see 1.2 A).
- NP435 flywheel housing to block torque for 1986 (40-50 ft-lb comes from the 1980 T-18 and 3.03 tables).

Retrofit caveat: the Carter YFA / Duraspark II conversion and AIR delete mean coil position, harness connections, vacuum hose routing and the pump brackets on this truck may not match any 1986 factory figure.

---

## 6. Sources

| # | Source | What it is | Years covered | URL |
|---|---|---|---|---|
| S1 | 1980 Ford Truck Shop Manual - Engine volume | Ford factory shop manual (scan + OCR). Groups 21 engine, 23 ignition, 24 fuel, 26 exhaust, 27 cooling, 28 starting, 29 emissions | 1980 F-100-F-350, Bronco, E-series | https://archive.org/details/1980-ford-truck-bce-shop-manual |
| S2 | 1980 Ford Truck Shop Manual - Body/Chassis/Electrical volume | Ford factory shop manual. Used for Part 13-53 C-II pump, Parts 16-11 and 16-23 transmission torque tables, Group 31 battery | 1980 | same archive.org item as S1 |
| S3 | 1987 Ford Light Truck Shop Manual, volume B - Engine | Ford factory shop manual. 4.9L section 21-11 (EFI in 1987) | 1987 Bronco, Econoline, F-150-F-350 | https://archive.org/details/ford1987broncoeconolinelighttrucke150e250e350f150f250f350engineshopmanualbocr574pages |
| S4 | Chilton's Ford Pick-Ups and Bronco 1976-86 Repair Manual (26662) | Chilton aftermarket manual, full text | 1976-86 | https://archive.org/details/chilton-book-company-chiltons-ford-pick-ups-and-bronco-1976-86-repair-manual.-26 |
| S5 | Haynes Ford Pick-ups & Bronco 1980 thru 1995 | Haynes aftermarket manual; scan is poorly legible in places | 1980-95 | https://archive.org/details/haynes-ford-pick-ups-bronco-1980-to-1995-automotive-repair-manual-mark-christman |
| S6 | Operation CHARM - 1986 Ford Truck F 150 4WD Pickup L6-300 4.9L | Motor/ALLDATA-derived service data; reproduces Ford torque tables and wiring-manual figures. Torque table image: https://charm.li/images/DM05Q313/ford10/420960494/ ; mount figure: https://charm.li/images/DM05Q313/ford10/341147134/ ; starter relay figure: https://charm.li/images/DM05Q313/ford10/86404341/ ; component location figure: https://charm.li/images/DM05Q313/ford10/122805055/ | 1986 (this exact model) | https://charm.li/Ford%20Truck/1986/F%20150%204WD%20Pickup%20L6-300%204.9L/Repair%20and%20Diagnosis/ |
| S7a | Gary's Garagemahal - Water Pump #'s & Illustrations | Ford Master Parts Catalog scans | 1980-86 (rows marked individually) | https://www.garysgaragemahal.com/water-pump-s--illustrations.html |
| S7b | Gary's Garagemahal - Cooling Fan #'s & Illustrations | MPC scans; illustration "COOLING FAN, CLUTCH and RELATED PARTS 1980/87 F-U100/350" | 1980-87 | https://www.garysgaragemahal.com/cooling-fan-s--illustrations.html |
| S7c | Gary's Garagemahal - Thermostats | Site text summarising MPC + MPC scans | 1980-86 | https://www.garysgaragemahal.com/thermostats.html |
| S7d | Gary's Garagemahal - Alternators | MPC application chart, mounting parts list with code-to-part-number table, illustration P-15397; site text on 1G/2G | 1980-87 | https://www.garysgaragemahal.com/alternators.html |
| S7e | Gary's Garagemahal - Power Steering | MPC lists (3C511, 3A732, 3A733) and illustration P-17485 | 1980-86 | https://www.garysgaragemahal.com/power-steering.html |
| S7f | Gary's Garagemahal - Starters | MPC starter application chart | 1980-87 | https://www.garysgaragemahal.com/starters.html |
| S7g | Gary's Garagemahal - Engine Perches | MPC list for 6028/6029 | 1980-89 | https://www.garysgaragemahal.com/engine-perches.html |
| S7h | Gary's Garagemahal - Exhaust Systems | MPC illustrations "EXHAUST SYSTEM 1980/86 F100/350 - 6 CYL. 300 (4.9L)" pages A and B | 1980-86 | https://www.garysgaragemahal.com/exhaust-systems.html |
| S7i | Gary's Garagemahal - Radiators | MPC list for 8005 | 1980-89 | https://www.garysgaragemahal.com/radiators.html |
| S7j | Gary's Garagemahal - Radiator Hoses | MPC model application chart for 8260/8286 | 1980-89 | https://www.garysgaragemahal.com/radiator-hoses.html |
| S7k | Gary's Garagemahal - Shroud Part #'s | MPC list for 8146 | 1980-89 | https://www.garysgaragemahal.com/shroud-part-s.html |
| S7l | Gary's Garagemahal - Drive Belts | MPC belt chart, 1986 300 six | 1986 | https://www.garysgaragemahal.com/drive-belts.html |
| S7m | Gary's Garagemahal - Battery Trays | MPC illustration P-15404 "FENDERS, APRONS and RELATED PARTS 1980/86 F100/350 and U150" | 1980-86 | https://www.garysgaragemahal.com/battery-trays.html |
| S7n | Gary's Garagemahal - Coolant Recovery & Windshield Washer Reservoirs | Site text + MPC illustration P-15471 | 1980-86 | https://www.garysgaragemahal.com/coolant-recovery--windshield-washer-reservoirs.html |
| S8 | ford-trucks.com forum threads | Forum posts, seen only as search-result summaries. Used only in section 5, labelled forum-sourced | n/a | URLs in section 5 |
