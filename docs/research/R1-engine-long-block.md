# R1 - 300 six (4.9L) long block: source-backed reference

Vehicle: 1986 Ford F-150 4x4, 4.9L / 300 CID inline six, carbureted (1-bbl), NP435, no A/C, AIR pump deleted.
Compiled 2026-12-08. Every value carries a source number (see section 6) and the model years that source covers.

**Read this first**

- No digitized **1986** Ford factory engine shop manual could be opened. The closest material is:
  - [1] a third-party service database for exactly this truck (1986 F-150 4WD L6-300) that reproduces Ford wording, Ford art and the Ford torque chart for 1986;
  - [2] the **1980** Ford factory engine shop manual (first Bullnose year, carbureted, stud-mounted rockers);
  - [3] the **1987** Ford factory engine shop manual (EFI year, bolt-down rockers, different manifolds).
  Where 1980 and 1987 factory values agree and [1] agrees for 1986, the value is treated as solid. Where they differ, the year split is shown.
- Confidence: **A** = Ford factory manual or Ford parts-catalog art (year stated in the row); **B** = Chilton / Haynes / service database / specialist site; **C** = forum, retailer listing, or something I read off a drawing rather than from printed text.
- **Wrench (hex head) sizes were not printed in any source read.** They are marked NOT FOUND rather than inferred from thread size.
- Bolt counts for the **valve cover, pushrod cover, timing cover and crank pulley are NOT FOUND** in any source. Do not display a count for those.
- "Left" and "right" are as seen from the driver's seat (US convention used by Ford).

---

## 1. Verified specs

### 1.1 General data

| Item | Value (as printed) | Years covered | Source # | Conf. |
|---|---|---|---|---|
| Type | "4.9L (300 CID) I-6", O.H.V., in-line 6 | 1980, 1987 | 2, 3 | A |
| Bore x stroke | "4.00 x 3.98" in | 1980, 1987; 1986 row in Chilton | 2, 3, 4 | A |
| Firing order | "153624" / "1-5-3-6-2-4" | 1980, 1986, 1987 | 1, 2, 3, 4, 5 | A |
| Cylinder numbering | No. 1 at front, No. 6 at rear | 1986 fig; 1980-95 | 1, 5 | B |
| Crankshaft rotation | Clockwise viewed from front | 1980-95 | 5 | B |
| Distributor rotation | "CLOCKWISE" | 1986 fig | 1, 5 | B |
| Valve arrangement, front to rear | "E-I-E-I-E-I-E-I-E-I-E-I" (12 valves) | 1980, 1986, 1987 | 1, 2, 3 | A |
| Main bearings | 7 ("The crankshaft has seven (7) main bearings") | 1980, 1987 | 2, 3, 5 | A |
| Thrust main | No. 5 ("the thrust bearing cap (No. 5 main bearing)") | 1980, 1987; 1976-86 | 2, 3, 4 | A |
| Block | "special high grade cast iron" | 1980, 1987 | 2, 3 | A |
| Crankshaft material | "precision cast nodular iron" | 1980, 1987 | 2, 3 | A |
| Pistons | "aluminum alloy with integral steel struts" | 1980, 1987 | 2, 3 | A |
| Tappets | "hydraulic, self-adjusting" | 1980, 1987 | 2, 3 | A |
| Exhaust valves | Have rotators ("exhaust valve rotators") | 1980, 1987 | 2, 3, 5 | A |
| Timing drive | Gear-to-gear, "helical gear type" (no chain) | 1980, 1987 | 2, 3, 5 | A |
| Oil pump type | Rotor type, driven by a distributor-to-oil-pump intermediate shaft | 1986, 1987 | 1, 3 | A |
| Oil pressure, hot at 2000 rpm | "275 (40-60)" kPa (psi) | 1980, 1987; 1986 row | 2, 3, 4 | A |
| Oil capacity | "5.0 Qts.(4.7L) ... Add 1 Qt. with filter change" | 1986 (same in 1980, 1987) | 1, 2, 3 | A |
| Compression ratio | 8.4:1 printed by Chilton for the 1986 VIN-Y 300; **conflict**, see 4.13 | 1976-86 | 4 | B |
| Engine VIN code | 8th VIN character; "Y" for the 1986 300 | 1986 | 1, 4 | B |
| Compression test | No absolute figure: "within specification if the lowest reading cylinder is within 75 percent of the highest" | 1980, 1986 | 1, 2 | A |
| Base ignition timing | 10 deg BTDC (1985-86 4.9L calibrations); always "consult the Vehicle Emissions Control Label" | 1985-86 | 4, 1 (recall text) | B |
| Horsepower / torque, 1986 | NOT FOUND for 1986 (other-year figures in 4.13) | - | - | - |

Note for this particular truck: it now runs a 1981 non-feedback carburetor and Duraspark II, so the 1986 calibration label values (timing, idle) no longer describe it. That is outside the long block and is not resolved here.

### 1.2 Valve cover and pushrod (side) cover

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Conf. |
|---|---|---|---|---|---|---|
| Valve rocker arm cover bolts (cover 6582) | **NOT FOUND** | "Bolt - 1/4-20 x 5/8"" (20324-S) with "Washer - Lock" 1/4 (34805-S). Head size NOT FOUND | **1985-86: "70-105 in-lbs" (7.9-11.9 N-m)** | "tighten in sequence (starting in the center)". Partially tighten all, then to spec in the same sequence | 1 (1986 torque table + head procedure), 4 (1985-86 row); thread from 2, 3 | A for thread (1980, 1987 keys); B for 1986 torque |
| Valve cover "Stud and Washer" (384817-S) | 1 drawn | NOT FOUND | NOT FOUND | Drawn at the rear end of the cover in the 1980 and 1987 exploded views; purpose not stated | 2, 3 | C (art) |
| Valve cover gasket (6584) | 1 | - | - | "Place the new gasket in the cover making sure that the tabs of the gasket engage the notches provided in the cover" | 1, 2, 3 | A |
| Earlier-year valve cover torque (for reference only) | - | - | 1980: "5-9 (4-7)" N-m (ft-lb); Chilton 1976-84: 48-84 in-lb | Not for 1986 | 2, 4 | A (1980) |
| Pushrod cover screws (cover 6519, left side of block) | **NOT FOUND in any manual** (one forum excerpt says "six bolts", unverified) | NOT FOUND. Each bolt has a "Grommet - Valve Push Rod Cover Bolt" (6570) | **1986: "25-35 in-lbs" (2.8-3.9 N-m)** | "Tighten the cover screws in sequence" (sequence not drawn in any source) | Torque: 1 (1986 table), 3. Grommet: 2, 3. Forum excerpt: source 10 | B torque; C forum count |
| Pushrod cover gasket (6521) | 1 | - | - | "Coat one side of a new push rod cover gasket with oil-resistant sealer and position to the push rod cover" | 2, 3 | A |

### 1.3 Valvetrain

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Conf. |
|---|---|---|---|---|---|---|
| Rocker arm mounting as built, 1985-86 | 12 rockers (one per valve) | **Bolt-down fulcrum ("pedestal") type**: "The rocker arm is supported by a fulcrum bolt which fits through the fulcrum seat and threads into the cylinder head" - listed for "1985-87 6-300". Figure labels: ATT. BOLT, FULCRUM, ROCKER ARM, FULCRUM GUIDE, THREADED PEDESTAL | see next row | **Conflict and caveat - see 4.1.** Confirm on the truck: a hex bolt head on top = pedestal type; a nut on a stud = 1980-84 stud type | 1 | B |
| Rocker arm (fulcrum) bolt | 12 | "Bolt 5/16-18" (388480); "Rocker Arm Fulcrum Thread Diameter Std. 5/16-18". Printed for **1987**; not confirmed for 1986. Head size NOT FOUND | "Rocker Arm Bolt 24-31 (17-23)" N-m (ft-lb) | Tightened with that cylinder at TDC at the end of its compression stroke (valve clearance procedure, 3.3) | 1 (1986 torque table), 3 (thread, 1987), 5 | A/B |
| Rocker stud nut (1980-84 stud type, for reference) | 12 | Thread NOT FOUND in a manual (forum: 5/16-24, unverified) | "Rocker Arm Stud Nut 24-31 (17-23)"; breakaway torque "4.5 - 15 ft. lbs." | "Positive Stop Rocker Arms Studs are used" | 2 (1980), 1 | A (1980) |
| Valve lash | - | - | - | Not adjustable. Collapsed-tappet gap: desired ".125-.175", allowable ".100-.200". Corrected by fitting a longer or shorter pushrod | 1 (1986: "6-300 80-87 .125-.175"), 2, 3 | A |
| Rocker arm ratio | - | - | - | "1.62" (1980) / "1.61" (1987). 1986 value not confirmed | 2, 3 | A (years stated) |
| Pushrods (6565) | 12 | - | - | Runout ".015" max. Keep in original order. Length NOT FOUND | 2, 3 | A |
| Hydraulic tappets (6500) | 12 | - | - | Diameter ".8740-.8745"; bore ".8752-.8767"; clearance ".0007-.0027" (service limit .005 in the Ford tables, 0.006 in the 1986 database). Removed through the pushrod-cover opening with a magnetic tool | 1 (1986), 2, 3 | A |
| Valve springs, 1985-86 | 12 | - | - | 1986: closed "66-74 at 1.64" (intake), "66-74 at 1.47" (exhaust); open "166-184 at 1.24" (intake), "166-184 at 1.07" (exhaust) lbf @ in; free length 1.96 / 1.78 in; installed height intake 1.61-1.67, exhaust 1.44-1.50 in; out-of-square limit 0.078 in. "Be sure the closed coil end is next to the cylinder head" | 1 (1986), 3 (1987 identical), 4 (1985-86 rows), 2 (closed-coil note) | A |
| Retainers, keys (keepers), stem seals | per valve | - | - | Parts list: "Retainer - Valve Spring", "Key - Valve Spring Retainer", "Seal - Valve Stem (I and E)". Exhaust valves carry rotators | 2, 3 | A |

### 1.4 Cylinder head

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Conf. |
|---|---|---|---|---|---|---|
| Cylinder head bolts (6065) | **14** | **NOT FOUND** (thread, length, head size not printed in any source read) | **1986: three steps - "67-75 N-m (50-55 ft-lb)", "82-88 N-m (60-65 ft-lb)", "94-115 N-m (70-85 ft-lb)"** | Sequence 1-14 in section 2.3. "Coat the threads of the cylinder head bolts with engine oil." "it is not necessary to re-tighten the bolts after extended operation" | 1 (1986 procedure + table + fig), 3 (1987 identical), 4, 5; count also 11 | A |
| Head bolt torque, other years | - | - | 1980: "first to 75 (55); then to 88 (65); final to 115 (85)" N-m (ft-lb). Chilton/Haynes text: 55 / 65 / 85 ft-lb | Chilton's chart gives 70-85 for 1986 and 85 for 1982-84 | 2, 4, 5 | A (1980) |
| Head gasket (6051) | 1 | - | - | "Position the gasket over the dowel pins on the cylinder block." No gasket sealer is mentioned in the 1980 or 1986 head procedure text | 1, 2 | A |
| Head lifting-eye holes | 2 | "5/16" - 18" | - | On the manifold-side edge, next to bolts 7 and 10 (see 2.3) | 1, 2, 3 | A |
| Head flatness | - | - | - | ".006 in any 6 in." / ".007 overall" (1986 database: "Warpage Limit 0.007 Inch") | 1, 2, 3 | A |
| Combustion chamber volume | - | - | - | 65.4-68.4 cc (printed for 1987; not confirmed for 1986) | 3 | A (1987) |
| Valve head diameter | 6 + 6 | - | - | Intake 1.769-1.793; exhaust 1.551-1.569 in | 3 (1987), 4 (1982-86 intake) | A/B |
| Valve stem diameter (std) | - | - | - | ".3416-.3423" intake and exhaust (1986 same); guide ID ".3433-.3443"; stem-to-guide ".0010-.0027" (service max .0055); valve margin 1/32 in minimum | 1 (1986), 2, 3 | A |
| Valve seat / face angle | - | - | - | Seat 45 deg; face 44 deg; seat width intake .060-.080, exhaust .070-.090; seat runout .002 (1986 same) | 1 (1986), 2, 3 | A |
| Head casting part numbers (parts catalog) | - | - | - | 1985-86 "With T/E holes" E5TZ-6049-A; 1985-86 "Without T/E holes" E5TZ-6049-B; 1980-84 D8TZ-6049-S; 1987-89 E7TZ-6049-M. Which one this truck carries is not determined | 6, 7 | A |

### 1.5 Manifolds (carbureted combination intake + exhaust)

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Conf. |
|---|---|---|---|---|---|---|
| Manifold-to-head fasteners, total numbered positions | **13** | - | - | Sequence in 2.4 | 1 (1986 "Fig. 16 ... Exc. 1987 6-300"), 2, 5 | A/B |
| - of which bolts | 10 | "Bolt - 3/8-16 x 1-1/4"" (359088-S), with washers ("Install the attaching washers, bolts and nuts"). Head size NOT FOUND | **1986: Intake "30-43 (22-32)", Exhaust "30-43 (22-32)" N-m (ft-lb), "follow sequence"** | Positions 1, 2, 3, 5, 6, 7, 8, 9, 10, 12 | 1 (1986 table), 4 (1982-86); bolt from 2, 3 | A/B |
| - of which nuts (on studs) | 3 | Thread NOT FOUND | same as above | Positions 4 (rear end, upper), 11 (upper, just forward of the carburetor riser), 13 (front end, upper). Labelled "NUT" in the figures | 1, 2, 5 | A/B |
| Exhaust-to-head torque, 1980-81 (reference) | - | - | "38-44 (28-33)" | Not for 1986 | 2, 4, 5 | A (1980) |
| Un-numbered "NUT" at bottom centre of the figure | 1 drawn | NOT FOUND | see next row | Drawn below the carburetor riser at the intake/exhaust joint; not part of the 1-13 sequence | 1, 2, 5 | B |
| Intake-to-exhaust manifold fasteners | Text: "Install 2 new bolts (part No. 374047-S) and a new stud (part No. 381733-S) into intake manifold", then "lock washers and nuts" | NOT FOUND | **Conflict:** "22-32 ft. lbs." [1] vs "28-33" [4] vs 28-32 [5] | Fitted finger tight before the assembly goes on the head; final-tightened after the head fasteners ("If the intake and exhaust manifolds were separated, tighten the nuts joining them") | 1, 2, 4, 5 | B |
| Gaskets | - | - | - | "Install a new intake manifold gasket" (9461, "Gasket - Intake Manifold to Cylinder Head"). "Do not install a combination intake/exhaust manifold gasket on a new exhaust manifold." Graphite grease on the intake/exhaust mating faces and on the head-to-manifold faces | 1, 2, 3 | A/B |
| Exhaust outlet (muffler inlet pipe) flange | Stud count not stated in text; **2 drawn** in Chilton Fig. 70 | NOT FOUND | **Conflict:** "25-38 ft. lbs." [1] vs 25-35 [4 chart] vs 35 [4 text] | New gasket on the inlet pipe every time. "install new studs in the new manifold" | 1, 2, 4, 5 | C count; B torque |

### 1.6 Front of engine

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Conf. |
|---|---|---|---|---|---|---|
| Cylinder front (timing) cover bolts (cover 6019) | **NOT FOUND** | "Bolt - Washer Head - 5/16-18 x 7/8"" (382781-S). Head size NOT FOUND | "Cylinder Front Cover 17-24 (12-18)" | The front oil-pan screws also thread into the cover. "Tighten the oil pan screws first (compress pan seal) to obtain proper cover alignment." Cover is centred on the crank with an alignment tool before tightening | 1 (1986 table), 2, 3, 4, 5 | A |
| Front cover gasket (6020) and crank seal (6700) | 1 each | - | - | "It is a good practice to replace the crankshaft oil seal when the cylinder front cover is removed"; oil-resistant sealer on the block and cover gasket surfaces | 2, 3 | A |
| Camshaft gear (6256) | 1 | Pressed on the camshaft, located by "Key, Woodruff - 3/4 x 5/32""; no retaining bolt is described (removed with a puller, pressed on with tool T65L-6306-A) | - | Material: "The cam gear is made of phenolic material" is printed for **1987**; the 1980 manual gives no material. **1986 material not confirmed** | 2, 3, 5 | A (1987) |
| Crankshaft gear (6306) | 1 | Pressed on the crankshaft, located by "Key, Woodruff - 3/16 x 1-3/4"" (379153-S) | - | **Material NOT FOUND.** "Install the oil slinger" in front of it ("cupped side faces away from the engine" - Haynes) | 2, 3, 5 | A |
| Camshaft thrust plate (6269) bolts | Not stated in text; reached "through the two openings in the camshaft gear" | 1980 key: "Bolt - 5/16-18 x 3/4"" + lock washer; 1987 key: 5/16-18 x 1.00" + lock washer. Head size NOT FOUND | **Conflict:** 1986/87 chart "16-24 (12-18)" vs 1980 chart "13-16 (9-12)" | "Assemble key, spacer and thrust plate to camshaft. Align the gear keyway with the key and install the gear". Exploded-view order from the camshaft outward: spacer 6265, thrust plate 6269, gear 6256 | 1, 2, 3, 5 | A (years stated) |
| Camshaft bearings (6262) | **4** | - | - | Journals No. 1-4 all "2.017-2.018"; bearing ID "2.019-2.020"; front bearing ".020-.035" below the front face of the block | 1 (1986), 2, 3 | A |
| Damper (crank pulley assy 6312) bolt | 1 | "Bolt - 5/8-18 x 2"" (377850-S) + "Washer - Crankshaft Pulley Retaining" (6378). The 1987 external key prints the same part number as "5/8-18 x 1.75"". Head size NOT FOUND | "Damper to Crankshaft 177-203 (130-150)" | Damper keyway aligns with the crankshaft key; removed with puller T58P-6316-D, installed with an installer tool (T64T-6306-A in 1980, T52L-6306-AEE in 1987). 1980 text calls the fastener "attaching bolt and lockwasher" | 1 (1986 table), 2, 3, 4, 5 | A |
| Pulley-to-damper bolts | **NOT FOUND** | NOT FOUND | "Pulley to Damper Bolt 48-67 (35-50)" | - | 1, 2, 3 | A (torque) |
| Timing gear backlash | - | - | - | ".002 inch and .004 inch" in the 1986 database, the 1980 Ford manual and Chilton; **".004-.010" in the 1987 Ford manual**. Checked with a dial indicator, gear held against the block | 1 (1986), 2, 3, 4 | A (years stated) |
| Timing marks | - | - | - | One mark on each gear, aligned on the line between gear centres. "do not rotate the camshaft or crankshaft in the engine without the timing gears installed" | 1 (1986 fig), 2, 3 | A |
| Lifting-eye nut (service bulletin) | - | "nut (3/8"-16)" | - | TSB 86-10-15, 1985-86 4.9L: the nut that held the engine lifting eye can fall between the damper and front cover and cause a front-of-engine noise | 1 | B |

### 1.7 Oil pan, oil pump, filter

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Conf. |
|---|---|---|---|---|---|---|
| Oil pan screws (pan 6675) | **25** ("25 PLACES") | "5/16-18 x .62 SCREW AND WASHER ASSY." (key: "Bolt - 5/16-18 x 5/8"", 20326-S). Head size NOT FOUND | **1986: "Oil Pan to Cylinder Block 14-17 (10-12)" N-m (ft-lb)**; figure: "14-16 N-m (120-144 IN-LB)" | "INSTALL FOUR BOLTS IN POSITIONS A B C AND D ... THEN HAND DRIVE TO SECURE JOINT. INSTALL THE REMAINING BOLTS EXCEPT X, Y AND Z AND TIGHTEN SIMULTANEOUSLY ... INSTALL BOLTS X, Y AND Z LAST". Positions in 2.5. **The count comes from one Ford drawing reused in every source - not independently verified** | 1 (1986 "Fig. 41 Oil pan installation. 6-300" + table), 2, 3, 4 | A (single underlying drawing) |
| Oil pan torque, other years/sources | - | - | 1980 chart "14-20 (10-15)"; 1987 text 10-15; Haynes ("1990 and earlier") 10-15; Chilton 1985-86 10-12 | - | 2, 3, 4, 5 | - |
| Pan gasket set (6781) | 4 pieces | - | - | Right side gasket 6710, left side gasket 6711 (cemented to the pan), front seal 6722 (pan to front cover; "POSITION TIPS THROUGH MATCHING HOLES IN PAN"), rear seal 6723 (in the rear main cap). Sealer in the cavities between rear cap and block, and on the front cover / block parting line, 2 places | 1, 2, 3, 4 | A |
| Drain plug (6730) + gasket (6734) | 1 | Thread NOT FOUND | "Oil Pan Drain Plug 21-33 (15-25)" | - | 1, 2, 3, 4, 5 | A |
| Oil pump to block (pump 6600) | 2 ("the two oil pump bolts"; Haynes "two retaining bolts") | 1987 key: "Screw 5/16-18 x 1.00"". Head size NOT FOUND | **Conflict:** 1986 chart prints "14-20" N-m but "10-12" ft-lb; 1980 chart "14-20 (10-15)"; Haynes 10-15; Chilton text 12-15 | Prime the pump with oil before fitting. A pump-to-block gasket is used ("Discard the oil pump gasket"). Figures show a locating dowel | 1, 2, 3, 4, 5 | A count; torque disputed |
| Oil inlet tube (screen, tube and cover 6622) to pump | 2 screws | Not printed as text. In the 1980 internal exploded view the screw at the inlet-tube flange carries the same callout as "Bolt - 5/16-18 x 3/4"" with 5/16 lock washer (art reading, 1980 only). Head size NOT FOUND | "Oil Inlet Tube to Pump 14-20 (10-15)" | New gasket (6625) | 1, 2, 3, 5 | A torque/count; C thread |
| Oil inlet tube to main bearing cap | 1 nut | NOT FOUND | "Oil Inlet Tube to Main Bearing Cap 30-43 (22-32)" | Haynes figure labels the stud "#5 MAIN CAP STUD" | 1, 3, 5 | A/B |
| Oil pump drive | - | - | - | Intermediate shaft (6A618) with retaining ring (6629), driven from the distributor | 2, 3 | A |
| Oil filter | 1 | - | "1/2 turn after gasket contacts sealing surface - oiled gasket" | Left side of block | 1, 2, 3, 6 | A |
| Oil filter insert (6890, "Insert - Oil Filter Mounting Bolt") | 1 | NOT FOUND | **Conflict:** 1986/87 "20-48 (15-35)" vs 1980 "28-40 (20-30)" | - | 1, 2, 3, 5 | A (years stated) |
| Oil filter adaptor to block | - | NOT FOUND | "55-67 (40-50)" | Whether a 1986 F-150 has an adaptor is NOT FOUND (Chilton lists it under "6-300 HD") | 1, 2, 3, 4 | A (torque) |

### 1.8 Rotating assembly

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Conf. |
|---|---|---|---|---|---|---|
| Connecting rod nuts (6212) on rod bolts (6214) | 2 per rod as drawn (6 rods) | **NOT FOUND** | "Connecting Rod Nut 55-61 (40-45)" | "connecting rods and bearing caps are numbered from 1 to 6 beginning at the front of the engine". Orientation: "POSITION BEARING TANG SIDE OF ROD TO LEFT (TOWARDS CAMSHAFT) WITH PISTON INDENTATION FORWARD" (1980 Fig. 54). A 1986 database figure whose caption does not name the engine shows "NUMBERED SIDE OF ROD TOWARD CAMSHAFT SIDE OF ENGINE" and a rod "SQUIRT HOLE" | 1 (1986 table), 2, 3, 4 | A |
| Main bearing caps | 7 | - | - | "Be sure that the main bearing caps are installed in their original locations" | 2, 3 | A |
| Main bearing cap bolts (6345) | Per-cap count not stated in text (caps drawn with 2 holes each) | **NOT FOUND** | "Main Bearing Cap Bolts 82-94 (60-70)" | All caps except No. 5 first. Then: "Install the thrust bearing cap with the bolts finger-tight. Pry the crankshaft forward ... Hold the crankshaft forward and pry the thrust bearing cap to the rear ... Retain the forward pressure on the crankshaft. Tighten the cap bolts" | 1 (1986), 2, 3, 4 | A |
| Rear main oil seal, 1986 | 1 | **One-piece seal**, pressed into a recess formed by the block and rear main cap ("Clean the oil seal recess in the cylinder block and main bearing cap"). No separate bolt-on retainer is described | - | Installed "with the seal lip facing FORWARD" until the tool contacts the block. Replaceable in the truck with transmission, clutch, flywheel and engine rear cover plate removed | 1 (1986 procedure; TSB 86-3-14), 2, 3, 4, 5 | A |
| Flywheel bolts (6379) | **6** (Haynes Fig. 15.7) | **NOT FOUND** | "Flywheel to Crankshaft 102-115 (75-85)" | "Coat the threads of the flywheel attaching bolts with Pipe Sealant with TEFLON(R) or equivalent ... Tighten the bolts in sequence across from each other". Order in 2.6 | 1 (1986: "Flywheel To Crankshaft Bolts 75-85"), 2, 3, 5 | A torque; B count |
| Pressure plate to flywheel | - | NOT FOUND | "16-25 (12-18)" (1986 chart) | Outside long block; listed because it sits in the same chart | 1 | A |
| Pistons | 6 | - | - | "indentation in the dome of piston is toward the front" (notch to front). Piston-to-bore **1986: ".0010-.0018"** (1980: .0014-.0022). Diameter 1986: coded red 3.9982-3.9988, coded blue 3.9994-4.0000 | 1 (1986), 2, 3, 4, 5 | A |
| Piston pins | 6 | - | - | Diameter ".9749-.9754"; length "3.150-3.170"; pressed in the rod ("Interference Fit"; Chilton: "pressed-in wrist pins"). Pin-to-piston clearance: "0.0003 - 0.0005 ... Under 8500 lbs. GVWR" (the F-150 case); "0.0002 - 0.0004 ... Over 8500 lbs." | 1 (1986), 2, 3, 4 | A |
| Piston rings | 3 per piston | - | - | "UPPER COMPRESSION RING", "LOWER COMPRESSION RING", "OIL RING ASSEMBLY" (spacer + steel rail segments). Gap: compression ".010-.020"; oil **".010-.035" (1980) vs ".015-.055" (1987)** - the 1986 database prints only "0.01" for both compression and oil ring end gap, so the 1986 upper limit for the oil ring is not confirmed. Side clearance top ".0019-.0036", second ".002-.004" (same in the 1986 database) | 1, 2, 3 | A (years stated) |
| Crankshaft journals | - | - | - | Main "2.3982-2.3990"; rod "2.1228-2.1236"; end play ".004-.008" (service limit .012) | 2, 3 | A |
| Bearing clearances | - | - | - | Rod: desired ".0008-.0015", allowable ".0007-.0024". Main: desired ".0008-.0015", allowable ".0010-.0028" | 2, 3 | A |
| Connecting rod | - | - | - | Centre-to-centre "6.2082-6.2112"; side clearance ".006-.013" (service limit .018) | 2, 3 | A |
| Cylinder bore | - | - | - | "4.0000-4.0048" | 2, 3 | A |
| Clutch pilot bearing (7600) | 1 | - | - | Drawn as a needle bearing ("Needle Pilot Bearing Assembly"); another 1980 figure labels it "CLUTCH PILOT BUSHING-7600" | 2, 3 | A |

### 1.9 Camshaft

| Item | Value (as printed) | Years | Source # | Conf. |
|---|---|---|---|---|
| Journals / bearings | 4; journal "2.017-2.018", bearing ID "2.019-2.020", clearance ".001-.003" (service limit 0.006) | 1986 | 1, 2, 3 | A |
| End play | ".001-.007", service limit 0.009 (Chilton prints .001-.009 for 1986) | 1986 | 1, 3, 4 | A/B |
| Runout | 0.008 max | 1986 | 1, 2 | A |
| Lobe lift | ".249" (".247" for one F-150 4x2 calibration) - printed for 1987 and in Haynes; 1986 not separately confirmed | 1987; 1980-95 | 3, 5 | A (1987) |
| Lobes | 12 valves / 12 tappets, so one lobe per tappet; an explicit lobe count is not printed | - | 1, 2, 3 | B |
| Retention | Thrust plate bolted to the block behind the cam gear; cam comes out the front with gear and thrust plate attached | 1980, 1986, 1987 | 1, 2, 3 | A |
| Fuel pump drive | Cam eccentric: "Eccentric Total Lift .290-.310" in | 1980, 1987 | 2, 3 | A |
| Distributor drive | Distributor sits on the left side between cylinders 3 and 4 (figure) and also drives the oil pump through the intermediate shaft. A printed description of the cam's distributor drive gear is NOT FOUND | 1986 fig | 1, 2, 3 | B |
| Rear cam bore | Closed by "Plug - Camshaft Rear Bearing" (6266) | 1980, 1987 | 2, 3 | A |

### 1.10 Spark plugs

| Item | Value (as printed) | Years | Source # | Conf. |
|---|---|---|---|---|
| Quantity / location | 6, left side of head | - | 6 | A |
| Type | **Conflict:** "BSF42C Plug, Spark Engine 6" (Ford recall 91E05 kit for 1985-86 4.9L high-altitude calibrations) vs "BSF44C or equivalent" (Haynes, all inline sixes 1980-95) | 1985-86; 1980-95 | 1, 5 | B |
| Gap | "0.044 in" [1]; ".042-.046" [4, 1985-86 chart]; "0.044 inch" [5] | 1986 | 1, 4, 5 | B |
| Torque | **Conflict:** torque chart "Spark Plug to Cylinder Head 14-20 (10-15)" vs spark plug page "20-27 Nm (15-20 ft-lbs)" - both from the same 1986 database | 1986 | 1, 2, 3, 4 | see 4.12 |
| Thread and seat type | **NOT FOUND** | - | - | - |

### 1.11 Ford standard torque limits by thread ("applicable for all functions not listed in the special torque chart")

Printed N-m (ft-lb). "Oil threads with engine oil unless the threads require oil or water-resistant sealer." [2], [3]. Use only for a fastener whose thread is known and that has no entry in the tables above.

| Thread | 1980 factory [2] | 1987 factory [3] |
|---|---|---|
| 1/4-20 | 8-12 (6-9) | 8-12 (6-9) |
| 5/16-18 | 17-24 (12-18) | 17-24 (12-18) |
| 5/16-24 | 19-27 (14-20) | 19-27 (14-20) |
| 3/8-16 | 30-43 (22-32) | 30-43 (22-32) |
| 3/8-24 | 37-51 (27-38) | 37-51 (27-38) |
| 7/16-14 | 61-77 (45-57) | 55-75 (40-55) |
| 7/16-20 | 55-81 (40-60) | 55-81 (40-60) |
| 1/2-13 | 75-81 (55-60) | 75-109 (55-80) |
| 9/16-18 | 116-162 (85-120) | 116-162 (85-120) |

The 1986 chart was not seen with this table; the two years differ at 7/16-14 and 1/2-13.

---

## 2. Geometry & layout facts

### 2.1 Which side things are on

From Ford parts-catalog exploded views [6], the 1980 exploded view [2], Haynes text [5] and the 1986 cylinder-numbering figure [1]:

- **Right (passenger) side:** intake manifold and carburetor, exhaust manifold (below the intake), starter, alternator.
- **Left (driver) side:** distributor (between cylinders 3 and 4), spark plugs and wires, ignition coil and bracket (bolted to the head), pushrod cover on the block, oil filter, fuel pump, dipstick and tube.
- **Front:** water pump, timing (cylinder front) cover, damper/pulley, timing pointer on the front cover.
- **Top:** valve rocker arm cover with the oil fill cap (drawn at the front end in the 1980 exploded view) and the PCV valve in the cover.
- **Rear:** engine rear cover plate (7007) between block and flywheel housing; flywheel; one-piece rear seal.
- **Bottom:** oil pan with 4-piece gasket; oil pump inside the pan, driven by the intermediate shaft from the distributor; pickup tube held by a nut on a main-cap stud (Haynes labels it "#5 MAIN CAP STUD").

### 2.2 Stack-up facts

- The head carries 12 valves in line; pushrods run down the left side of the head/block to 12 tappets riding directly on the cam in the block.
- Camshaft is in the block on the **left** side (1980 Fig. 54: "TO LEFT (TOWARDS CAMSHAFT)"; tappets and pushrod cover are on the same side), gear-driven directly from the crankshaft gear: large cam gear meshing with a small crank gear, one timing mark on each, aligned on the line between gear centres [1 fig, 2].
- Front of the camshaft, exploded-view order from the cam outward: spacer, thrust plate, cam gear (gear located by a Woodruff key). The thrust-plate bolt and lock washer appear as a single callout, so the drawing does not give a count; Haynes says the bolts are reached "through the two openings in the camshaft gear" [2, 3, 5].
- Order on the crank snout, from the block outward: key, crank gear, oil slinger, (front cover with seal), damper/pulley, washer, bolt [2, 3, 5].
- Rocker hardware, 1985-87 type (bottom to top): threaded pedestal in the head, fulcrum guide (drawn spanning two pedestals), rocker arm, fulcrum, attaching bolt [1 fig].
- Rocker hardware, 1980 type (bottom to top): stud in head, rocker arm, fulcrum seat, stud nut [2].
- Cylinder head and intake/exhaust manifolds can be lifted off as one assembly (factory method) [1, 2].

### 2.3 Cylinder head bolt tightening sequence (to redraw)

Same drawing in [1] (1986, Ford art A10351-1A), [2] (1980), [3] (1987), [4], [5]. Head viewed from above, FRONT arrow pointing left, 14 bolts in two rows of 7:

```
FRONT  <--                                        --> REAR

row A :   11    7    3    2    6    10    14
row B :   13    9    5    1    4     8    12
```

- Row A is the row next to the valve springs and next to the two "LOCATION FOR 5/16" - 18 LIFTING EYE" holes (those holes sit beside bolts 7 and 10).
- Row B is the row next to the line of small holes (pushrod side).
- Side assignment: in a top view with front to the left, row A is the engine's **right (manifold) side** and row B the **left (pushrod / spark plug) side**. This assignment is derived from the drawing's geometry, not printed as words (C for the side label, A for the numbering).
- Spiral from the centre: 1 = row B centre.

### 2.4 Manifold tightening sequence, carbureted combination manifold (to redraw)

View from the right side of the engine, FRONT arrow pointing right. [1] 1986 "Fig. 16 Intake & exhaust manifold tightening sequence. Exc. 1987 6-300"; identical to [2] 1980 Fig. 19 (Ford art A3186-1C) and [5] Fig. 10.18a "early models":

```
REAR  <--                                              --> FRONT

upper row :  4(NUT)   2    3    1    11(NUT)   12   13(NUT)
lower row :     5     6    7  [NUT]     8       9     10
```

- Position 1 is at the carburetor riser, top centre.
- The un-numbered [NUT] is at bottom centre, below the riser.
- **Chilton prints a different numbering on the same drawing - see 4.2.**
- The page "Mechanical Specifications > Intake Manifold" in [1] shows a 16-fastener figure with two separate exhaust manifolds. That is the 1987 EFI arrangement (same as [3] Fig. 20 and Haynes "later models") and does not apply to the carbureted manifold.

### 2.5 Oil pan screw positions (to redraw)

From the Ford drawing in [1] (1986 Fig. 41), [2], [3], [4]. The pan is drawn from below with FRONT OF ENGINE toward the lower right.

- Printed: 25 screws; A, B, C, D first; X, Y, Z last.
- Read from the drawing (C - art reading, not text): A and B are at the rear end of the pan, one on each side; C and D are the front-most screws on each side rail, just behind the front-cover arch; X, Y and Z are the three screws at the front arch where the pan meets the timing cover.
- My count of screws drawn: 12 along the right rail (including the rear corner), 10 along the left rail, 3 at the front arch = 25, matching the printed "25 PLACES". The per-rail split is an art reading; do not show it as verified.
- "LEFT OIL PAN GASKET" (6711) and "RIGHT OIL PAN GASKET" (6710) are separate side rails; the front seal's tips pass through matching holes in the pan.

### 2.6 Flywheel bolt order

Haynes Fig. 15.7 [5]: 6 bolts. Going clockwise from the top bolt the tightening numbers read 1, 6, 4, 2, 5, 3 (each consecutive pair is diametrically opposite, matching the factory wording "in sequence across from each other").

### 2.7 Distributor cap (1986 figure [1])

Rotation clockwise, firing order 1-5-3-6-2-4; with FRONT to the left the terminals read clockwise 1 (right), 5, 3, 6 (left), 2, 4.

---

## 3. Procedures (concise R&I order)

Source for each block is given in its heading. Steps that only apply to EEC / feedback / Thermactor equipment are marked; this truck no longer has them.

### 3.1 Valve cover - [2] 1980 factory (carbureted), torque/sequence per [1] 1986

1. Disconnect the inlet air hose at the oil fill cap; remove the air cleaner.
2. Disconnect the accelerator cable at the carburetor, remove the retracting spring, unbolt the accelerator cable bracket from the head and move it aside.
3. Pull the PCV valve out of the valve cover.
4. Remove the cover bolts and lift the cover off. Inspect the bolts ("worn or damaged seals under the bolt heads").
5. Install: clean both surfaces; fit a new gasket into the cover with its tabs in the cover notches; seat the cover evenly.
6. Tighten the bolts partially, starting at the middle bolts and working outward, then to 70-105 in-lb (1985-86) in the same order.
7. Refit PCV valve, cable bracket and cable, air hose, air cleaner.

### 3.2 Rocker arms and pushrods - [1] 1986, [2] 1980, [3] 1987

1. Remove the valve cover (3.1).
2. Bolt-down type (1985-87): remove the fulcrum bolt, fulcrum and rocker arm. Stud type (1980-84): remove the stud nut, fulcrum seat and rocker arm.
3. Lift out the pushrods in sequence and keep them in order.
4. Install: lubricate the valve stem tip, the pushrod guide in the head, both pushrod ends, the fulcrum and its socket in the rocker.
5. Fit pushrod, rocker, fulcrum and bolt (or nut); with that cylinder at TDC compression tighten to 17-23 ft-lb.
6. Check collapsed-tappet clearance (3.3). Refit the valve cover.

Tappets (lifters) - [2], [3], [5]:

1. Remove the air cleaner and PCV valve. "On 1985-87 models, remove fuel line between fuel filter and fuel pump" [1]. Remove the coil bracket bolt and move the coil aside; remove the valve cover.
2. Disconnect plug wires, remove distributor cap and wires as an assembly.
3. Remove the pushrod cover from the left side of the block.
4. Loosen the rocker bolts/nuts, swing the rockers aside, remove pushrods in order.
5. Lift the tappets out with a magnetic tool; keep them in order.
6. Install in reverse; coat one side of the new pushrod-cover gasket with oil-resistant sealer; cover screws in sequence to 25-35 in-lb.

### 3.3 Valve clearance check (no adjustment) - [1] 1986, [2] 1980

1. Mark the damper at two more points 120 degrees apart so, with the timing mark, it is divided in thirds.
2. Turn the crank to No. 1 TDC at the end of compression.
3. Tighten No. 1 intake and exhaust rocker bolts/nuts to 17-23 ft-lb.
4. Bleed the tappet down fully with the tappet tool and hold it; measure the gap between rocker and valve stem tip: desired .125-.175 in.
5. Too small: fit a shorter pushrod. Too large: fit a longer pushrod.
6. Turn the crank one-third turn at a time in the normal direction and repeat in firing order 1-5-3-6-2-4.

### 3.4 Cylinder head - [1] 1986 (Ford-worded, carbureted)

Removal:

1. Drain the cooling system.
2. Remove the PCV valve from the valve cover; disconnect the vent hose at the intake manifold.
3. Remove the radiator. (Listed in the 1986 text; the 1980 text removes the air cleaner here and does not list the radiator.)
4. Disconnect and remove the carburetor fuel inlet line and distributor vacuum line; label other vacuum lines.
5. (EEC only) Disconnect the EEC harness from its sensors.
6. Remove the accelerator cable retracting spring; disconnect the cable at the carburetor.
7. Disconnect the upper radiator hose and heater hose at the coolant outlet elbow.
8. "Disconnect the muffler inlet pipe from the exhaust manifold. Discard the inlet pipe gasket."
9. Remove the coil bracket bolts and move the coil aside.
10. "Remove the valve rocker arm cover. Loosen the rocker arm bolts so that the rocker arms can be rotated to one side."
11. Remove the pushrods in sequence; keep in order.
12. Disconnect the spark plug wires.
13. Remove the 14 head bolts. Fit lifting eyes in the two 5/16-18 holes; lift the head with intake and exhaust manifolds attached. Do not pry between head and block.

Installation:

1. Clean head and block surfaces; check flatness if the gasket failed.
2. Place the gasket over the block dowel pins.
3. Lower the head onto the dowels; remove the lifting eyes.
4. Oil the bolt threads; install the bolts.
5. Tighten in the 1-14 sequence (2.3) in three steps: 50-55, 60-65, 70-85 ft-lb. No later retorque.
6. Lubricate and refit the pushrods in their original bores.
7. Refit rockers; tighten just enough to hold the pushrods; then do the clearance check (3.3).
8. Refit the valve cover (3.1).
9. Reconnect plug wires, PCV and vent hose, fuel and vacuum lines, accelerator cable and spring, hoses, new inlet-pipe gasket and exhaust pipe.
10. Fill and bleed the cooling system; run and check for leaks; refit the air cleaner.

Haynes [5] instead removes the manifolds first, then the head (see 4.14).

### 3.5 Manifolds - [1] 1986, [2] 1980

Removal:

1. Remove the air cleaner.
2. Disconnect the accelerator cable at the carburetor; remove the retracting spring.
3. Disconnect and tag the fuel inlet line and all vacuum lines at the carburetor. Disconnect the choke cable if fitted [5] or the choke cap electric-assist connector if fitted [1]. (Automatic-transmission kickdown steps omitted; this truck is a manual.)
4. (Feedback carb only) Disconnect the feedback solenoid connector.
5. Disconnect the exhaust (muffler inlet) pipe from the exhaust manifold.
6. Disconnect the power brake vacuum line.
7. Remove the 10 bolts and 3 nuts; lift intake and exhaust manifolds off as an assembly; discard gaskets.
8. To separate: remove the nuts joining intake to exhaust.

Installation:

1. Clean head and manifold faces.
2. New exhaust manifold: transfer tube fittings; fit new studs.
3. If separated: graphite grease on the joint faces; place the exhaust manifold over the studs on the intake manifold; lock washers and nuts finger tight.
4. Fit a new intake manifold gasket (no combination gasket on a new exhaust manifold).
5. Graphite grease on head-to-manifold faces; position the assembly; check the gasket has not moved; fit washers, bolts and nuts.
6. Tighten in the 1-13 sequence (2.4) to 22-32 ft-lb.
7. Then tighten the intake-to-exhaust joining nuts (value disputed, 4.10).
8. New gasket on the inlet pipe; connect the pipe.
9. Reconnect vent hose, fuel and vacuum lines, cable and spring; refit air cleaner; set idle.

### 3.6 Timing cover and gears - [1] 1986 outline, [2] 1980 detail, [5]

Cover removal:

1. Drain the cooling system.
2. Remove the fan shroud and radiator.
3. Remove the alternator adjusting-arm bolt, loosen the belt, swing the arm aside.
4. Remove fan, drive belts, spacer and pulleys. (Haynes also unbolts the power steering pump bracket and the pulley from the damper.)
5. Remove the damper bolt and washer; pull the damper with the puller.
6. "Remove the front oil pan and front cover attaching screws." (Haynes also loosens the first six pan bolts each side.)
7. Remove the cover; discard the gasket; drive out the crank seal.

Cover installation:

1. Fit a new crank seal in the cover.
2. Cut the old front pan seal flush at the block/pan junction; cut and fit a new seal the same way; tabs through the pan holes; sealer at the block/pan junction.
3. Sealer on block and cover gasket faces; new gasket.
4. Position the cover; start cover and pan screws; centre the cover with the alignment tool.
5. Tighten the pan screws first, then the cover screws (12-18 ft-lb); refit the alternator adjusting arm.
6. Lubricate crank stub and seal surface; align the damper keyway; press the damper on; washer and bolt to 130-150 ft-lb.
7. Refit pulleys, belts, spacer, fan, shroud, radiator; fill and bleed.

Gears (cover off):

1. Check cam end play, gear backlash and runout before disturbing anything.
2. Turn the crank until the timing marks align.
3. Cam gear: pull with a gear puller; press back on with the installer, keyway on key, spacer and thrust plate in place, marks aligned.
4. Crank gear: pull with a puller; remove the key. Refit key, press gear on with marks aligned; fit the oil slinger.
5. Never turn crank or cam with the gears off.

### 3.7 Oil pan, in chassis - [1] 1986 ("6 cyl. 300 cid. EXC. ECONOLINE"), [2], [3], [4], [5]

1. Drain the cooling system and the engine oil.
2. Remove the radiator.
3. (California Thermactor trucks only) "remove combination air bypass/air control valve from rear of engine."
4. Raise and support the truck.
5. Disconnect the starter cable; remove the starter.
6. Remove the front engine support insulator-to-bracket nuts and washers, both sides.
7. Raise the front of the engine with a jack and wood block; put 1-inch wood blocks between the insulators and the brackets; lower the engine onto them; remove the jack.
8. Remove the 25 pan screws; lower the pan onto the crossmember.
9. Unbolt the pickup: 1980/1986/Chilton/Haynes remove the 2 inlet-tube-to-pump screws and leave the tube in the pan; the 1987 text instead removes "the two oil pump bolts and the one oil pump inlet tube nut" and drops pump and tube into the pan. Then remove the pan. ("It may be necessary to rotate the crankshaft so the counterweights clear the pan" - Haynes.)
10. Install: clean everything; remove old rear-cap and front-cover seals; sealer in the cavities between rear cap and block; new rear seal with sealer on its tapered ends; cement side gaskets to the pan; new front seal on the pan.
11. Put the cleaned pickup in the pan; raise the pan; fit the pickup with a new gasket (2 screws 10-15 ft-lb, 1 nut 22-32 ft-lb).
12. Fit the pan screws per 2.5: A-D first, the rest except X/Y/Z, then X/Y/Z; 10-12 ft-lb (120-144 in-lb).
13. Raise the engine, remove the blocks, lower, refit insulator washers and nuts (73-100 N-m / 54-74 ft-lb is printed in the 1987 manual; companion file R2 lists the same figure for 1981-87).
14. Refit starter and cable, radiator; refill oil and coolant; check for leaks.

**4x4 note:** none of the five sources read gives a separate 4x4 step for the F-series; the procedure is headed "F-100-F-350 and Bronco" / "EXC. ECONOLINE" with no 4x2/4x4 split. Whether the front axle or its crossmember needs to be lowered on this truck is **NOT FOUND**.

### 3.8 Oil pump - [1] 1986, [2], [3]

1. Remove the oil pan (3.7).
2. Remove the 2 pump-to-block bolts (and the inlet tube nut if the tube is still attached); remove the pump.
3. Prime the pump: fill the inlet with oil and turn the shaft until oil comes out of the outlet.
4. [1] adds: "Coat a new pump gasket with oil resistant sealer and place it on pump."
5. Fit the pump to the block, engaging the intermediate shaft; tighten the bolts (value disputed, 4.7).
6. Refit the pickup and pan.

### 3.9 Pistons and connecting rods - [2] 1980 factory (same steps in [3] 1987)

1. Drain the cooling system and the crankcase.
2. Remove the cylinder head (3.4).
3. Remove the oil pan (3.7); remove the oil pump inlet tube and the oil pump.
4. Turn the crank until the piston is at the bottom of its stroke; cloth on the piston; remove the ridge at the top of the bore with a ridge cutter ("Never cut into the ring travel area in excess of (1/32 inch)").
5. "Make sure all the connecting rod caps are marked so that they can be installed in their original positions." Remove the 2 nuts and the cap.
6. Push the rod and piston out the top of the cylinder with a hammer handle; do not nick the journal or bore.
7. Install: oil rings, pistons and bores; each piston back in its own cylinder; rods and caps are numbered 1 to 6 from the front, numbers on the same side.
8. Space the ring gaps; fit a ring compressor; "Make sure that the indentation in the dome of piston is toward the front"; push the piston in with a hammer handle, guiding the rod onto the journal.
9. Check bearing clearance; oil journal and bearing; turn the throw to the bottom, seat the rod on the journal, fit the cap, nuts to 40-45 ft-lb.
10. Check rod side clearance (.006-.013 in).
11. Prime and fit the oil pump and inlet tube; refit the pan and the cylinder head; fill and check.

### 3.10 Crankshaft - [2] 1980 factory (engine out, on a work stand)

1. Mount the engine on a work stand; remove the spark plugs; drain the crankcase; remove the dipstick.
2. Remove the damper bolt and washer; pull the damper.
3. Remove the cylinder front cover and gasket.
4. Remove the flywheel and the engine rear cover plate.
5. Turn the engine bottom-up; remove the oil pan, gaskets and seals; remove the oil pump and inlet tube; discard the pump gasket.
6. Check that all main and rod caps are marked. Bring each rod to the bottom of its stroke, remove cap and bearings, push the rod and piston up the bore. "Do not turn the crankshaft completely around as the rod bolts may damage the crankpin journals."
7. Remove the clutch pilot bearing if necessary.
8. Align the timing marks; pull the crankshaft gear.
9. Remove the main bearing caps, bearings and the rear seal.
10. Lift the crankshaft out without damaging the thrust surfaces.
11. Install: clean the rear seal recess in block and rear cap; fit upper inserts (tangs in slots, oil holes aligned) and lower inserts in the caps; lower the crank in; check clearances.
12. Oil journals and bearings; fit all caps except No. 5 in their original locations; tighten to 60-70 ft-lb.
13. Fit No. 5 finger tight; pry the crank forward, pry the cap rearward, keep the forward pressure and tighten to 60-70 ft-lb; check end play (.004-.008 in).
14. Oil and install a new rear seal with the seal tool (lip forward).
15. Refit rod bearings and caps (40-45 ft-lb); check side clearance.
16. Fit the inlet tube to the pump; prime and fit the pump.
17. Fit the pilot bearing; engine rear cover plate; flywheel with sealer on the bolt threads (75-85 ft-lb, across); clutch.
18. Fit the crank key and gear with marks aligned, slinger, front seal and cover, damper (130-150 ft-lb).
19. Fit the pan with new gaskets and seals (3.7).

### 3.11 Camshaft - [1] 1986, [2] 1980, [5]

1. Disconnect the battery ground; drain coolant and oil.
2. Remove shroud and radiator.
3. Remove the tappets (3.2).
4. Remove the timing cover (3.6).
5. Disconnect the fuel outlet line at the fuel pump; unbolt the pump and move it aside.
6. Disconnect vacuum line and primary wire; remove the distributor.
7. Check end play, backlash and runout; turn the crank to align the timing marks.
8. Remove the thrust plate screws through the openings in the cam gear.
9. Draw the camshaft, gear and thrust plate out the front without nicking lobes or bearings.
10. Install: oil journals, lubricate lobes; assemble key, spacer, thrust plate and gear on the cam; slide in with marks aligned; tighten thrust plate screws (value disputed, 4.8).
11. Do not turn the crank again until the distributor is in. Refit cover, damper, tappets, pushrod cover, rockers, valve cover, distributor, fuel pump (new gasket, 12-18 ft-lb), radiator; fill; set timing.

---

## 4. Conflicts between sources

4.1 **Rocker mounting on a 1986 head.**
- Bolt-down fulcrum: [1] lists the fulcrum-bolt design for "1985-87 6-300"; the 1986 head procedure says "Loosen the rocker arm bolts"; the 1986 torque chart says "Rocker Arm Bolt"; the parts catalog shows new head part numbers starting 1985 [6, 7]; forum excerpts say "Ford went to pedestal mounts for the 300 in '85" [10].
- Stud and nut: the same 1986 database still carries stud-nut wording in its valve-clearance text and labels the spec "Rocker Arm Stud Nut Torque"; Chilton (1976-86) only draws the stud type; Haynes says "stud nut (early models) or bolt (later models)" with no year.
- The torque (17-23 ft-lb) is the same either way. Head swaps are common on old trucks, so look before modelling.

4.2 **Manifold tightening order.** Chilton Fig. 70 numbers the same drawing differently: upper row rear to front 13(nut), 10, 6, 1, 4(nut), 8, 12(nut); lower row rear to front 11, 7, 3, [nut], 2, 5, 9. The 1980 Ford manual, the 1986 database figure ("Exc. 1987") and Haynes "early models" all agree on the order in 2.4. The nut positions are the same in both.

4.3 **Head bolt steps and thread treatment.** 1986/1987: 50-55 / 60-65 / 70-85 ft-lb. 1980 factory, Chilton text and Haynes: 55 / 65 / 85. Factory text says oil the threads; Chilton adds "Coat the threads of the no. 1 and 6 bolts for the right side of the cylinder head with ... water-resistant sealer" (not in any factory text read).

4.4 **Valve cover torque.** 1986: 70-105 in-lb [1], [4 chart]. Haynes: 72-108 in-lb. 1980 factory: 4-7 ft-lb. The 1987 manual prints both 4-7 ft-lb and 70-105 in-lb in different places. Chilton's text still says 48-84 in-lb.

4.5 **Pushrod cover torque.** 25-35 in-lb (1986 chart, 1987) vs 15-20 in-lb (1980) vs 18-27 in-lb (Haynes) vs "15-20 ft. lbs." in Chilton (same digits as the 1980 in-lb figure).

4.6 **Oil pan screw torque.** 10-12 ft-lb (1986 chart; Chilton 1985-86) and 120-144 in-lb on the drawing agree with each other; 10-15 ft-lb in the 1980 chart, 1987 text and Haynes.

4.7 **Oil pump and pickup torque.** Pump to block: the 1986 chart prints 14-20 N-m beside 10-12 ft-lb (the two do not match); 10-15 ft-lb in 1980/1987/Haynes; 12-15 in Chilton text. Pickup to pump: 10-15 ft-lb everywhere except Chilton text "5-7 ft. lbs."

4.8 **Camshaft thrust plate torque.** 12-18 ft-lb (1986 and 1987 charts, Haynes) vs 9-12 ft-lb (1980 chart; also still in the 1987 procedure text).

4.9 **Damper bolt.** Length printed as 2" (1980 key; 1987 internal key) and 1.75" (1987 external key) for the same part number. The 1987 front-seal procedure prints 70-90 ft-lb where every chart says 130-150.

4.10 **Intake-to-exhaust nuts and exhaust pipe.** Joining nuts 22-32 [1] vs 28-33 [4] vs 28-32 [5] ft-lb. Pipe to manifold 25-38 [1] vs 25-35 / 35 [4]. Chilton's text also gives a flat "26 ft. lbs." for the head fasteners.

4.11 **Timing gear backlash and runout.** Backlash .002-.004 (1980 Ford, 1986 database, Chilton) vs .004-.010 (1987 Ford); Haynes prints "0.004 to 0.100". Gear face runout .005/.005 (factory) vs cam .006, crank .003 (Chilton).

4.12 **Spark plug torque and type.** 10-15 ft-lb in the Ford chart (1980, 1986, 1987, Chilton) vs 15-20 ft-lb on the 1986 database spark plug page. BSF42C (Ford recall kit, 1985-86 4.9L) vs BSF44C (Haynes).

4.13 **Compression ratio, capacity, output.** CR 8.4:1 (Chilton 1976-86; Ford 1983 facts book, which also lists 8.7 for the F-100 Fuel Saver) vs "8.0 : 1 for 1973 to 1986" [9]. Oil 5 qt plus 1 for the filter (Ford, 1986 database) vs "5 qts w/ filter" [9]. Output for 1986 not found: the Ford 1983 book gives "120 @ 3200" hp and "251 @ 1600" lb-ft on its 49-state F-150 / F-250 4x4 / Bronco rows (the F-150 4x4 row label itself is illegible in the scan's text layer); [9] gives 101-120 hp @ 3400 and 223 lb-ft @ 1600 for 1978-86.

4.14 **Head removal method.** Factory text lifts the head with both manifolds attached; Haynes removes the manifolds first.

4.15 **Oil filter insert / adaptor.** Insert 15-35 (1986/87) vs 20-30 ft-lb (1980, Haynes). Adaptor 40-50 (factory) vs 38-42 (Chilton, "6-300 HD").

4.16 **Oil pan gasket form.** Four pieces in every Ford drawing through 1987; Haynes says "Later models use a one-piece gasket" with no year.

4.17 **Flywheel bolt treatment.** Factory: oil-resistant sealer / pipe sealant with Teflon on the threads. Haynes: thread-locking compound. Chilton: "Always use new bolts when installing the flywheel."

4.18 **Other differences noticed.** Chilton prints main bearing bore 2.3990-2.4005 where Ford prints 2.5902-2.5910 (2.3982-2.3990 is Ford's main journal diameter). Rocker ratio 1.62 (1980) vs 1.61 (1987). Oil ring gap .010-.035 (1980) vs .015-.055 (1987). Tappet-to-bore service limit .005 (Ford tables) vs 0.006 (1986 database).

---

## 5. NOT FOUND / unverified

Not found in any source read (do not display a value):

- Valve cover bolt count; valve cover bolt head size; purpose and exact position of the one "stud and washer".
- Pushrod cover bolt count, thread and tightening order. (Forum-sourced, unverified: "six bolts" [10], from a search excerpt only.)
- Timing cover bolt count; which cover bolts also hold the water pump or timing pointer.
- Crank pulley-to-damper bolt count and thread.
- Cylinder head bolt thread, length and head size.
- Connecting rod nut thread; main cap bolt thread and bolts per cap; flywheel bolt thread; drain plug thread; manifold stud threads.
- Every wrench / socket size.
- Crankshaft gear material; cam gear material for 1986 specifically (phenolic is printed for 1987 only).
- Spark plug thread diameter, reach and seat type.
- Exhaust outlet flange stud count as text (2 are drawn in one Chilton figure).
- Whether this truck has an oil filter adaptor.
- Any 4x4-specific step for in-chassis oil pan removal.
- Bore spacing, deck height, engine weight. (Commonly quoted on forums, unverified: deck height 10.00 in.)
- Pushrod length; rocker fulcrum guide count; intake-to-exhaust fastener thread.
- 1986 values where only 1980 and 1987 are printed and they differ: oil ring gap upper limit, rocker arm ratio.
- Compression ratio and rated output for 1986 from a Ford source (the 1986 database has no such page for this truck).

Sources that could not be opened:

- Gary's Garagemahal "1985 FSM Section", "1981 FSM Section" and 1986 specification sheets for the 300 six are OneDrive embeds; they returned access errors and were not read. These are the most likely place to settle the 1986-specific gaps above.
- ford-trucks.com threads returned HTTP 403; forum items here come from search-result excerpts only.
- The 1986 database [1] returned HTTP 502 intermittently; every page listed under source 1 was eventually read. Its "Engine: Service and Repair" (engine removal) page was not used here. Much of its procedure text is condensed multi-year text, so a step in it is not proof that the step applies to 1986.
- The 1980 manual's text is OCR; figures quoted from it were checked against the page images where a page image was available (exploded views and keys, manifold figure, torque chart). Its spec tables on pages 21-11-35 to 21-11-37 were read from OCR text only and cross-checked against the 1987 tables; page 21-11-38 (fuel pump, standard torque limits) and the torque chart on 21-11-39 were read from the page images.

---

## 6. Sources

1. **Operation CHARM - "1986 Ford F 150 4WD Pickup L6-300 4.9L Service Manual".** Third-party archive of a commercial service database for exactly this truck and year; reproduces Ford text, Ford figures (art numbers visible) and the Ford torque chart, mixed with generic multi-year text. Covers 1986.
   Base: https://charm.li/Ford%20Truck/1986/F%20150%204WD%20Pickup%20L6-300%204.9L/Repair%20and%20Diagnosis/
   Pages used under "Engine, Cooling and Exhaust/Engine/": Cylinder Head Assembly (Service and Repair; Specifications; Rocker Arm Assembly; Valve Cover; Valve Clearance); Specifications/Mechanical Specifications (Head Torque Sequence; Intake Manifold; Torque Specifications); Engine Lubrication (Oil Pan; Oil Pump); Timing Components/Timing Cover (incl. TSB 86-10-15); Camshaft, Lifters and Push Rods/Camshaft; Seals and Gaskets/Rear Crankshaft Main Bearing Seal (incl. TSB 86-3-14); Tune-up and Engine Performance Checks/Spark Plug (incl. recall 91E05); Cylinder Block Assembly (Connecting Rod; Crankshaft; Harmonic Balancer; Piston; Piston Pin; Piston Ring); Timing Components (Camshaft Gear/Sprocket; Crankshaft Gear/Sprocket); Camshaft, Lifters and Push Rods/Lifter; Intake Manifold; Compression Check. Under "Specifications/Mechanical Specifications/": Valve Spring; Valve, Intake/Exhaust; Valve Guide; Valve Seat; Flywheel; Spark Plug; Firing Order. Also "Engine, Cooling and Exhaust/Exhaust System/Exhaust Manifold/Service and Repair" and "Specifications/Capacity Specifications/Engine Oil".
2. **1980 Ford Truck Engine Shop Manual, Section 21-11 "4.9L (300 CID) Six-Cylinder Engine"** (pages 21-11-1 to 21-11-40). Ford factory manual. Covers 1980 (carbureted, stud-mounted rockers). https://archive.org/details/1980-ford-truck-bce-shop-manual (file "1980 FORD TRUCK ENGINE SHOP MANUAL E-100 THRU E-350").
3. **1987 Ford Bronco / Econoline / Light Truck Engine Shop Manual (Volume B), Section 21-11.** Ford factory manual. Covers 1987 (EFI; bolt-down rockers; different manifolds). https://archive.org/details/ford1987broncoeconolinelighttrucke150e250e350f150f250f350engineshopmanualbocr574pages
4. **Chilton's Ford Pick-Ups and Bronco 1976-86 Repair Manual** (Chilton Book Company). Aftermarket manual. Covers 1976-86. https://archive.org/details/chiltons-ford-pick-ups-and-bronco-1976-86-repair-manual-chilton-book-company (chapter 3: charts p. 3-9, 3-17, 3-76 to 3-91; Figs. 26, 70, 93, 119).
5. **Haynes Ford Pick-ups & Bronco 1980 to 1995 Automotive Repair Manual.** Aftermarket manual. Covers 1980-95; rarely states the year a change took effect. https://archive.org/details/haynes-ford-pick-ups-bronco-1980-to-1995-automotive-repair-manual-mark-christman (chapters 1, 2A, 2D).
6. **Ford Master Parts Catalog illustrations, 4.9L, "1980/89 Light Truck", hosted on Gary's Garagemahal.** Ford parts-catalog art and part listings. Covers 1980-89. https://www.garysgaragemahal.com/300-six1.html
7. **Gary's Garagemahal - "300 Six" page text.** Specialist enthusiast reference summarising the Ford catalog (four head part numbers by year range). Covers 1980-89. Same URL as 6.
8. **1983 Ford Light Truck Facts Book.** Ford dealer publication. Covers 1983 only. https://archive.org/details/1983-ford-light-truck-facts-book
9. **f150hub.com - "Ford 300 cid (4.9L) I-6".** Specialist website. Covers 1965-96 in general terms. https://www.f150hub.com/specs/ford-300.html
10. **ford-trucks.com forum threads** (forum; pages themselves returned HTTP 403, search-result excerpts only). https://www.ford-trucks.com/forums/417904-stud-or-pedestal-mount.html ; https://www.ford-trucks.com/forums/1192870-head-question.html ; https://www.ford-trucks.com/forums/1227894-rocker-stud-sizes.html ; https://www.ford-trucks.com/forums/989895-push-rod-cover.html
11. **ARP head stud kit 152-4001, "6-Cylinder 240/300", retailer listing.** Used only to corroborate the count of fourteen head fasteners. https://www.cjponyparts.com/arp-hex-head-stud-kit-6-cylinder-240-300/p/HBK1524001/
