# 1986 Ford F-150 4x4 — vehicle specification

This is the engineering reference for the simulator. Every fastener count, size, torque, removal order, wire colour and dimension that the 3D models and the app use is read from this file by `npm run spec`. No count, size, torque, wire colour or published dimension is typed into code. Drawing proportions that no source gives (casting contours, bracket shapes, where a bolt sits on a flange) live in the model builders and are estimates.

**Status of the research (8 December 2026).** No complete 1986 Ford Truck Shop Manual could be read online; the one section that carries 1986-era revision dates is the rear axle's. The values here come from the nearest factory material that could be read: Ford's 1980, 1985 and 1987 shop manuals, Ford's 1981 and 1986 wiring manuals, the Ford Master Parts Catalog for 1980–89 light trucks, Ford dealer data books, BorgWarner's transfer case manual, and a service database filed for exactly this truck that reproduces Ford's 1986 torque charts. Chilton and Haynes are used as cross-checks. Where those do not print a figure, this file says so instead of supplying one.

## Vehicle configuration

| Item | This truck | What the sources add | Src |
| --- | --- | --- | --- |
| Model | 1986 F-150 4x4, regular cab, 116.8 in wheelbase, 6-3/4 ft Styleside box | Base trim level is called "Standard" in 1986 | S802 |
| Engine | 4.9L (300 cu in) inline six | Built in 1986 with electronic engine control, a feedback carburetor and a TFI distributor; this truck has been converted (next two rows) | S401 S301 |
| Carburetor | 1981 Carter YFA 1-barrel, non-feedback | Ford E1TZ 9510-D (tag E1TE-DA) is the 1981 F-150 4WD unit for a manual transmission without A/C; read the tag on the truck's carburetor | S306 |
| Ignition | Duraspark II: blue-grommet module on the left fender apron, magnetic-pickup distributor, canister coil | How the conversion was wired is not documented anywhere | S401 S407 S413 |
| Emission equipment | Air pump removed and its ports plugged | A stock truck carried more (EGR, canister, converter, heated air cleaner); none is modelled until confirmed | S206 S307 |
| Air conditioning | None | | — |
| Power steering | Ford C-II pump, Ford integral recirculating-ball gear | | S202 S807 |
| Brakes | Power, dash-mounted Bendix booster, dual master cylinder; front discs, rear 11 × 2-1/4 in drums | No rear anti-lock in 1986 | S805 S806 S706 S703 |
| Alternator | Not settled: external-regulator or integral-regulator | Look for a regulator on the right fender apron | S210 S402 |
| Transmission | New Process 435 4-speed, hydraulic clutch | Ford's 1986 dealer book calls the Warner T-18 standard and the NP435 a fleet option | S512 S516 |
| Transfer case | BorgWarner 1345, part-time | Ford's 1986 dealer book gives the F-150 an NP208; the parts catalog lists a Warner 1345 for 1986–87 F-150. Read the tag. | S512 S513 |
| Front axle | Dana 44 twin traction beam, coil springs, radius arms, manual locking hubs | | S601 S602 |
| Rear axle | Ford 8.8 in, leaf springs with an overload leaf | A 1983–86 F-150 could also have the 9 in axle. Check for the 10-bolt stamped cover. | S701 S703 |
| Fuel | Two tanks (16.5 gal midship, 19 gal aft of the axle), solenoid selector valve on the left frame rail, mechanical pump on the block | | S309 S310 S403 |
| Wheels and tires | 15 × 6 steel wheels, 5 studs on 5.50 in; P235/75R-15XL | | S708 S802 |
| Colours | Dark Spruce exterior, beige interior | Ford code 4J is "Dark Spruce Metallic". 1986 offered no beige or tan interior; Chestnut is the nearest. | S802 S811 S812 |

## How to read this document

**Confidence.** Every row that states a count, size, torque, wire or dimension carries one of four ratings.

| Code | Meaning |
| --- | --- |
| A | Printed in a Ford or component-maker publication that covers this truck's year or part; or printed the same in Ford shop manuals on both sides of 1986; or printed in an adjacent-year Ford shop manual and in the 1986 service data's copy of the Ford chart |
| B | One adjacent-year Ford shop manual on its own; the 1986 service data on its own; Chilton or Haynes; a specialist catalog; a count read off a factory drawing; or a Ford diagram of an arrangement this truck was converted to rather than built with |
| C | A forum, a single weak source, or a position read off a drawing |
| U | No source. The value is a placeholder or the row says what is missing. |

**Rules this file follows.**

- **No guessed counts.** A quantity that no source prints is `TBD`. A `TBD` group cannot be modelled: the model builder refuses it. Hose clamps are the one exception: one per hose end, rated U.
- **Uncounted groups are not drawn.** For a `TBD` group the model has neither the fasteners nor their holes, so nothing on screen implies a count.
- **Unpublished threads.** A counted group whose thread no source prints is drawn at an estimated size (the `DRAWN` list in `blender/assets/engine/layout.py`). Its size cell here still reads "Not published" and the app shows no wrench size for it.
- **No guessed torque.** Where no source prints a torque for a minor fastener, the torque cell reads `Standard Grade 5/8 fastener torque by diameter` and the table in the next section applies once the fastener's diameter and grade have been read off the truck.
- **No published torque.** Tapping screws, trim screws, hose clamps, wing nuts, tube nuts and the like are not graded bolts, so the Grade 5/8 table does not apply to them. Where no source prints a figure for one, the torque cell reads `No published torque` and the app shows no number.
- **Torque is quoted as printed**, in ft-lb or in-lb. Where a row gives steps, the last figure is the final torque.
- **Disputed values.** Where sources disagree, the torque cell holds the value that satisfies all of them, or the value from the nearest factory year, and the note opens with "Disputed" and says who prints what. Where there is no common value, the torque cell itself opens with "Disputed" and gives both.
- **Sizes.** "Not published" means no source prints the thread. **No manual read prints a wrench or socket size for any fastener on this truck.** Where a thread is published and the head is a plain hex, the model draws the standard head for that thread; a socket size shown in the app on that basis is marked as standard for the thread, not confirmed.
- **Left and right** are as seen from the driver's seat.
- **Per-side quantities.** An id written with a list in braces, such as `faxle.{lh,rh}.caliper.pin`, stands for one group per alternative. The quantity on such a row is for each one: "2" means two per side.
- **Materials** in the part trees are colours for drawing, not sourced facts.
- **Part numbers** are Ford service numbers from the Master Parts Catalog, given so that a part can be identified. They are not a parts-ordering reference.

**What the build reads.** Tables whose first column is `Group ID` (fasteners), `Part ID` (parts that screw in by their own thread), `Wire ID`, `Dim ID` or `Src`, and the fenced `parttree` and `seq` blocks. Every other table and all prose is for people. The formats are defined in `docs/ARCHITECTURE.md`.

## Standard Grade 5/8 fastener torque by diameter

This table is what the flag `Standard Grade 5/8 fastener torque by diameter` points to. It is Fastenal's torque-tension chart for SAE J429 Grade 5 and Grade 8 bolts (S901), calculated for a clamp load of 75% of proof load. It is advisory: a general value for a clean, undamaged fastener, **not a Ford specification**. Grade 5 heads carry three radial lines and Grade 8 heads six. Use the Grade 5 column unless the head on the truck is marked Grade 8.

The 1/4 in and 5/16 in rows are in in-lb; every other row is in ft-lb. "Plain, dry" is the chart's K = 0.20 column, "zinc plated, dry" K = 0.17 and "lubricated" K = 0.15.

| Thread | Grade 5: plain, dry | Grade 5: zinc plated, dry | Grade 5: lubricated | Grade 8: plain, dry | Grade 8: zinc plated, dry | Grade 8: lubricated |
| --- | --- | --- | --- | --- | --- | --- |
| 1/4-20 | 101 in-lb | 86 in-lb | 76 in-lb | 143 in-lb | 122 in-lb | 107 in-lb |
| 1/4-28 | 116 in-lb | 99 in-lb | 87 in-lb | 164 in-lb | 139 in-lb | 123 in-lb |
| 5/16-18 | 209 in-lb | 178 in-lb | 157 in-lb | 295 in-lb | 251 in-lb | 221 in-lb |
| 5/16-24 | 231 in-lb | 197 in-lb | 174 in-lb | 327 in-lb | 278 in-lb | 245 in-lb |
| 3/8-16 | 31 ft-lb | 26 ft-lb | 23 ft-lb | 44 ft-lb | 37 ft-lb | 33 ft-lb |
| 3/8-24 | 35 ft-lb | 30 ft-lb | 26 ft-lb | 49 ft-lb | 42 ft-lb | 37 ft-lb |
| 7/16-14 | 49 ft-lb | 42 ft-lb | 37 ft-lb | 70 ft-lb | 59 ft-lb | 52 ft-lb |
| 7/16-20 | 55 ft-lb | 47 ft-lb | 41 ft-lb | 78 ft-lb | 66 ft-lb | 58 ft-lb |
| 1/2-13 | 75 ft-lb | 64 ft-lb | 57 ft-lb | 106 ft-lb | 90 ft-lb | 80 ft-lb |
| 1/2-20 | 85 ft-lb | 72 ft-lb | 64 ft-lb | 120 ft-lb | 102 ft-lb | 90 ft-lb |
| 9/16-12 | 109 ft-lb | 92 ft-lb | 82 ft-lb | 154 ft-lb | 130 ft-lb | 115 ft-lb |
| 9/16-18 | 121 ft-lb | 103 ft-lb | 91 ft-lb | 171 ft-lb | 146 ft-lb | 128 ft-lb |
| 5/8-11 | 150 ft-lb | 128 ft-lb | 113 ft-lb | 212 ft-lb | 180 ft-lb | 159 ft-lb |
| 5/8-18 | 170 ft-lb | 144 ft-lb | 127 ft-lb | 240 ft-lb | 204 ft-lb | 180 ft-lb |
| 3/4-10 | 267 ft-lb | 227 ft-lb | 200 ft-lb | 376 ft-lb | 320 ft-lb | 282 ft-lb |
| 3/4-16 | 297 ft-lb | 253 ft-lb | 223 ft-lb | 420 ft-lb | 357 ft-lb | 315 ft-lb |

Three limits apply:

- Most rows that carry the flag also have an unpublished thread, so no number can be shown for them until the fastener has been measured on the truck.
- Ford's own general tables are better where they exist. The engine section quotes Ford's table for engine threads and the drivetrain section quotes BorgWarner's for the transfer case; use those first for a fastener on those assemblies.
- The chart covers inch threads only. A few body and crossmember fasteners are listed by Ford as M10 or M12; they stay without a figure until the property class is read off the bolt head.

## Engine long block (4.9L, 300 cu in inline six)

No 1986 Ford engine shop manual could be opened. The values below rest on three things: the service data filed for exactly this truck (1986 F-150 4WD, 4.9L), which reproduces Ford's 1986 torque chart and drawings (S206); the 1980 Ford engine manual (S201); and the 1987 Ford engine manual (S203). Chilton and Haynes are cross-checks (S603 S205). **No source prints a wrench size or the thread of the head bolts, rod nuts, main bolts or flywheel bolts.**

Two more Ford documents were read afterwards, page by page in an on-screen viewer: section 21-11 of the 1985 Ford Truck Shop Manual, all 38 pages (S228), and the three 4.9L pages of the 1986 dealer specification sheets (S229). The 1985 manual is the nearest factory shop manual to this truck that could be read. It confirms the torque chart, the 14 head bolts, the 25 oil pan screws, the 13 manifold fasteners and the bolt-down rockers. Its exploded views draw one fastener of each kind and have no quantity column, so most other counts are still unprinted. The reading notes are in `docs/research/R9-engine-1985-fsm.md`.

### Specifications

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Layout | Inline six, overhead valves, 12 valves, camshaft in the block | A | S201 S203 |
| Bore and stroke | 4.00 × 3.98 in | A | S201 S203 S603 |
| Firing order | 1-5-3-6-2-4 | A | S206 S201 S203 |
| Cylinder numbering | No. 1 at the front, No. 6 at the rear | B | S206 S205 |
| Rotation | Crankshaft clockwise seen from the front; distributor clockwise seen from above | B | S205 S206 |
| Valve order, front to rear | E-I-E-I-E-I-E-I-E-I-E-I | A | S206 S201 S203 |
| Main bearings | Seven; No. 5 takes thrust | A | S201 S203 |
| Camshaft bearings | Four | A | S206 S201 S203 |
| Block and crankshaft | Cast iron block; cast nodular iron crankshaft | A | S201 S203 |
| Pistons | Aluminium alloy with steel struts; three rings (two compression, one oil); the notch in the crown faces forward | A | S201 S203 |
| Piston pin | Pressed into the rod | A | S206 S201 |
| Tappets | Hydraulic, 12, riding directly on the camshaft | A | S201 S203 |
| Timing drive | Helical gears, crankshaft gear to camshaft gear; no chain. One timing mark on each gear. | A | S201 S203 |
| Camshaft gear material | Cloth-reinforced phenolic camshaft gear on a steel crankshaft gear (1986 dealer sheet; the 1987 manual also says phenolic) | A | S229 S203 |
| Oil pump | Rotor type in the pan, driven by an intermediate shaft from the distributor | A | S206 S203 |
| Rear main seal | One piece, pressed into the block and rear cap from behind, lip forward | A | S206 S201 S203 |
| Oil pan gasket | Four pieces: left and right side gaskets, front seal, rear seal | A | S206 S201 S203 |
| Oil capacity | 5.0 qt, plus 1 qt with the filter | A | S206 S201 S203 |
| Oil pressure | 40–60 psi hot at 2000 rpm | A | S201 S203 S603 |
| Compression ratio | 8.5:1 nominal on the 1986 dealer sheet for trucks under 8500 lb GVWR; 8.4:1 in Chilton and a 1983 Ford dealer book; one enthusiast page says 8.0:1 | B | S229 S603 S108 S425 |
| Valve clearance | Not adjustable. Collapsed-tappet gap 0.125–0.175 in desired (0.100–0.200 allowed), corrected with a longer or shorter pushrod. | A | S206 S201 S203 |
| Head flatness | 0.006 in in any 6 in; 0.007 in overall | A | S206 S201 S203 |
| Valve seat and face | Seat 45°, face 44° | A | S206 S201 S203 |
| Valve springs, 1985–86 | Installed height 1.61–1.67 in intake, 1.44–1.50 in exhaust. Closed coils go against the head. | A | S206 S203 S201 |
| Exhaust valves | Carry rotators | A | S201 S203 |
| Piston to bore | 0.0010–0.0018 in (1986) | B | S206 |
| Crankshaft end play | 0.004–0.008 in | A | S201 S203 |
| Rod side clearance | 0.006–0.013 in | A | S201 S203 |
| Bearing clearance, rod and main | 0.0008–0.0015 in desired | A | S201 S203 |
| Camshaft end play | 0.001–0.007 in | A | S206 S203 |
| Timing gear backlash | 0.002–0.004 in (1980 Ford, the 1986 data, Chilton). The 1987 Ford manual prints 0.004–0.010. | B | S201 S206 S603 S203 |
| Rated output, 1986 | 120 hp at 3000 rpm and 250 lb-ft at 2000 rpm for an F-150 with a manual transmission and a 2.47 or 3.08 axle; 125 hp at 3200 rpm and 245 lb-ft at 1800 rpm for other trucks under 8500 lb GVWR. The 1986 dealer sheet calls these "representative 1985" SAE net ratings. Which line fits this truck depends on its axle ratio. | B | S229 |
| Rocker ratio, lobe lift and valve lift | 1.61:1; 0.249 in lobe lift, intake and exhaust; 0.400 in valve lift | A | S228 S229 |
| Crankshaft journal lengths | Main journals 1.217 in (No. 1), 1.200 in (Nos. 2 to 6) and 1.245 in (No. 7); crankpins 1.001 in | A | S229 |
| Piston length | 3.39 in for trucks under 8500 lb GVWR | A | S229 |
| Bore spacing and deck height | 4.480 in between bore centres; 10.000 in from the crankshaft centre to the deck (Ford Racing's chart for the 300 six, 1965–96) | A | S222 |
| Overall length, width, height and weight | Not found in any Ford source. One forum measurement gives 28.56 in for the block, front face to rear face (C). | U | S226 |

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.bore` | Cylinder bore | 4.00 in | A | S201 S203 |
| `eng.stroke` | Stroke | 3.98 in | A | S201 S203 |
| `eng.rod_length` | Connecting rod, centre to centre (6.2082–6.2112) | 6.2082 in | A | S201 S203 |
| `eng.main_journal` | Main journal diameter (2.3982–2.3990) | 2.3982 in | A | S201 S203 |
| `eng.rod_journal` | Rod journal diameter (2.1228–2.1236) | 2.1228 in | A | S201 S203 |
| `eng.cam_journal` | Camshaft journal diameter, all four (2.017–2.018) | 2.017 in | A | S206 S201 S203 |
| `eng.piston_pin_diameter` | Piston pin diameter (0.9749–0.9754) | 0.9749 in | A | S206 S201 |
| `eng.piston_pin_length` | Piston pin length (3.150–3.170) | 3.150 in | A | S206 S201 |
| `eng.tappet_diameter` | Tappet diameter (0.8740–0.8745) | 0.8740 in | A | S206 S201 S203 |
| `eng.valve_stem` | Valve stem diameter, intake and exhaust (0.3416–0.3423) | 0.3416 in | A | S206 S201 S203 |
| `eng.intake_valve_head` | Intake valve head diameter (1.769–1.793; 1987 print) | 1.769 in | B | S203 S603 |
| `eng.exhaust_valve_head` | Exhaust valve head diameter (1.551–1.569; 1987 print) | 1.551 in | B | S203 |
| `eng.bore_spacing` | Distance between cylinder bore centres | 4.480 in | A | S222 |
| `eng.deck_height` | Crankshaft centre to the block deck | 10.000 in | A | S222 |
| `eng.piston_compression_height` | Piston pin centre to the crown | 1.757 in | A | S222 |
| `eng.block_length` | Block, front face to rear face (one owner's measurement of a 1971 block) | 28.56 in | C | S226 |
| `eng.head_gasket_bore` | Head gasket bore, Fel-Pro 1024 | 4.180 in | B | S224 |
| `eng.head_gasket_thickness` | Head gasket thickness, compressed, Fel-Pro 1024 | 0.039 in | B | S224 |
| `eng.valve_length` | Valve overall length, intake and exhaust (120.7 mm in a rebuilder's table for 1985–96) | 4.752 in | C | S225 |
| `eng.pushrod_length` | Pushrod length (1986 dealer sheet; a parts listing for 1965–84 engines gives 10.136) | 10.16 in | A | S229 S226 |
| `eng.pushrod_diameter` | Pushrod diameter (same listing) | 0.3125 in | C | S226 |
| `eng.crank_length` | Crankshaft overall length (1986 dealer sheet) | 31.65 in | A | S229 |
| `eng.flywheel_ring_gear_od` | Flywheel ring gear outside diameter (a replacement for Ford E0TZ-6375-A) | 14.250 in | B | S223 |
| `eng.flywheel_teeth` | Ring gear teeth | 164 teeth | B | S223 |
| `eng.flywheel_bolt_circle` | Flywheel-to-crankshaft bolt circle | 3.000 in | B | S223 |
| `eng.flywheel_face_offset` | Crankshaft mating face to the pressure plate mounting face | 0.980 in | B | S223 |
| `eng.pressure_plate_bolt_circle` | Pressure plate bolt circle on the flywheel (3/8-16 threads) | 12.375 in | B | S223 |
| `eng.cam_gear_teeth` | Camshaft gear teeth (counted on the 1986 timing-mark drawing; one forum parts list agrees) | 58 teeth | C | S206 S226 |
| `eng.crank_gear_teeth` | Crankshaft gear teeth (same two sources) | 29 teeth | C | S206 S226 |

### Layout the model is built on

No Ford drawing gives the engine's outside dimensions, so the 3D model is built outward from the published figures above. The rows below are the remaining layout figures the model needs. Rows rated C were scaled from a factory drawing, using the 4.480 in bore spacing as the ruler. **Rows rated U are estimates made so that the engine can be drawn in proportion; they are not specifications and must not be used for machining or parts selection.** Finer shape details (wall thicknesses, boss sizes, bracket outlines) live in the builder modules under `blender/assets/engine/` and are estimates throughout.

The engine datum is the crankshaft centreline where it meets the rear face of the block.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.layout.end_bore_offset` | Block end face to the nearest bore centre, front and rear (block length less five bore spacings, split equally) | 3.08 in | U | — |
| `eng.layout.cam_centre_distance` | Crankshaft centre to camshaft centre | 4.95 in | U | — |
| `eng.layout.cam_angle` | Camshaft above horizontal, toward the left side, seen from the front (scaled from the timing-mark drawing) | 47 deg | C | S206 |
| `eng.layout.head_bolt_row_spacing` | Distance between the two rows of head bolts (scaled from the head bolt drawing) | 4.53 in | C | S206 |
| `eng.layout.head_width_left` | Bore centreline to the pushrod-side face of the head (scaled from the head bolt drawing) | 3.50 in | C | S206 |
| `eng.layout.head_width_right` | Bore centreline to the manifold face of the head (scaled from the head bolt drawing) | 3.65 in | C | S206 |
| `eng.layout.head_height` | Head, gasket face to valve cover rail | 3.56 in | U | — |
| `eng.layout.valve_offset` | Valve row offset from the bore centreline, toward the manifold side | 0.60 in | U | — |
| `eng.layout.valve_pair_spacing` | Exhaust valve to intake valve of one cylinder | 2.00 in | U | — |
| `eng.layout.valve_cover_height` | Valve cover height (an aftermarket steel cover for 1965–87 engines) | 3.25 in | C | S227 |
| `eng.layout.pan_rail_height` | Oil pan rail relative to the crankshaft centre | 0 in | U | — |
| `eng.layout.sump_depth` | Oil pan, rail to the bottom of the sump | 7.4 in | U | — |
| `eng.layout.pan_front_depth` | Oil pan, rail to the bottom of the shallow front section | 4.3 in | U | — |
| `eng.layout.distributor_tilt` | Distributor axis, tilted outward from vertical (chosen so the oil pump drive passes beside the No. 4 main cap) | 20 deg | U | — |
| `eng.layout.crank_flange_offset` | Rear face of the block to the crankshaft's flywheel face | 0.75 in | U | — |

**Other estimates.** Beyond the rows above, these parts of the engine model are drawn to look right and to fit together, with no source for their size or position: the outside shape of the block, head and oil pan; the oil pump (drawn with its body low in the sump, on a neck below the distributor, bolted to two bosses beside the No. 4 main bearing web); where the water pump, alternator, power steering pump, starter, fuel pump, coil and front mounts sit; every bracket; the belt planes; and where bolts sit round a flange when their count is known but no drawing dimensions them. The front of the engine is laid out to the crankshaft's published overall length. All of these are plain numbers in `blender/assets/engine/layout.py` and the builder modules beside it.

**The block's rear face.** The flange the flywheel housing bolts to is drawn above the oil pan rail only, with no bolt holes and no lower ears. No source read gives the bolt pattern, and the positions tried could not be squared with the starter and the oil pan as drawn. The flange is finished in Phase 3, once the clutch housing pattern is confirmed; until then the rear cover plate and the starter sit where they look right.

### Rocker arm type

The 1985–86 engine has the bolt-down type. The 1985 Ford manual draws it and labels the parts "attaching bolt, fulcrum, rocker arm, fulcrum guide, threaded pedestal", prints the thread as 5/16-18 and the torque as 17–23 ft-lb; the 1986 dealer sheet lists the rocker adjustment as a "hex head self lock screw" (S228 S229). The 1986 service data lists the same design for 1985–87 (S206). The 1980–84 engine used a stud and nut, which is why Chilton and one passage of the service data still describe that (S603 S201). A swapped head is possible on a truck this old: a nut on a stud under the valve cover means an earlier head.

**What the model draws.** The bolt-down type: a hex bolt through a fulcrum and a stamped rocker into a threaded pedestal on the head, with a two-hole fulcrum guide under each cylinder's pair of rockers (S228 S206). The guide count of six is read off the head bolt drawing, which shows the rocker positions linked in pairs. If the truck turns out to have studs and nuts, the twelve rocker groups and the guides change.

### Part tree

Materials are rendering choices. The manifold, cover and pan materials below are not taken from a source; check the intake manifold with a magnet.

```parttree
eng | 4.9L 300 inline six | - | asset:300_i6
  eng.top | Valve cover and valve train | -
    eng.top.oil_cap | Oil filler cap | steel_stamped
    eng.top.pcv_valve | PCV valve and grommet | plastic_black
    eng.top.pcv_hose | PCV hose | rubber_black | hose
    eng.top.valve_cover | Valve rocker arm cover | paint_engine
    eng.top.valve_cover_gasket | Valve cover gasket | gasket_cork | gasket
    eng.top.rocker_{1..12} | Rocker arm and fulcrum {1..12}, counted from the front | steel_stamped
    eng.top.fulcrum_guide | Rocker fulcrum guide, one per cylinder (bolt-down rockers only) | steel_stamped | x6
    eng.top.pushrod | Pushrod | steel_machined | x12
    eng.top.pushrod_cover | Pushrod (side) cover | paint_engine
    eng.top.pushrod_cover_gasket | Pushrod cover gasket | gasket_cork | gasket
    eng.top.tappet | Hydraulic tappet | steel_machined | x12
  eng.head | Cylinder head | -
    eng.head.casting | Cylinder head | paint_engine
    eng.head.gasket | Cylinder head gasket | gasket_composite | gasket
    eng.head.valve_spring | Valve spring, retainer and keys | steel_machined | x12
    eng.head.stem_seal | Valve stem seal | rubber_black | x12
    eng.head.intake_valve | Intake valve | steel_machined | x6
    eng.head.exhaust_valve | Exhaust valve | steel_machined | x6
  eng.manifold | Intake and exhaust manifolds | -
    eng.manifold.intake | Intake manifold, 1-barrel | aluminum_cast
    eng.manifold.exhaust | Exhaust manifold | cast_iron
    eng.manifold.gasket | Intake manifold gasket | gasket_composite | gasket
  eng.front | Timing cover, gears and damper | -
    eng.front.pulley | Add-on crankshaft pulley for the power steering belt | steel_stamped
    eng.front.damper | Vibration damper with its integral pulley groove | cast_iron
    eng.front.cover | Cylinder front (timing) cover | paint_engine
    eng.front.cover_gasket | Front cover gasket | gasket_paper | gasket
    eng.front.crank_seal | Crankshaft front seal | rubber_black
    eng.front.slinger | Oil slinger | steel_stamped
    eng.front.cam_gear | Camshaft gear (phenolic in the 1987 manual; 1986 not confirmed) | phenolic
    eng.front.thrust_plate | Camshaft thrust plate | steel_machined
    eng.front.cam_spacer | Camshaft spacer | steel_machined
    eng.front.crank_gear | Crankshaft gear | steel_machined
  eng.oil | Oil pan, pump and filter | -
    eng.oil.filter | Oil filter | paint_chassis_black | threaded
    eng.oil.filter_insert | Oil filter mounting insert | steel_machined | threaded
    eng.oil.drain_plug | Oil drain plug and gasket | zinc_plated | threaded
    eng.oil.dipstick | Dipstick and tube | steel_stamped
    eng.oil.pan | Oil pan | paint_engine
    eng.oil.pan_gasket_{lh,rh} | {Left,Right} oil pan side gasket | gasket_cork | gasket
    eng.oil.pan_seal_{front,rear} | Oil pan {front,rear} seal | rubber_black | gasket
    eng.oil.pickup | Oil inlet tube and screen | steel_stamped
    eng.oil.pickup_gasket | Inlet tube gasket | gasket_paper | gasket
    eng.oil.pump | Oil pump | cast_iron
    eng.oil.pump_gasket | Oil pump gasket | gasket_paper | gasket
    eng.oil.pump_shaft | Oil pump intermediate shaft | steel_machined
  eng.rot | Pistons, rods and crankshaft | -
    eng.rot.cyl_{1..6} | No. {1..6} piston and rod | -
      eng.rot.cyl_{1..6}.rod_cap | No. {1..6} rod cap | steel_machined
      eng.rot.cyl_{1..6}.rod_bearing | No. {1..6} rod bearing shells | steel_machined
      eng.rot.cyl_{1..6}.rod | No. {1..6} connecting rod | steel_machined
      eng.rot.cyl_{1..6}.pin | No. {1..6} piston pin | steel_machined
      eng.rot.cyl_{1..6}.rings | No. {1..6} piston rings | steel_machined
      eng.rot.cyl_{1..6}.piston | No. {1..6} piston | aluminum_cast
    eng.rot.main_cap_{1..7} | No. {1..7} main bearing cap | cast_iron_machined
    eng.rot.main_bearing_{1..7} | No. {1..7} main bearing shells | steel_machined
    eng.rot.flywheel | Flywheel | cast_iron_machined
    eng.rot.rear_plate | Engine rear cover plate | steel_stamped
    eng.rot.rear_seal | Rear main seal | rubber_black
    eng.rot.pilot_bearing | Clutch pilot bearing | steel_machined
    eng.rot.crankshaft | Crankshaft | cast_iron_machined
  eng.cam | Camshaft | -
    eng.cam.camshaft | Camshaft | cast_iron_machined
    eng.cam.bearing | Camshaft bearing | steel_machined | x4
    eng.cam.rear_plug | Camshaft rear bearing plug | steel_stamped
  eng.block | Cylinder block | paint_engine
```

### Fasteners

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `eng.top.valve_cover.bolt` | Valve cover bolts and lock washers | TBD | 1/4-20 × 5/8 in; head size not published | 70–105 in-lb | any | B | S206 S603 S201 S203 S205 S228 | Disputed: 70–105 in-lb is the 1986 chart, Chilton's 1985–86 row and one place in the 1987 manual; 4–7 ft-lb is the 1980 manual and another place in the 1987 manual; Chilton's text prints 48–84 in-lb and Haynes 72–108. Count not printed anywhere. Tighten from the centre outward, part way, then to torque. The 1980 and 1987 exploded views also draw one stud and washer (Ford 384817-S) at the rear of the cover; its purpose is not stated. The 1985 manual prints both figures as well (4–7 ft-lb in two places, 70–105 in-lb in three) and draws the stud at the rear of the cover on the distributor side. |
| `eng.top.rocker_{1..12}.bolt` | Rocker arm {1..12} fulcrum bolt (stud nut on a 1980–84 head) | 1 | 5/16-18 (1985 and 1987 manuals); head size not published | 17–23 ft-lb | single | A | S228 S206 S201 S203 | Tighten with that cylinder at top dead centre on compression. See "Rocker arm type". |
| `eng.top.pushrod_cover.screw` | Pushrod cover screws and grommets | 6 | Not published | 25–35 in-lb | any | B | S206 S203 S201 S205 S110 S228 | Disputed: 25–35 in-lb is the 1986 chart and the 1987 manual; the 1980 manual prints 15–20 in-lb and Haynes 18–27. The count is read off the 1980 factory exploded view, which draws six holes in a row along the middle of the cover, one per cylinder; one forum excerpt also says six. Ford says to tighten the screws in sequence, but no source draws one. Sealer on one side of the gasket. The 1985 drawing shows the same six holes. |
| `eng.head.casting.bolt` | Cylinder head bolts | 14 | Not published | 50–55 ft-lb, then 60–65 ft-lb, then 70–85 ft-lb | sequence | A | S206 S203 S201 S111 S228 | Oil the threads. No retorque. The 1980 manual, Chilton and Haynes print 55, 65, 85. Chilton alone adds sealer on two right-side bolts; no factory text does. |
| `eng.manifold.fastener` | Manifold to head bolts and nuts | 13 | Ten bolts 3/8-16 × 1-1/4 in with washers; three nuts on studs (stud thread not published) | 22–32 ft-lb | sequence | B | S206 S201 S228 S205 S603 | Both manifolds come off together. The 13 positions are numbered on the factory drawing in every year read. Which of them are studs is not settled: the 1980 drawing marks three nuts (positions 1, 5 and 7); the 1985 manual's copy was read as marking studs at positions 5 and 7 only. The model draws three. Chilton numbers the same drawing in a different order (see the open items). 22–32 is the 1982-on figure; 1980–81 engines were 28–33, a year change that Haynes prints as such, and the 1985 manual still prints 28–33 for the exhaust manifold in one place. |
| `eng.manifold.exhaust.joint_nut` | Intake to exhaust manifold joint nuts and lock washers | TBD | On two bolts (Ford 374047-S) and one stud (Ford 381733-S) fitted into the intake manifold; threads not published | 28–32 ft-lb | any | B | S206 S201 S603 S205 | Disputed: 22–32 in the 1986 data, 28–33 in Chilton, 28–32 in Haynes; 28–32 satisfies all three. The text names two bolts and a stud but does not print the nut count, and the figure draws a single nut. Fitted finger tight before the manifolds go on the head and tightened last. Graphite grease on the joint. |
| `eng.front.damper.bolt` | Damper bolt and washer | 1 | 5/8-18 × 2 in (one 1987 list prints 1.75 in for the same part number) | 130–150 ft-lb | single | A | S206 S201 S203 | Disputed: every torque chart prints 130–150; the 1987 front-seal procedure alone prints 70–90. The damper needs a puller and an installer. |
| `eng.front.pulley.bolt` | Add-on crankshaft pulley to damper bolts | TBD | Not published | 35–50 ft-lb | any | A | S206 S201 S203 S228 S229 | Count not printed, and no drawing shows these bolts. The 1985 key calls the damper an assembly that "includes pulley" and the 1986 dealer sheet calls it "integral w/pulley", so the first belt groove is part of the damper. This row is for a second pulley bolted to its face, which the torque chart and the text ("install the pulley(s)") allow for. The model gives this truck one, for the power steering belt: confirm on the truck. |
| `eng.front.cover.bolt` | Front cover bolts | TBD | 5/16-18 × 7/8 in washer head | 12–18 ft-lb | any | A | S206 S201 S203 | Count not printed. The front oil pan screws also thread into the cover and are tightened first. Centre the cover on the crankshaft before tightening. |
| `eng.front.thrust_plate.bolt` | Camshaft thrust plate bolts and lock washers | 2 | 5/16-18 × 1 in (1985 and 1987 lists; the 1980 list prints 3/4 in) | 12–18 ft-lb | any | B | S228 S206 S203 S201 S205 | Disputed: 12–18 is the 1985, 1986 and 1987 charts and Haynes; the 1980 chart and the 1985 and 1987 procedure text print 9–12. The count is read off the 1985 manual's camshaft drawing and its photo of the gear, which show two screws, one behind each of the two openings in the camshaft gear; no text states it. Where the two sit round the camshaft is an estimate. |
| `eng.oil.pan.screw` | Oil pan screws | 25 | 5/16-18 × 5/8 in screw and washer | 10–12 ft-lb | sequence | A | S206 S201 S203 S603 S205 S228 | Disputed: 10–12 ft-lb is the 1986 chart, Chilton's 1985–86 row and the 120–144 in-lb callout on the drawing; the 1980 chart, the 1987 text and Haynes print 10–15. 10–12 satisfies both. Every source reuses one Ford drawing, so the count has a single origin. The 1985 drawing prints "25 places". |
| `eng.oil.pickup.screw` | Oil inlet tube to pump screws | 2 | 5/16-18 × 3/4 in, read from the 1980 drawing only (C); not printed as text | 10–15 ft-lb | any | A | S206 S201 S203 S603 | Disputed: 10–15 in the 1980, 1986 and 1987 factory charts; Chilton's text alone prints 5–7. The row uses the factory figure. New gasket. |
| `eng.oil.pickup.nut` | Oil inlet tube to main cap stud nut | 1 | Not published | 22–32 ft-lb | single | A | S206 S203 S205 S228 | On a stud that is part of a No. 5 main cap bolt (1985 drawing). |
| `eng.oil.pump.bolt` | Oil pump to block bolts | 2 | 5/16-18 × 1 in (1985 and 1987 lists) | 10–15 ft-lb | any | A | S206 S201 S203 S205 S603 S228 | Disputed: the 1986 chart prints 14–20 N·m beside 10–12 ft-lb, which do not match; 14–20 N·m is 10–15 ft-lb. Chilton prints 12–15. Prime the pump first. |
| `eng.rot.cyl_{1..6}.rod_cap.nut` | No. {1..6} connecting rod nuts | 2 | Not published | 40–45 ft-lb | any |B | S206 S201 S203 | Count from the drawings. Caps are numbered 1 to 6 from the front and stay with their rods. |
| `eng.rot.main_cap_{1..7}.bolt` | No. {1..7} main bearing cap bolts | 2 | Not published | 60–70 ft-lb | any | B | S206 S201 S203 | Count read from the factory drawings: each cap is drawn with two bolt holes, and no text states it. Tighten No. 5 last: pry the crankshaft forward and the cap rearward first. |
| `eng.rot.flywheel.bolt` | Flywheel bolts | 6 | Not published | 75–85 ft-lb | sequence | B | S206 S201 S203 S205 | Count from a Haynes figure. Pipe sealant with Teflon on the threads. The 1985 manual does not print the count. |
| `eng.rot.rear_plate.bolt` | Engine rear cover plate bolts | TBD | Not published | 12–17 ft-lb | any | B | S503 S505 | |

```seq
group: eng.head.casting.bolt
positions: 1 to 7 are the row on the manifold side, front to rear; 8 to 14 the row on the pushrod side, front to rear. Which row is on which side was read from the drawing, not from text.
tighten: 11, 4, 3, 12, 10, 5, 2, 13, 9, 6, 1, 14, 8, 7
steps: 50–55 ft-lb | 60–65 ft-lb | 70–85 ft-lb
```

```seq
group: eng.manifold.fastener
positions: seen from the right side of the engine. 1 to 7 are the upper row, rear to front; 8 to 13 the lower row, rear to front. Positions 1, 5 and 7 are the nuts. The un-numbered nut at the bottom centre belongs to the intake-to-exhaust joint.
tighten: 4, 2, 3, 1, 8, 9, 10, 11, 12, 13, 5, 6, 7
steps: 22–32 ft-lb
```

```seq
group: eng.oil.pan.screw
positions: 1 to 4 are the drawing's A, B, C and D (A and B at the rear corners, C and D the front-most screw on each rail). 5 to 13 are the rest of the left rail, rear to front; 14 to 22 the rest of the right rail, rear to front. 23 to 25 are X, Y and Z across the front arch at the timing cover. Positions were read from the drawing; which screw of each lettered pair is on the left is the model's choice (1 and 3 left, 2 and 4 right).
tighten: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25
steps: A to D first, driven by hand | All the others except X, Y and Z, together | X, Y and Z last | 10–12 ft-lb
```

```seq
group: eng.rot.flywheel.bolt
positions: numbered clockwise from the top bolt
tighten: 1, 4, 6, 3, 5, 2
steps: Across from each other, to 75–85 ft-lb
```

Threaded parts:

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `eng.oil.drain_plug` | Not published | 15–25 ft-lb | A | S206 S201 S203 | |
| `eng.oil.filter` | Not published | 1/2 turn after the oiled gasket touches | A | S206 S201 S203 S106 | On the left side of the block. |
| `eng.oil.filter_insert` | Not published | 20–30 ft-lb | A | S206 S201 S203 S205 | Disputed: 15–35 ft-lb in the 1986 chart and the 1987 manual, 20–30 in the 1980 manual; 20–30 satisfies both. The filter screws onto it. |

Ford's general table for engine threads with no listed figure, oiled (S201 S203): 1/4-20 6–9 ft-lb; 5/16-18 12–18; 5/16-24 14–20; 3/8-16 22–32; 3/8-24 27–38; 7/16-20 40–60; 9/16-18 85–120. The two years differ at 7/16-14 (45–57 in 1980, 40–55 in 1987) and 1/2-13 (55–60 in 1980, 55–80 in 1987).

### Procedures

**Valve cover** (S201; torque S206): air cleaner off; accelerator cable and bracket aside; pull the PCV valve out of the cover; remove the bolts. Fit the new gasket with its tabs in the cover notches.

**Rocker arms and pushrods** (S206 S201): valve cover off; remove each fulcrum bolt (or stud nut), fulcrum and rocker; lift the pushrods out in order and keep them in order.

**Tappets** (S201 S203): valve cover off; distributor cap and wires off as an assembly; coil aside; remove the pushrod cover from the left side of the block; swing the rockers aside and remove the pushrods; lift the tappets out with a magnet and keep them in order.

**Cylinder head** (S206):

1. Drain the cooling system.
2. Remove the PCV valve from the valve cover and disconnect the vent hose at the intake manifold. Remove the radiator (the 1986 text; the 1980 text removes the air cleaner at this point and does not list the radiator).
3. Disconnect the carburetor fuel inlet line and the distributor vacuum line, label the other vacuum lines, remove the accelerator cable return spring and disconnect the cable at the carburetor. Disconnect the upper radiator hose and heater hose at the water outlet.
4. Disconnect the exhaust pipe from the manifold and discard its gasket.
5. Move the coil aside. Remove the valve cover, loosen the rockers and swing them aside, and remove the pushrods in order.
6. Disconnect the spark plug wires.
7. Remove the 14 head bolts. Fit lifting eyes in the two 5/16-18 holes and lift the head with both manifolds attached. Do not pry between head and block.

Install over the block dowel pins with a new gasket, oil the bolt threads and tighten in sequence in three steps. Haynes removes the manifolds first instead (S205).

**Manifolds** (S206 S201): air cleaner off; cable, fuel line and vacuum lines off the carburetor; exhaust pipe off; brake booster vacuum line off; remove the ten bolts and three nuts and lift both manifolds off together. Install with a new intake gasket and graphite grease on the mating faces; tighten in sequence; then tighten the joint nuts.

**Timing cover** (S201 S206):

1. Drain the cooling system; remove the radiator and its fan shroud or guard.
2. Loosen the alternator arm; remove the belts, fan and pulleys.
3. Remove the damper bolt and washer and pull the damper.
4. Remove the front oil pan screws and the cover bolts; remove the cover.

Install with a new crankshaft seal and gasket and a new piece of pan front seal; centre the cover; tighten the pan screws first, then the cover bolts.

**Timing gears** (S201): check backlash and end play first; turn the crankshaft until the marks align; pull the camshaft gear with a puller and press it back with the installer. **Never turn the crankshaft or camshaft with the gears off.**

**Oil pan, engine in the truck** (S206 S201):

1. Drain the cooling system and the oil; remove the radiator.
2. Raise the truck; remove the starter.
3. Remove the nut and washer from each front mount insulator stud.
4. Raise the front of the engine, put 1 in wood blocks between the insulators and the brackets, and lower the engine onto them.
5. Remove the 25 pan screws and lower the pan onto the crossmember.
6. Remove the two inlet tube screws, leave the tube in the pan and take the pan out. The crankshaft may need turning for the counterweights to clear.

No source gives an extra step for a 4x4; whether the front axle gets in the way on this truck was not found.

**Oil pump** (S206): pan off; remove the two pump bolts and the inlet tube nut. Fill the pump with oil and turn its shaft before fitting.

**Pistons and rods** (S201): head and pan off; remove the ridge at the top of the bore; check the caps are marked; remove the two nuts and the cap; push the piston out through the top. Install with the notch in the piston crown to the front.

**Crankshaft** (S201, engine on a stand): damper, timing cover, flywheel, rear cover plate, pan and pump off; rod caps off and pistons pushed up; pull the crankshaft gear; remove the seven main caps and lift the crankshaft out.

**Camshaft** (S206 S201): radiator, tappets, timing cover, fuel pump and distributor out; align the timing marks; remove the thrust plate bolts through the gear and draw the camshaft out forward with its gear and thrust plate.

## Engine accessories and mounts

No 1981–86 factory shop manual text could be read for this section. Torque values come from the Ford 4.9L torque table as filed for the 1986 F-150 4WD (identical to the 1987 factory print), the 1980 factory manual, and Ford Master Parts Catalog scans marked 1980/86. **No source prints a wrench size for any of these fasteners.**

Belt-driven accessories on this truck: water pump and fan, alternator, power steering pump. There is no A/C compressor and no air pump.

### Specifications

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Water pump, 1985–86 4.9L | Ford E5TZ 8501-B (Motorcraft PW-207) | A | S207 |
| Fan clutch, 1983–86 300 without A/C | Ford E3TZ 8A616-U | A | S208 |
| Fan, 1984–86 300 | Ford E3TZ 8600-G. Five steel blades, 18.5 in diameter (1986 dealer sheet; the catalog row reads 5, 18-1/2, 2-3/8) | A | S229 S208 |
| Thermostat | 192 °F | B | S209 |
| Alternator type | Not settled. The parts catalog and the 1986 service data point to an external-regulator unit; the 1986 wiring manual and the hosting site's summary of a Ford bulletin (the bulletin itself could not be read) describe an integral-regulator unit from 1986. The catalog also lists an integral regulator from 1985 on and an integral-regulator alternator for these trucks with no year given, and the 1986 wiring manual's location figures still show a regulator on the right fender apron. Look at the truck: an external-regulator alternator has a separate regulator on the right fender apron. | U | S210 S206 S402 |
| Alternator rating | 40 A standard, 60 A optional | B | S210 |
| Alternator belt, 40/60 A, no A/C | 15/32 in × 43 in (Ford E4PZ 8620-K) | A | S218 |
| Power steering pump | Ford C-II | B | S202 S211 |
| Power steering belt, 4WD, no A/C | 1/2 in × 46 in (Ford C9PZ 8620-CB) | A | S218 |
| Power steering pulley | Pressed on, flush with the shaft end (+0.010 in), pull-off groove facing forward | B | S202 |
| Belt tension, 15/32 in and 1/2 in belts | New 120–160 lb; used 90–120 lb; minimum 75 lb | B | S201 |
| Starter | Ford E4TZ 11002-A (catalog); 4 in diameter (1986 service data); bolts to the flywheel housing (1980 manual) | B | S212 S206 S201 |
| Fuel pump | Carter, permanently sealed, on the lower left centre of the block. 5.0–7.0 psi; 1 pint in 20 seconds; eccentric lift 0.290–0.310 in | B | S201 |
| Engine oil | 5.0 qt, plus 1 qt with filter | A | S206 S201 |
| Engine weight | Not found in any manual | U | — |

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.fan_diameter` | Cooling fan diameter | 18.5 in | A | S229 S208 |

### Part tree

```parttree
eng
  eng.cool | Water pump, fan and thermostat | -
    eng.cool.fan | Cooling fan | steel_stamped
    eng.cool.fan_clutch | Fan clutch | aluminum_cast | unit threaded
    eng.cool.pulley | Water pump pulley | steel_stamped
    eng.cool.water_pump | Water pump | cast_iron | unit
    eng.cool.water_pump_gasket | Water pump gasket | gasket_paper | gasket
    eng.cool.thermostat_housing | Water outlet housing | cast_iron
    eng.cool.thermostat | Thermostat, 192 °F | brass
    eng.cool.thermostat_gasket | Water outlet gasket | gasket_paper | gasket
  eng.alt | Alternator and brackets | -
    eng.alt.alternator | Alternator | aluminum_cast | unit
    eng.alt.arm | Adjusting arm | steel_stamped
    eng.alt.bracket | Mounting bracket | steel_stamped
    eng.alt.belt | Alternator belt (the belt chart prints 2 in its quantity column; whether that means two belts is not confirmed) | rubber_black
  eng.ps | Power steering pump and brackets | -
    eng.ps.pump | Power steering pump, Ford C-II | paint_chassis_black | unit
    eng.ps.pulley | Pump pulley | steel_stamped
    eng.ps.adjust_bracket | Pump adjustment bracket | steel_stamped
    eng.ps.support_front | Support bracket, front | steel_stamped
    eng.ps.support_rear | Support bracket, rear | steel_stamped
    eng.ps.belt | Power steering belt | rubber_black
  eng.starter | Starter motor | steel_machined | unit
  eng.fuel_pump | Mechanical fuel pump | aluminum_cast | unit
  eng.fuel_pump_gasket | Fuel pump gasket | gasket_paper | gasket
  eng.mount_{lh,rh} | {Left,Right} front mount insulator | rubber_black
  eng.throttle_bracket | Accelerator cable bracket | steel_stamped
```

### Fasteners

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `eng.cool.water_pump.bolt` | Water pump to block bolts | 4 | 5/16-18 × 7/8 in hex head | 12–18 ft-lb | any | A | S207 S206 S201 | Sealer on the threads and on both sides of a new gasket. |
| `eng.cool.pulley.bolt` | Water pump pulley to hub bolts | 4 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S228 | Count read off the 1985 manual's fan drawing for the F-series, which shows four bolt heads on the pulley hub round the pump shaft. No text states it, and no torque is printed for them. |
| `eng.cool.fan.bolt` | Fan to fan clutch screws | TBD | Screw and washer assembly (Ford 57632-S2); the parts catalog lists 5/16-18 × 5/8 in | 12–18 ft-lb | any | B | S228 S201 S208 | Count not printed: the 1985 drawing shows one screw, and the holes in the fan hub cannot be counted. Chilton says 4, for other engines. |
| `eng.cool.thermostat_housing.bolt` | Water outlet housing bolts | 2 | 5/16-18 × 7/8 in washer head (1985 key; the 1980 and 1981 keys print 1 in) | 12–15 ft-lb | any | B | S228 S201 S206 | Disputed: 12–18 in the engine torque chart, 12–15 in the 1980 cooling table. 12–15 satisfies both. Count from the 1980 and 1985 exploded views, which draw two. |
| `eng.alt.bracket.bolt` | Alternator bracket to block bolts | TBD | 3/8-16 × 1-3/4 in; a 3/8-16 × 2-1/2 in hex bolt is also listed for the bracket | 30–45 ft-lb | any | A | S210 S206 | Catalog quantity is "as required"; its illustration shows two callouts. |
| `eng.alt.arm.block_bolt` | Adjusting arm to block bolt | TBD | Not identified: the catalog lists 3/8-16 × 1 in and 5/16-18 × 1-5/8 in locking for the arm without saying which end | 19–27 ft-lb | any | B | S206 S210 S204 | Count not printed; the factory torque table's row title is singular. Chilton's water pump procedure has the arm anchored at the water pump, not the block: check the truck. |
| `eng.alt.arm.alternator_bolt` | Adjusting arm to alternator bolt | TBD | Not identified (see the row above) | 24–40 ft-lb | any | B | S206 S210 | Count not printed; the factory torque table's row title is singular. |
| `eng.alt.alternator.pivot_bolt` | Alternator pivot bolt | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | No pivot-bolt row in the factory table. |
| `eng.ps.pump.bolt` | Pump to adjustment bracket bolts | TBD | Not published | 30–45 ft-lb | any | B | S202 S211 | 1980 factory table. |
| `eng.ps.adjust_bracket.bolt` | Adjustment bracket to support bracket bolts (pivot and adjusting) | TBD | Not published | 30–45 ft-lb | any | B | S202 | 1980 factory table. |
| `eng.ps.support_bolt` | Support bracket to water pump housing bolts | TBD | Not published | 12–17 ft-lb | any | B | S202 | 1980 factory table. No source says which of the two support brackets these hold, so the group hangs on the pump assembly. |
| `eng.ps.long_bolt` | Long bolt through the support bracket | TBD | Not published | 25–40 ft-lb | any | B | S202 | 1980 factory figure, which draws a spacer and an A/C bracket with it; whether a truck without A/C has this bolt is not confirmed. |
| `eng.starter.bolt` | Starter mounting bolts | TBD | Not published | 15–20 ft-lb | any | B | S201 S204 | 1980 factory text. Chilton: 12–15 with three bolts, 15–20 with two. Snug all bolts with the starter held square before tightening. |
| `eng.fuel_pump.screw` | Fuel pump screws | TBD | 5/16-18 × 1-1/4 in screw and washer | 12–18 ft-lb | any | A | S206 S201 S228 | Disputed: 12–18 is the engine torque table in 1980 and 1986; the 1980 fuel section prints 19–27. The screw size is from the 1980 manual only. Tighten alternately. Sealer on threads and gasket. The 1985 key prints the same screw and its drawing shows a two-ear pump flange, but no count is printed. |
| `eng.mount_{lh,rh}.block_bolt` | {Left,Right} insulator to block bolts | TBD | Not published | 60–80 ft-lb | any | B | S206 S201 S228 | Disputed: 60–80 on a low-resolution figure marked 1981–87, 50–70 in the 1980 manual. The row uses the figure that covers 1986. The 1985 drawing shows two bolts at one insulator and one, with no callout, at the other, which does not settle the count. |
| `eng.mount_{lh,rh}.stud_nut` | {Left,Right} insulator stud nut to support bracket | 1 | Not published | 54–74 ft-lb | single | B | S203 S206 S201 | 1987 factory text; one per side per the 1980 text. Chilton says 70. |
| `eng.throttle_bracket.screw` | Accelerator cable bracket screws | TBD | Not published | 10–14 ft-lb | any | B | S201 S228 | 1980 figure. The cable-to-bracket screw is 4–8 ft-lb. The 1985 text has the bracket on the cylinder head. |

Threaded fittings from the same factory table (S206 S203): fuel line nuts 15–18 ft-lb; fuel filter to carburetor 80–100 in-lb; intake manifold vacuum fittings 6–10 ft-lb; pipe plugs 1/8-27 5–8 ft-lb, 1/4-18 12–18 ft-lb, 3/8-18 22–33 ft-lb, 1/2-14 25–35 ft-lb.

Threaded parts:

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `eng.cool.fan_clutch` | Left-hand thread on the water pump shaft; size not published | 15–25 ft-lb | B | S228 S203 | The 1985 F-series drawing shows the clutch on one central nut marked "left hand thread", with no screws. The 1987 manual and the 1985 van drawing show a flange held by four screws instead, so look before putting a wrench on it. |

### Where things sit

| Component | Position | Conf | Src |
| --- | --- | --- | --- |
| Fuel pump | Lower left centre of the block | B | S201 |
| Oil filter | Left side of the block (read from the 1980 exploded view) | C | S201 |
| Distributor and coil | Left side of the engine (read from the wiring manuals' engine views). The conversion may have moved the coil. | C | S401 S407 |
| Thermostat housing | Front of the cylinder head (read from the 1980 exploded view and the 1986 figure) | C | S201 S206 |
| Alternator | Right (manifold) side, low at the front (read from figures) | C | S407 S414 |
| Power steering pump | Front of the engine above the steering gear; the support bracket bolts to the water pump housing | C | S202 S211 |
| Starter | Rear lower right side of the engine (wiring manual text); on the flywheel housing (1980 manual) | A | S402 S407 S201 |
| PCV valve | In a grommet in the rocker cover, with a hose to the intake manifold. Whether it sits toward the front or the rear of the cover differs between the 1980 photo and the 1986 figure. The model follows the 1986 figure: PCV valve toward the rear, oil filler cap toward the front. | B | S201 S206 |

### Air injection delete

The factory 4.9L fed air through an external air manifold whose tubes thread into the cylinder head, one per coupling nut (S204 S206). With the pump and manifold removed, those threaded holes are what has to be plugged. **No manual gives the thread or plug size, and forum claims disagree** (5/8-11, 14 mm, 1/2-20 and 3/8 pipe are all quoted), so the plugs on this truck have to be measured before they are modelled. The leftover pump bracket bolts on the block, if still fitted, are 22–32 ft-lb (bracket to block) and 30–35 ft-lb (pivot) in the factory table (S206).

### Procedures

**Water pump** (S201, S206 agrees in outline):

1. Drain the cooling system.
2. Loosen the alternator adjusting arm bolt and remove the belt.
3. Remove the fan, fan clutch and pulley.
4. Disconnect the heater hose, lower radiator hose and the supply line at the pump.
5. Remove the four bolts and the pump.
6. Install with a new gasket, sealer on both sides and on the bolt threads; 12–18 ft-lb.

**Fuel pump** (S201):

1. Disconnect the inlet and outlet lines.
2. Remove the screws, pump and gasket.
3. Turn the engine until the eccentric is on its low side. Hold the pump against the pad with its arm on the eccentric, start the screws and tighten alternately.

**Starter** (S201): disconnect the battery ground, raise the truck, disconnect the cable at the starter, remove the mounting bolts.

**Power steering pump** (S202):

1. Disconnect the return hose at the reservoir and drain.
2. Remove the pressure hose with a tube-nut wrench.
3. Remove the adjustment bracket bolts, slip the belt off and lift the pump out on its adjustment bracket.
4. Pull the pulley with a puller before unbolting the bracket from the pump. Do not pry against the reservoir when tensioning the belt.

**Engine removal, engine only** (S201; the 1987 factory text follows the same order, S203):

1. Drain the coolant and the oil. Remove the hood and the air cleaner.
2. Disconnect the battery ground cable, the heater hoses at the water pump and outlet housing, and the flexible fuel line at the pump.
3. Remove the radiator.
4. Remove the fan, fan clutch, water pump pulley and belt.
5. Disconnect the accelerator cable at the carburetor and the brake booster vacuum line at the intake manifold.
6. Disconnect the exhaust inlet pipe at the manifold, the body ground strap and the battery ground cable at the engine.
7. Disconnect the harness at the coil, the temperature sender and the oil pressure sender.
8. Unbolt the alternator and the power steering pump and tie them aside with wires and hoses attached.
9. Raise the truck. Remove the starter, the engine rear plate upper right bolt and the flywheel housing lower bolts.
10. Remove the insulator stud nut at each front mount.
11. Lower the truck. Support the transmission. Remove the remaining flywheel housing bolts.
12. Sling the engine, raise it slightly, pull it forward off the transmission and lift it out.

Installation reverses this. The block dowels must enter the flywheel housing; if the input shaft hangs up in the clutch disc, turn the crankshaft slowly with the transmission in gear.

## Carter YFA carburetor, mounting stack and air cleaner

This truck carries a 1981 Carter YFA 1-barrel, non-feedback. The factory 1986 under-8500-GVW carburetor was a feedback YFA with a feedback solenoid, throttle position sensor and idle speed control motor; **none of those three parts exist on this carburetor and none are modelled.**

### Identification and settings

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Family | Carter YFA 1-V, used on the 4.9L (300 CID) six | A | S301 |
| 1981 F-150 4WD, manual transmission, without A/C | Ford service part E1TZ 9510-D, Motorcraft CA-2698, tag E1TE-DA | A | S306 |
| Other 1981 300 truck tags | E1TE-ANA (with A/C), E1TE-TA and E1TE-EA (F-100), E1TE-VA (automatic), E1TE-GA and E1TE-AZA (California) | A | S306 |
| Dry float level | 0.780 in | A | S303 |
| Float drop | 1-19/32 in | A | S303 |
| Fast idle cam | 0.140 in | A | S303 |
| Choke pulldown | 0.300 in (0.230 in on E1TE-ARA and -UA; 0.320 in California) | A | S303 |
| Automatic choke setting | Index for a 49-state manual-transmission carburetor; 2 Rich for the automatic and California rows | A | S303 |
| Dashpot clearance | 0.070 in (0.120 in on E1TE-EA and -TA) | A | S303 |
| Unloader | 0.280 in | A | S303 |
| Metering rod | Bottom the rod, then one full turn clockwise on the adjusting screw (lifts the rod 0.025 in) | A | S301 |
| Bowl vent rod travel | 0.100–0.150 in | A | S301 S303 |
| Throttle bore, venturi | Not published in any factory or Carter source read. Forum figures only: 1-11/16 in bore, about 1.3 in venturi | C | S320 |

The carburetor tag on this truck's carb says which 1981 variant it is; the settings above that differ by tag depend on it.

### Construction

Three stacked castings (S301):

1. **Air horn** (also the bowl cover). Carries the choke plate and shaft, the automatic choke housing and cap on its side, the fuel inlet fitting, the inlet needle and seat, and the float, which hangs from its underside and comes off with it. The air cleaner stud bracket sits on top.
2. **Main body.** Float bowl, metering rod and main jet, low-speed jet, accelerator pump check ball and weight, pump discharge tube, and the pump diaphragm housing on the bowl floor.
3. **Throttle body** (aluminum flange). Throttle plate, shaft and lever with its torsion return spring, curb and fast idle screws, idle mixture screw, fast idle cam and its link up to the choke lever.

Details that matter for the model:

- The accelerator pump is a **diaphragm** in a housing on the bowl floor, not a plunger in a well. Its vertical shaft also lifts the metering rod, and it is driven from the throttle shaft by an external arm and connector link (S301 S304).
- **Choke, 1981:** hot-air automatic choke with electric assist. A clean-air tube runs from the air horn to a heat chamber on the exhaust manifold and a heated-air tube returns to the choke housing. The cap has one wire, fed from the alternator stator terminal (S305).
- **Choke pulldown:** external vacuum diaphragm on a bracket on the air horn, linked to the choke shaft lever, with a 5/32 in hose to the throttle body (S301 S302).
- **Throttle positioner:** an anti-stall dashpot and/or throttle solenoid on a bracket held by the two long air horn screws (S302 S303).
- **Mounting stack**, top to bottom: carburetor, gasket, spacer, gasket, intake manifold pad with two studs. On a stock engine the spacer is the EGR spacer, with the EGR valve bolted to its side (S301 S307). Whether this truck still has the EGR valve is not known; see "Emission-control hardware".
- **Hoses and wires at the carburetor** (the factory removal list covers every YFA version; a 1981 carb has a subset): distributor vacuum, venturi vacuum, purge port, EGR vacuum, choke heat tube, choke clean-air tube, bowl vent hose, fuel line with in-line filter, electric choke wire, throttle solenoid wire (S301).

```parttree
eng
  eng.carb | Carter YFA carburetor, 1981 non-feedback | - | asset:carter_yfa_1bbl
    eng.carb.air_horn | Air horn (bowl cover) | aluminum_cast
    eng.carb.air_horn_gasket | Air horn gasket | gasket_paper | gasket
    eng.carb.air_cleaner_bracket | Air cleaner stud bracket | steel_stamped
    eng.carb.inlet_fitting | Fuel inlet fitting | brass
    eng.carb.needle_seat | Inlet needle and seat | brass
    eng.carb.float | Float and lever | brass
    eng.carb.float_pin | Float pin | steel_machined
    eng.carb.choke_plate | Choke plate | brass
    eng.carb.choke_shaft | Choke shaft and lever | steel_machined
    eng.carb.choke_housing | Choke thermostat housing | aluminum_cast
    eng.carb.choke_cap | Choke cap with electric assist | plastic_black
    eng.carb.pulldown | Choke pulldown diaphragm and bracket | zinc_dichromate | unit
    eng.carb.main_body | Main body and float bowl | aluminum_cast
    eng.carb.flange_gasket | Body flange gasket | gasket_paper | gasket
    eng.carb.pump_housing | Pump diaphragm housing | aluminum_cast
    eng.carb.pump_diaphragm | Accelerator pump diaphragm, shaft and springs | rubber_black
    eng.carb.pump_link | Pump lifter link and connector link | steel_machined
    eng.carb.metering_rod | Metering rod and arm | brass
    eng.carb.main_jet | Main metering jet | brass
    eng.carb.low_speed_jet | Low-speed jet | brass
    eng.carb.discharge_tube | Pump discharge tube, check ball and weight | brass
    eng.carb.throttle_body | Throttle body (flange) | aluminum_cast
    eng.carb.throttle_plate | Throttle plate | brass
    eng.carb.throttle_shaft | Throttle shaft, lever and return spring | steel_machined
    eng.carb.fast_idle_cam | Fast idle cam | steel_stamped
    eng.carb.fast_idle_link | Fast idle cam link | steel_machined
    eng.carb.mixture_screw | Idle mixture screw, 10-32, and spring | brass
    eng.carb.dashpot | Dashpot / throttle solenoid and bracket | zinc_plated | unit
  eng.carb_stack | Carburetor mounting stack | - | asset:carter_yfa_1bbl
    eng.carb_stack.upper_gasket | Carburetor-to-spacer gasket | gasket_paper | gasket
    eng.carb_stack.spacer | Carburetor spacer (Ford's EGR spacer; on a stock truck, confirm on this one) | aluminum_cast
    eng.carb_stack.lower_gasket | Spacer-to-manifold gasket | gasket_paper | gasket
  eng.air_cleaner | Air cleaner | -
    eng.air_cleaner.cover | Cover | paint_chassis_black
    eng.air_cleaner.element | Filter element | gasket_paper
    eng.air_cleaner.tray | Tray (base) | paint_chassis_black
    eng.air_cleaner.seal | Tray-to-carburetor gasket | rubber_black | gasket
    eng.air_cleaner.snorkel | Snorkel (the vacuum motor on it belongs to the heated-air system and is not modelled until confirmed) | paint_chassis_black
    eng.air_cleaner.brace | Brace to engine | steel_stamped
    eng.air_cleaner.breather | Crankcase breather filter | plastic_black
    eng.air_cleaner.inlet_hose | Crankcase inlet hose, oil filler cap to air cleaner | rubber_black | hose
```

### Fasteners

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `eng.carb.mount_nut` | Carburetor-to-manifold nuts, on studs | 2 | 3/8-24 hexagon jam nut (1980 and 1985 exploded-view keys); wrench size not published | 13–14 ft-lb | any | B | S301 S307 S206 S201 S228 | Disputed: 13–14 in the carburetor section, 12–15 in the engine torque table. 13–14 satisfies both. The torque is factory (A); the count is read from the factory parts drawing (two-ear flange). Snug both, then tighten alternately. The studs into the manifold are 5–10 ft-lb. |
| `eng.carb.air_horn.screw` | Air horn screws with lockwashers | TBD | 10-32 × 5/8 in short; 10-32 × 1-1/2 in long (2, also hold the dashpot bracket) | 27–37 in-lb | any | A | S301 S302 S303 | Count is 6 in the kit-maker sheet and 7 in the Walker non-feedback list. Count them on the carburetor. |
| `eng.carb.throttle_body.screw` | Main body to throttle body screws | 4 | Thread not published | 50–55 in-lb, evenly | any | B | S301 S302 S303 S304 | The torque is Ford's; the count is from the two rebuild-kit parts lists. An enthusiast rebuilder's notes describe them as prevailing-torque screws that are known to loosen (C). |
| `eng.carb.pump_housing.screw` | Pump diaphragm housing screws with lockwashers | 4 | 8-32 × 5/8 in | 6–11 in-lb | any | A | S301 S302 | Press the diaphragm shaft down while tightening. |
| `eng.carb.pulldown.screw` | Choke pulldown bracket screws | 2 | 8-32 × 5/16 in | 32–36 in-lb | any | A | S301 S302 | |
| `eng.carb.choke_cap.screw` | Choke cap retainer screws | TBD | 8-32 × 5/16 in | 17–20 in-lb | any | A | S301 S302 S303 | Three screws in the two rebuild-kit parts lists; Ford's text and one kit sheet's 1981 figure show 2 rivets and 1 screw. A rebuilt carburetor may have either: count on the carburetor. |
| `eng.carb.fast_idle_cam.screw` | Fast idle cam shoulder screw | 1 | 12-28 shoulder screw | 50–55 in-lb | single | A | S301 S302 | |
| `eng.carb.choke_plate.screw` | Choke plate screws | TBD | Not published | 9 in-lb | any | A | S301 | Disputed: the same Ford section prints 9–11 in one place and 4–9 in its assembly text. 9 satisfies both. Use new screws. |
| `eng.carb.throttle_plate.screw` | Throttle plate screws | TBD | 3-48 × 1/4 in | 4–5 in-lb | any | A | S301 S302 | Stake new screws. |
| `eng.carb.dashpot.nut` | Dashpot / solenoid locknut | 1 | Not published | 60–70 in-lb | single | A | S301 | |
| `eng.air_cleaner.cover.nut` | Air cleaner cover fastener | 1 | Wing nut on the round 1982–86 cover; one long bolt on the 1980–86 teardrop cover | No published torque | single | A | S308 | Which housing this truck has decides the fastener. |

Threaded parts that carry a torque figure but are not fastener groups:

| Part | Torque | Conf | Src |
| --- | --- | --- | --- |
| Main metering jet | 20–22 in-lb (Ford). The kit-maker sheet says 30 in-lb with Loctite 262. | A | S301 S303 |

### Procedures

**Carburetor off the engine** (S301):

1. Remove the air cleaner.
2. Disconnect the throttle cable from the throttle lever, then the vacuum lines, the in-line fuel filter and the choke heat tube at the carburetor.
3. Disconnect the electric choke wire and the throttle solenoid wire.
4. Disconnect the choke clean-air line and the bowl vent hose from the air horn.
5. Remove the two mounting nuts. Lift off the carburetor, then the gasket, spacer and lower gasket. Keep the carburetor level so the bowl contents can be inspected.

Installation: spacer between two new gaskets; snug both nuts, then tighten alternately to 13–14 ft-lb.

**Teardown order** (S301, non-feedback path):

1. Choke cap retainer, cap, gasket and index plate. Fast idle cam link.
2. Dashpot or solenoid and its bracket.
3. Choke pulldown diaphragm (2 screws) and its link.
4. Air horn screws, air horn and gasket.
5. Air horn inverted: float pin, float and lever, then needle, seat and gasket.
6. Air cleaner bracket, choke plate screws, choke plate, and the choke link lever with its screw. One rebuild-kit sheet advises against removing the choke shaft unless it is corroded.
7. Main body inverted: catch the pump check ball and weight.
8. Throttle shaft arm (3/32 in Allen set screw) and pump connector link.
9. Fast idle cam and shoulder screw.
10. Pump housing screws and discharge tube; lift out the diaphragm, lifter link and metering rod together.
11. Main jet and low-speed jet.
12. Body flange screws; separate the throttle body and remove the flange gasket.
13. Throttle plate screws, throttle shaft and lever.
14. Idle mixture screw, counting the turns to a light seat first.

Do not immerse the air horn in solvent (S301).

## Emission-control hardware

The brief for this truck says the air pump is gone and its ports are plugged, and asks that no smog equipment be invented. A stock 1986 4.9L carried more emission hardware than the air pump. **None of the items in this table is in the part tree. Each is modelled only once it is confirmed to be on the truck.** (The air pump itself is drawn, but only as what the app shows with the pump-delete switch turned off: see "Factory equipment the build replaces".)

| Item | What a stock truck has | Conf | Src |
| --- | --- | --- | --- |
| EGR valve | Bolted to the side of the carburetor spacer on its own flange with a gasket; 12–18 ft-lb | A | S307 S206 |
| Thermostatic air cleaner | Vacuum motor on the snorkel, flexible hot-air tube down to a sheet-metal shroud on the exhaust manifold (shroud held by 2 nuts) | A | S308 |
| Charcoal canister | Drawn at the front of the truck on the 1980–84 fuel system drawing, fed by one vapor line from a tee joining both tank vapor valves; no text gives its location and nothing covers 1985–86 routing. Purge and bowl vent hoses at the carburetor. | C | S315 S301 |
| Catalytic converter | Between the inlet pipe and the muffler, with shields and its own hanger | A | S214 |
| Air pump brackets | Bracket on the block, pivot bolt and adjusting arm, if they were left in place | A | S206 |
| Air manifold ports in the head | Threaded holes, one per air manifold tube; now plugged. Plug thread not found in any manual. | B | S204 S206 |

## Factory equipment the build replaces

What the 4.9L under 8500 lb GVW carried from the factory in 1986, which this truck no longer has: TFI-IV ignition, the feedback carburetor's controls and the Thermactor air pump. The app shows these parts only when the matching switch in My Garage is turned off. Ford prints no positions; those below are read off drawings (conf. C), so **every position, size and hose route in this model is an estimate**. Not drawn because it was not found: the air manifold on the head (tube count and ports), the pump's heat shield (size), the crankshaft groove that drives the pump, and how the coil is mounted.

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| TFI distributor | Hall-effect stator, rotary vane cup; no vacuum advance | B | S206 S231 |
| TFI module | Flat on the outside of the bowl, outboard side, plug to the rear; two screws; silicone grease about 1/32 in thick on its base | B | S206 S426 |
| TFI base timing | 10 degrees BTDC with the SPOUT connector unplugged (the decal is torn beside the number) | A | S231 |
| TFI plug gap | 0.042–0.046 in | A | S231 |
| TFI coil | Primary 0.3–1.0 ohm, secondary 8,000–11,500 ohm | B | S206 |
| TFI harness check | Terminals 3 and 4 at 90 percent of battery voltage or more: 3 in RUN and START, 4 in START | B | S206 |
| Thermactor | One pump, one combined air valve with two diaphragms, two check valves | A | S230 S231 |
| Thermactor belt | 1/2 in x 38-1/8 in | A | S210 |
| Feedback carburetor | Mixture solenoid on the air horn, throttle position sensor on the lower body, idle speed motor on the throttle lever | A | S301 S426 |
| Idle motor wires | Ford's wiring manual and its own pinpoint test disagree on which pair drives the motor | U | — |

### Wiring

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.tfi.w20` | Factory ignition | Splice S305 (hot in RUN and START) | TFI module terminal 3 | W/LB | 20 | Module run power | A | S401 |
| `elec.tfi.w20_coil` | Factory ignition | Splice S305 | Coil BATT terminal | W/LB | 20 | Coil feed, full battery voltage | A | S401 |
| `elec.tfi.w32` | Factory ignition | Connector C321 | TFI module terminal 4 | R/LB | 32 | Start signal | A | S401 |
| `elec.tfi.w11` | Factory ignition | TFI module terminal 2 | Coil TACH terminal, via splice S256 | DG/Y | 11 | Coil primary switching | A | S401 S426 |
| `elec.tfi.w57` | Factory ignition | TFI module terminal 1 | Engine computer pin 16 | BK | 57 | Ignition ground | A | S401 S426 |
| `elec.tfi.w324` | Factory ignition | Engine computer pin 36, via connector C170 | TFI module terminal 5 | Y/LG | 324 | SPOUT: the computer's spark signal | A | S426 |
| `elec.tfi.w349` | Factory ignition | TFI module terminal 6 | Engine computer pin 56 | DB | 349 | PIP: the distributor's signal to the computer | A | S426 |
| `elec.fbc.w361` | Feedback carburetor | EEC power relay, via splice S271 | Mixture solenoid | R | 361 | Solenoid feed | A | S426 |
| `elec.fbc.w97` | Feedback carburetor | Mixture solenoid | Engine computer pin 58 | T/LG | 97 | Solenoid control | A | S426 |
| `elec.fbc.w351` | Feedback carburetor | Engine computer pin 26, via splice S277 | Throttle position sensor | O/W | 351 | Sensor reference | A | S426 |
| `elec.fbc.w355` | Feedback carburetor | Throttle position sensor | Engine computer pin 47 | DG/LG | 355 | Sensor signal | A | S426 |
| `elec.fbc.w359` | Feedback carburetor | Throttle position sensor and idle motor | Engine computer pin 46, via splice S276 | BK/W | 359 | Sensor return | A | S426 |
| `elec.fbc.w95` | Feedback carburetor | Idle motor | Engine computer pin 41 | T/R | 95 | Idle motor (functions disputed) | A | S426 |
| `elec.fbc.w96` | Feedback carburetor | Idle motor | Engine computer pin 21 | T/O | 96 | Idle motor (functions disputed) | A | S426 |
| `elec.fbc.w98` | Feedback carburetor | Idle motor | Engine computer pin 28 | T/LB | 98 | Idle motor (functions disputed) | A | S426 |

### Part tree

```parttree
eng
  eng.tfi | Factory TFI-IV ignition | - | asset:ford_1986_stock_options
    eng.tfi.module_plug | TFI module connector | plastic_black | connector
    eng.tfi.module | TFI-IV ignition module | plastic_black | unit
    eng.tfi.stator | Stator (Hall-effect pickup) | plastic_black
    eng.tfi.distributor | TFI distributor | aluminum_cast
    eng.tfi.spout | SPOUT connector C170 | plastic_black | connector
    eng.tfi.coil_plug | Coil connector | plastic_black | connector
    eng.tfi.coil | Ignition coil, TFI | plastic_black | unit
    eng.tfi.coil_bracket | Coil bracket | steel_stamped
    eng.tfi.w20 | Module run power wire (circuit 20) | rubber_black | wire wire:elec.tfi.w20
    eng.tfi.w20_coil | Coil feed wire (circuit 20) | rubber_black | wire wire:elec.tfi.w20_coil
    eng.tfi.w32 | Module start wire (circuit 32) | rubber_black | wire wire:elec.tfi.w32
    eng.tfi.w11 | Coil switching wire (circuit 11) | rubber_black | wire wire:elec.tfi.w11
    eng.tfi.w57 | Ignition ground wire (circuit 57) | rubber_black | wire wire:elec.tfi.w57
    eng.tfi.w324 | SPOUT wire (circuit 324) | rubber_black | wire wire:elec.tfi.w324
    eng.tfi.w349 | PIP wire (circuit 349) | rubber_black | wire wire:elec.tfi.w349
  eng.smog | Thermactor air pump and plumbing | - | asset:ford_1986_stock_options
    eng.smog.belt | Air pump belt, 1/2 x 38-1/8 in | rubber_black
    eng.smog.pulley | Air pump pulley | steel_stamped
    eng.smog.hose_pump | Hose, pump to air valve | rubber_black | hose
    eng.smog.hose_upper | Hose, air valve to upper check valve | rubber_black | hose
    eng.smog.hose_lower | Hose, air valve to lower check valve | rubber_black | hose
    eng.smog.check_upper | Upper check valve | steel_machined | threaded
    eng.smog.check_lower | Lower check valve and pipe | steel_machined | threaded
    eng.smog.valve | Air control valve | aluminum_cast | unit
    eng.smog.valve_bracket | Air valve bracket | steel_stamped
    eng.smog.arm | Air pump adjusting arm | steel_stamped
    eng.smog.pump | Thermactor air pump | aluminum_cast | unit
    eng.smog.bracket | Air pump bracket | steel_stamped
```

```parttree
eng.carb
  eng.carb.feedback | Feedback carburetor controls | - | asset:ford_1986_stock_options
    eng.carb.feedback.solenoid | Feedback (mixture) solenoid | zinc_dichromate | unit
    eng.carb.feedback.tps | Throttle position sensor | plastic_black | unit
    eng.carb.feedback.isc | Idle speed motor | zinc_plated | unit
    eng.carb.feedback.w361 | Solenoid feed wire (circuit 361) | rubber_black | wire wire:elec.fbc.w361
    eng.carb.feedback.w97 | Solenoid control wire (circuit 97) | rubber_black | wire wire:elec.fbc.w97
    eng.carb.feedback.w351 | Throttle sensor reference wire (circuit 351) | rubber_black | wire wire:elec.fbc.w351
    eng.carb.feedback.w355 | Throttle sensor signal wire (circuit 355) | rubber_black | wire wire:elec.fbc.w355
    eng.carb.feedback.w359 | Sensor return wire (circuit 359) | rubber_black | wire wire:elec.fbc.w359
    eng.carb.feedback.w95 | Idle motor wire (circuit 95) | rubber_black | wire wire:elec.fbc.w95
    eng.carb.feedback.w96 | Idle motor wire (circuit 96) | rubber_black | wire wire:elec.fbc.w96
    eng.carb.feedback.w98 | Idle motor wire (circuit 98) | rubber_black | wire wire:elec.fbc.w98
```

### Fasteners

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `eng.tfi.module.screw` | TFI module screws | 2 | Not published | 9–35 in-lb | any | B | S206 | Coat the module's metal base with silicone grease. |
| `eng.tfi.coil_bracket.bolt` | Coil bracket bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | |
| `eng.smog.pump.pivot_bolt` | Air pump pivot bolt | 1 | Not published | 30–35 ft-lb | single | A | S206 S230 | One drawn, with a spacer. |
| `eng.smog.arm.bolt` | Adjusting arm bolts | 2 | Not published | 22–32 ft-lb | any | A | S206 S230 | Count read off the drawing: arm to pump, arm to bracket. |
| `eng.smog.bracket.bolt` | Air pump bracket to block bolts | 3 | 3/8-16 × 1-3/4 in (2); the third not published | 22–32 ft-lb | any | B | S206 S210 S230 | Count read off the drawing. |
| `eng.smog.pulley.bolt` | Air pump pulley bolts | TBD | Not published | 150–220 in-lb | any | A | S206 | |
| `eng.smog.valve.bolt` | Air valve to bracket bolts | 3 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S230 | Count read off the drawing. |
| `eng.smog.valve_bracket.bolt` | Air valve bracket bolt | 1 | 3/8-16 × 1-3/4 in | Standard Grade 5/8 fastener torque by diameter | single | B | S210 S230 | Count read off the drawing. |
| `eng.carb.feedback.solenoid.screw` | Feedback solenoid screws | TBD | Not published | 45–50 in-lb | any | A | S301 | |
| `eng.carb.feedback.tps.screw` | Throttle position sensor screws | TBD | Not published | 11–16 in-lb | any | A | S301 | |
| `eng.carb.feedback.isc.screw` | Idle speed motor screws | TBD | Not published | 32–40 in-lb | any | A | S301 | |

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `eng.smog.check_{upper,lower}` | Not published | 16–19 ft-lb | A | S206 | Check valve to air manifold; whether the lower one takes the same figure is not stated. |

## Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts

Sources: the Ford shop manual sections for the New Process 435, the clutch and the hydraulic clutch system (S502 S503 S504; the pages carry no print year), BorgWarner's own 13-45 service manual (S501), the Ford Master Parts Catalog (S505 S507 S510 S513 S514 S516) and Ford's 1984 and 1986 dealer data books (S511 S512). Chilton and Haynes were not consulted for the transmission, transfer case or clutch; the driveshaft U-bolt rows quote them. **Wrench sizes are not printed.**

Two things to check on the truck before trusting this section:

- **Which transfer case it has.** Ford's 1986 dealer book gives the F-150 a New Process 208 and reserves the Warner 1345 for the F-250 HD and F-350 (S512). The parts catalog lists a Warner 1345 (tag 6JA) for "F150 except 4.11 axle, 86/87" as well as NP208 units for 1984–86 (S513). The tag is held by a cover bolt on the rear of the case.
- **Which 4-speed it has.** The same 1986 book calls the Warner T-18 standard and the New Process 435 a fleet option (S512). The parts catalog lists NP435 assembly E3TA 7003-VA for 1983–86 F-150 4x4 (S516).

This spec follows the brief: NP435 and BorgWarner 1345.

### Specifications

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| NP435 type | Four-speed, floor shift. First and reverse are spur gears and unsynchronized; second, third and fourth are helical and synchronized. | A | S502 S511 S512 |
| NP435 ratios | 6.68 (the 1984 book prints 6.69), 3.34, 1.79, 1.00; reverse 8.26 | A | S511 S512 |
| NP435 tooth counts | Input 17; cluster 43-34-25 helical and 14 spur; third gear 24; second gear 33; first and reverse sliding gear 37 | A | S516 |
| NP435 case and cover | Cast iron case, aluminium gearshift housing (top cover) | B | S517 S518 |
| NP435 shift pattern | H pattern with reverse to the right and down. No factory diagram was found; the position of first is not confirmed. | B | S517 S518 |
| NP435 lubricant | Ford specification ESP-M2C83-C; the viscosity grade behind that number was not found | A | S502 |
| NP435 capacity | 6.5 US pt in both dealer books. The shop manual prints 6.5 pt without an extension housing and 7.0 pt with one, and does not say which applies to the 4x4 adapter housing. | A | S502 S511 S512 |
| NP435 power take-off opening | SAE 6-bolt, right side of the case | A | S511 S512 S516 |
| NP435 input shaft | 10 splines; 1-1/16 in diameter per specialists | B | S516 S517 |
| NP435 output, 4x4 | Splined shaft into the transfer case through a short adapter housing; no output flange or nut | A | S516 S502 |
| NP435 shift mechanism | In the gearshift housing: three rails, two forks and a reverse fork arm, three detent balls and springs, two interlock plungers and one interlock pin, reverse plunger, back-up lamp switch on the left side | A | S502 S516 |
| NP435 weight and length | About 120–135 lb and 10.8 in, from specialist pages only | C | S517 S518 |
| Clutch | 10 in, Belleville spring pressure plate (Ford E4TZ 7563-C); disc Ford E5TZ 7550-B | A | S507 S511 S512 |
| Clutch disc | 10.00 in outside, 6.25 in inside, facing 0.136 in thick | A | S511 S512 |
| Clutch control | Hydraulic and self-adjusting. Master cylinder with reservoir on the dash panel to the left of the brake booster; one tube; external slave cylinder on the clutch housing. Serviced as one pre-filled unit. | A | S504 S506 S511 |
| Slave cylinder mounting | No bolts. A bracket with two spring tabs engages lugs on the clutch housing. | A | S504 |
| Slave pushrod travel | 0.53 in (13.5 mm) minimum at the release lever | A | S504 |
| Clutch fluid | Ford Heavy Duty Brake Fluid C6AZ-19542-A or -B (Ford specification ESA-M6C25-A) | A | S504 |
| Pilot bearing | Needle roller bearing pressed into the crankshaft | A | S503 |
| Transfer case type | BorgWarner 13-45: two-speed, part-time, aluminium case in two halves, planetary low range, chain drive to the front output, oil pump | A | S501 S511 S512 |
| Transfer case positions | 2H, 4H, N, 4L; low range 2.74:1 | A | S501 S512 |
| Transfer case fluid | Dexron II automatic transmission fluid, filled to the level plug; about 6.0 pt (maker) or 6.5 pt (Ford) | A | S501 S512 |
| Transfer case seal | Bead of silicone sealer between the halves; no gasket | A | S501 |
| Speedometer drive | In the transfer case rear cover, not the transmission | A | S501 S502 |
| Driveshaft joints | 1330 size, lubricated for life; fixed yokes clamp the joint with U-bolts | A | S510 S508 |
| Engine and driveline angle | 5.5° | A | S508 |
| Rear support, 1985–86 4WD | A bracket on the powertrain, an insulator bolted under it, the insulator studs through a bolt-in crossmember, and a gusset from each end of the crossmember up to the frame rail | A | S514 |

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `trans.clutch.disc_diameter` | Clutch disc outside diameter | 10.00 in | A | S511 S512 |
| `driveline.front_shaft_length` | Front driveshaft, catalog length, 116 in wheelbase, 1986 on | 32.5 in | A | S510 |
| `driveline.front_shaft_tube` | Front driveshaft tube diameter | 2.75 in | A | S510 |
| `driveline.rear_shaft_length` | Rear driveshaft, catalog length, 116 in wheelbase, with a 3.08 or 3.55 axle (38-3/8 in is listed with a 3.50 axle, and 40-5/16 in for trucks built from August 1986) | 37.1875 in | A | S510 |
| `driveline.rear_shaft_tube` | Rear driveshaft tube diameter | 3 in | A | S510 |

### Layout the model is built on

No maker's drawing of the NP435 or the 13-45 was found. The model is built outward from what is published: Ford's parts-list sizes and tooth counts for the transmission's shafts, gears and bearings, the specialist figures for its front face, the bearing maker's sizes for the input bearing, and Ford's driveshaft chart. **Rows rated U are estimates made so that the unit can be drawn in proportion; they are not specifications and must not be used for machining or parts selection.** That covers every outside dimension of the transmission other than its length, the adapter housing's length, and every dimension and tooth count of the transfer case. Finer shape details live in the builder modules under `blender/assets/drivetrain/` and are estimates throughout.

The datum for this asset is the crankshaft and input shaft centreline where it crosses the clutch housing's engine face. That face bolts up against the engine rear cover plate, so this datum is the engine model's datum moved rearward by the plate's thickness (first U row below). The unit is modelled level, with its shafts along its own Y axis; the 5.5° installed angle is applied when the unit is placed in the truck, so everything here that belongs to the truck rather than to the unit (the far ends of the driveshafts, the rear support crossmember's ends, the clutch master cylinder) is worked out through that angle. Each driveshaft runs from its transfer case yoke to the pinion yoke of its axle, where the axle models stand in the truck (see "Layout the truck is assembled on"). The rear support crossmember, the clutch master cylinder and its dash panel are placed from the same layout, so they meet the frame rails and the dash panel of the chassis model.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `trans.housing_depth` | Clutch housing, engine face to transmission face (printed in an NP435 table that names no engine; forum figures run from 6-1/4 to 6-3/4 in) | 6.50 in | B | S522 |
| `trans.case_length` | Transmission case length (other specialist pages print 10.8, 10-7/8 and 10-3/4 in) | 10.87 in | B | S522 S517 S518 |
| `trans.front_pattern_width` | Transmission-to-clutch-housing bolt pattern, width | 8.50 in | B | S522 S529 |
| `trans.front_pattern_height` | The same pattern, height (one specialist page says roughly 6-5/16 in) | 6.250 in | B | S522 S529 |
| `trans.retainer_index_diameter` | Input bearing retainer flange, the diameter that centres the transmission in the clutch housing (Ford's parts list prints 4-27/32 in) | 4.848 in | B | S522 S516 |
| `trans.retainer_length` | Input bearing retainer length, 4-31/64 in | 4.484 in | A | S516 |
| `trans.retainer_tube_diameter` | Retainer tube that the release bearing slides on | 1.43 in | B | S517 |
| `trans.input_stickout` | Input shaft, front face of the case to its tip | 6.50 in | B | S522 S517 |
| `trans.input_shaft_length` | Input shaft overall length | 9 in | A | S516 |
| `trans.input_spline_diameter` | Input shaft diameter at its 10 splines | 1.0625 in | B | S517 S522 S530 |
| `trans.input_splines` | Input shaft splines | 10 teeth | A | S516 |
| `trans.pilot_diameter` | Input shaft pilot tip diameter | 0.670 in | B | S522 |
| `trans.pilot_length` | Input shaft pilot tip length | 0.875 in | B | S522 |
| `trans.input_bearing_bore` | Input bearing bore (HM88649 cone, HM88610 cup) | 1.375 in | A | S718 S516 |
| `trans.input_bearing_od` | Input bearing cup outside diameter | 2.8438 in | A | S718 S516 |
| `trans.input_bearing_width` | Input bearing assembled width | 1.0000 in | A | S718 S516 |
| `trans.input_teeth` | Input shaft gear, helical teeth | 17 teeth | A | S516 |
| `trans.input_clutch_teeth` | Input shaft clutch teeth | 21 teeth | A | S516 |
| `trans.cluster_length` | Countershaft cluster gear length, 11-5/16 in | 11.3125 in | A | S516 |
| `trans.cluster_teeth_drive` | Cluster gear, driven gear (meets the input gear) | 43 teeth | A | S516 |
| `trans.cluster_teeth_third` | Cluster gear, third-speed gear (also drives a power take-off) | 34 teeth | A | S516 S511 |
| `trans.cluster_teeth_second` | Cluster gear, second-speed gear | 25 teeth | A | S516 |
| `trans.cluster_teeth_first` | Cluster gear, first-speed spur gear | 14 teeth | A | S516 |
| `trans.third_teeth` | Third-speed gear, helical teeth (and the same number of clutch teeth) | 24 teeth | A | S516 |
| `trans.third_od` | Third-speed gear outside diameter | 3.875 in | A | S516 |
| `trans.third_width` | Third-speed gear thickness, 1-45/64 in | 1.703 in | A | S516 |
| `trans.second_teeth` | Second-speed gear, helical teeth | 33 teeth | A | S516 |
| `trans.second_clutch_teeth` | Clutch teeth on the second-speed gear and inside the sliding gear | 27 teeth | A | S516 |
| `trans.second_od` | Second-speed gear outside diameter, 5-7/64 in | 5.109 in | A | S516 |
| `trans.second_bore` | Second-speed gear bore | 2.125 in | A | S516 |
| `trans.first_teeth` | First and reverse sliding gear, spur teeth | 37 teeth | A | S516 |
| `trans.first_od` | First and reverse sliding gear outside diameter, 6-13/32 in | 6.406 in | A | S516 |
| `trans.sync_sleeve_diameter` | Third and fourth synchronizer sliding sleeve diameter | 5.375 in | A | S516 |
| `trans.sync_teeth` | Third and fourth synchronizer hub, sleeve and stop ring teeth | 24 teeth | A | S516 |
| `trans.sync_stop_ring_width` | Synchronizer outer stop ring width, 21/32 in | 0.656 in | A | S516 |
| `trans.sync_ring_od` | Synchronizer inner stop ring outside diameter | 5.0625 in | A | S516 |
| `trans.idler_teeth` | Reverse idler gear teeth (a replacement gear's listing; the page does not name Ford) | 21 teeth | B | S523 |
| `trans.idler_shaft_diameter` | Reverse idler shaft diameter | 1 in | A | S516 |
| `trans.idler_shaft_length` | Reverse idler shaft length, 5-11/32 in | 5.344 in | A | S516 |
| `trans.idler_bushing_od` | Reverse idler gear bushing outside diameter, 1-11/64 in (2 in long) | 1.172 in | A | S516 |
| `trans.output_shaft_length` | Output shaft length, 4x4, 19-5/32 in | 19.156 in | A | S516 |
| `trans.output_splines` | Output shaft splines at the transfer case (Ford's parts list prints "31-35 serrations") | 31 teeth | B | S518 S522 |
| `trans.pilot_roller_diameter` | Input pilot rollers, diameter (set of 14, 11/16 in long) | 0.281 in | A | S516 |
| `trans.counter_front_bearing_bore` | Countershaft front bearing bore | 1.5 in | A | S516 |
| `trans.counter_front_bearing_od` | Countershaft front bearing outside diameter (1 in wide) | 1.875 in | A | S516 |
| `trans.counter_rear_bearing_bore` | Countershaft rear bearing bore | 2 in | A | S516 |
| `trans.counter_rear_bearing_od` | Countershaft rear bearing outside diameter (1 in wide) | 2.375 in | A | S516 |
| `trans.output_spacer_bore` | Output shaft spacer bore (2-1/4 in outside, 11/32 in wide) | 2 in | A | S516 |
| `trans.pto_pad_offset` | Power take-off pad face to the countershaft centre | 3.636 in | A | S511 S512 |
| `trans.pto_cover_length` | Power take-off cover length | 6.25 in | A | S516 |
| `trans.pto_cover_height` | Power take-off cover height | 4.875 in | A | S516 |
| `trans.top_gasket_length` | Gearshift housing gasket length, 10-11/16 in | 10.6875 in | A | S516 |
| `trans.top_gasket_width` | Gearshift housing gasket width, 8-5/16 in | 8.3125 in | A | S516 |
| `trans.rail_diameter` | Shift rail diameter | 0.625 in | A | S516 |
| `trans.rail_12_length` | First and second shift rail length, 8-5/32 in | 8.156 in | A | S516 |
| `trans.rail_34_length` | Third and fourth shift rail length, 8-11/16 in | 8.6875 in | A | S516 |
| `trans.centre_distance` | Mainshaft to countershaft centre distance. **Derived, not published:** Ford prints a diametral pitch of 6.768 for the countershaft's 34-tooth gear, and with its 24-tooth mate that gives (34 + 24) / (2 × 6.768). Third gear's printed outside diameter is larger than standard teeth at that pitch would give, so the true distance may differ a little. | 4.285 in | C | S511 S512 S516 |
| `trans.clutch.disc_inside_diameter` | Clutch facing inside diameter | 6.25 in | A | S511 S512 |
| `trans.clutch.facing_thickness` | Clutch facing thickness, each side | 0.136 in | A | S511 S512 |
| `trans.clutch.release_bearing_bore` | Release bearing bore (a replacement bearing's listing, seen only as a search summary) | 1.438 in | C | S525 |
| `tcase.input_splines` | Transfer case input splines | 31 teeth | B | S526 S527 S528 |
| `tcase.chain_width` | Drive chain width. BorgWarner prints 1-1/4 or 1-1/2 in; a seller's listing, seen only as a search summary, gives 1-1/4 in and 84 pitches for cases from 1983 on. | 1.25 in | C | S501 S525 |
| `tcase.speedometer_bore` | Speedometer gear hole in the rear cover | 0.875 in | C | S528 |
| `driveline.joint_span` | 1330 universal joint, across the outside of opposite bearing caps | 3.625 in | A | S510 S524 |
| `driveline.joint_cap_diameter` | 1330 joint bearing cap diameter (Ford joint code 41) | 1.0625 in | A | S510 S524 |
| `driveline.joint_cap_diameter_large` | Larger cap diameter on Ford joint code 42, the joint at the rear of each shaft. A driveline shop's page says only the two caps that sit in a U-bolt yoke are this size. | 1.125 in | A | S510 S524 |
| `trans.layout.engine_plate_thickness` | Engine rear cover plate thickness, as the engine model draws it | 0.075 in | U | — |
| `trans.layout.case_top_height` | Mainshaft centre to the top face of the case | 3.85 in | U | — |
| `trans.layout.case_bottom_depth` | Mainshaft centre to the underside of the case | 8.2 in | U | — |
| `trans.layout.idler_small_teeth` | Teeth on the reverse idler's second gear, the one that meets the sliding gear. Not published: 17 is what Ford's 8.26 reverse ratio needs beside the 21-tooth gear. | 17 teeth | U | — |
| `trans.layout.tower_height` | Top face of the case to the top of the shift tower | 4.7 in | U | — |
| `trans.layout.lever_height` | Shift lever pivot to the top of the knob | 23 in | U | — |
| `trans.layout.adapter_length` | Adapter housing, case rear face to transfer case face (chosen so that the 19-5/32 in output shaft ends about 3 in inside the transfer case input) | 7.0 in | U | — |
| `tcase.layout.shaft_offset` | Front output shaft to the left of the input shaft | 6.4 in | U | — |
| `tcase.layout.shaft_drop` | Front output shaft below the input shaft | 6.33 in | U | — |
| `tcase.layout.sprocket_teeth` | Teeth on each sprocket. The two are drawn equal because 4H is 1.00 to 1.00. | 36 teeth | U | — |
| `tcase.layout.sun_teeth` | Planetary sun gear teeth, chosen with the ring gear to give the published 2.74 low range (1 + 61/35) | 35 teeth | U | — |
| `tcase.layout.ring_teeth` | Planetary ring gear teeth | 61 teeth | U | — |
| `tcase.layout.case_depth` | Front half of the case, adapter face to the joint with the cover | 6.6 in | U | — |
| `tcase.layout.cover_depth` | Rear cover, joint face to its rear face at the rear output | 4.6 in | U | — |
| `tcase.layout.adapter_bolt_circle` | Bolt circle of the six adapter bolts | 6.25 in | U | — |

**Read from Ford's figures (C).** Three placements follow drawings in the shop manual rather than a printed statement: the filler and drain plugs are both on the power take-off side of the case, the filler above and the drain below and further forward (S502); the back-up lamp switch is in the left side of the gearshift housing (S502); and the part Ford names "clutch housing dust shield" is the rubber boot that closes the release lever's window, so it is drawn as that boot, in rubber (S503). The plate between the block and the clutch housing is the engine's rear cover plate and belongs to the engine model.

**Other estimates.** Beyond the rows above, the following are drawn to look right and to fit together, with no source for their size or position.

- *Fastener and thread sizes.* Master cylinder nuts 5/16 in. Power take-off cover screws 3/8 × 5/8 in, three along the top edge and three along the bottom. Idler shaft lock plate bolt 3/4 in long (its thread is printed). Rear mount bracket bolts 7/16 × 1 in. Transfer case cover bolts and adapter bolts 3/8 × 1-1/4 in. Output yoke nuts 3/4 in with a washer. Oil pump screws 1/4 × 3/4 in. Shift cam setscrew 1/4 in, socket head. The transmission's plugs have square heads; the transfer case's plugs are drawn as 3/8 in pipe plugs with a square socket; both switches have a 7/8 in hex; the breather has a 1/8 in pipe thread.
- *Transmission.* The shape of the case, its wall thickness, the swelling in its left side round the reverse idler and the exact place of each plug. Gear face widths, tooth depths and every station along the shafts. All helical gears use the 33° 30′ helix Ford prints for the countershaft's 34-tooth gear. The No. 308 rear bearing is drawn 1.575 × 3.543 × 0.906 in, the usual size of that number, not a figure from a source. The reverse idler is drawn as a sliding pair of gears on the left of the countershaft, out of mesh; the reverse rail is drawn on the left, the first and second rail on the right. The gearshift housing, tower, lever, boot, gates, detents and interlock are drawn in proportion only. The adapter housing's shape and the mounting pad under it.
- *Clutch.* The housing's shape; the pocket for the starter, placed where the engine model puts the starter; the 18 diaphragm fingers; the disc's six damper springs; the release bearing, lever and pivot stud. **The slave cylinder's place on the 4.9L housing could not be determined from the illustrations read**: it is drawn lying along the left side of the housing, pushing the lever's outer end rearward. The master cylinder is drawn on a dash panel 4 in behind the engine face, 12.5 in left of and 15.5 in above the crankshaft; the tube's route is invented.
- *Rear support.* Every dimension. The mount is drawn under the adapter housing, the crossmember as a channel that drops in the middle, and the underside of the frame rails 3.0 in below the crankshaft. The insulator's studs are not drawn.
- *Transfer case.* Everything: both housings, the 0.30 in walls, the four 13-tooth planets, the reduction sleeve, the lockup hub and collar, both forks, the rail, the shift cam, the oil pump, its screen and hose, the speedometer gear and the place of each plug, the switch and the breather. The chain is drawn with 84 pitches, which with the sprockets and centre distance above makes its pitch 0.375 in as drawn; the real pitch was not established. The skid plate, the floor lever (drawn at the left side of the transmission) and the link are drawn in proportion only.
- *Driveshafts.* Each shaft is drawn as long as the truck's layout makes it, joint centre to joint centre, not to Ford's catalog length: the chart's measuring points were not confirmed, and the layout itself is an estimate. Each shaft's slip joint is drawn at its transfer case end.

### Part tree

```parttree
trans | Clutch and NP435 transmission | - | asset:np435_4spd
  trans.clutch | Clutch and hydraulic control | -
    trans.clutch.master | Clutch master cylinder and reservoir | plastic_black | unit
    trans.clutch.tube | Clutch hydraulic tube | steel_machined
    trans.clutch.slave | Clutch slave cylinder | plastic_black | unit
    trans.clutch.dust_shield | Clutch housing dust shield (boot at the release lever window) | rubber_black
    trans.clutch.release_lever | Release lever | steel_stamped
    trans.clutch.release_bearing | Release bearing and hub | steel_machined
    trans.clutch.pivot_stud | Release lever pivot stud | steel_machined
    trans.clutch.housing | Clutch housing | aluminum_cast
    trans.clutch.pressure_plate | Pressure plate and cover | cast_iron_machined
    trans.clutch.disc | Clutch disc | friction_lining
  trans.shifter | Shift lever | -
    trans.shifter.boot | Shift lever boot | rubber_black
    trans.shifter.cap | Lever retaining cap | steel_stamped
    trans.shifter.lever | Shift lever | steel_machined
    trans.shifter.spring | Lever spring and seat | steel_machined
  trans.top | Gearshift housing (top cover) | -
    trans.top.backup_switch | Back-up lamp switch | plastic_black | threaded
    trans.top.housing | Gearshift housing | aluminum_cast
    trans.top.gasket | Gearshift housing gasket | gasket_paper | gasket
    trans.top.rail_12 | First and second shift rail | steel_machined
    trans.top.rail_34 | Third and fourth shift rail | steel_machined
    trans.top.rail_rev | Reverse shift rail | steel_machined
    trans.top.fork_12 | First and second shift fork | cast_iron
    trans.top.fork_34 | Third and fourth shift fork | cast_iron
    trans.top.fork_insert_12 | First and second fork insert | plastic_natural | x2
    trans.top.fork_insert_34 | Third and fourth fork insert | plastic_natural | x2
    trans.top.reverse_arm | Reverse fork arm | cast_iron
    trans.top.gate_12 | First and second gate | cast_iron
    trans.top.gate_rev | Reverse gate, plunger and spring | cast_iron
    trans.top.detent | Detent ball and spring | steel_machined | x3
    trans.top.interlock_plunger | Interlock plunger | steel_machined | x2
    trans.top.interlock_pin | Interlock pin | steel_machined
  trans.case | Case and gear train | -
    trans.case.drain_plug | Drain plug | zinc_plated | threaded
    trans.case.fill_plug | Filler plug | zinc_plated | threaded
    trans.case.pto_cover | Power take-off cover | steel_stamped
    trans.case.pto_gasket | Power take-off cover gasket | gasket_paper | gasket
    trans.case.adapter | Transfer case adapter housing | cast_iron
    trans.case.front_retainer | Input bearing retainer | cast_iron
    trans.case.front_retainer_gasket | Input bearing retainer gaskets | gasket_paper | gasket
    trans.case.input_shaft | Input shaft and bearing | steel_machined
    trans.case.pilot_rollers | Input pilot rollers, set of 14 | steel_machined
    trans.case.rear_bearing | Output shaft rear bearing and snap ring | steel_machined
    trans.case.output_spacer | Output shaft spacer | steel_machined
    trans.case.output_thrust_bearing | Output shaft front roller thrust bearing | steel_machined
    trans.case.sync_34 | Third and fourth synchronizer | brass
    trans.case.gear_3rd | Third-speed gear | steel_machined
    trans.case.gear_2nd | Second-speed gear | steel_machined
    trans.case.sync_2nd | Second-speed synchronizer | brass
    trans.case.gear_1st | First and reverse sliding gear | steel_machined
    trans.case.output_shaft | Output shaft | steel_machined
    trans.case.lock_plate | Countershaft and idler shaft lock plate | steel_stamped
    trans.case.idler_shaft | Reverse idler shaft | steel_machined
    trans.case.idler_gear | Reverse idler gear | steel_machined
    trans.case.counter_cap | Countershaft rear bearing cap | cast_iron
    trans.case.counter_cap_gasket | Countershaft rear cap gasket | gasket_paper | gasket
    trans.case.countershaft | Countershaft cluster gear and bearings | steel_machined
    trans.case.counter_thrust_bearing | Countershaft rear thrust bearing | steel_machined
    trans.case.counter_thrust_washer_{front,rear} | Countershaft {front,rear} thrust washer | steel_machined
    trans.case.magnet | Case chip magnet | steel_machined
    trans.case.housing | Transmission case | cast_iron
  trans.support | Rear support | -
    trans.support.gusset_{lh,rh} | {Left,Right} crossmember gusset | paint_chassis_black
    trans.support.crossmember | Rear support crossmember | paint_chassis_black
    trans.support.insulator | Rear mount insulator | rubber_black
    trans.support.damper | Rear mount damper | steel_stamped
    trans.support.bracket | Rear mount bracket | steel_stamped
tcase | BorgWarner 1345 transfer case | - | asset:bw1345_tcase
  tcase.shift_lever | Floor shift lever and knob | steel_machined
  tcase.shift_link | Shift link | steel_machined
  tcase.skid_plate | Transfer case skid plate (optional equipment) | steel_stamped
  tcase.rear_yoke | Rear output yoke | steel_machined
  tcase.front_yoke | Front output yoke | steel_machined
  tcase.drain_plug | Drain plug | zinc_plated | threaded
  tcase.level_plug | Fluid level plug | zinc_plated | threaded
  tcase.switch_4wd | Four-wheel-drive indicator switch | plastic_black | threaded
  tcase.breather | Breather barb | brass | threaded
  tcase.speedo_gear | Speedometer gear | plastic_natural
  tcase.cover | Case cover (rear half) | aluminum_cast
  tcase.magnet | Chip magnet | steel_machined
  tcase.lockup_hub | Lockup shift hub | steel_machined
  tcase.lockup_collar | Lockup shift collar and spring | steel_machined
  tcase.lockup_fork | Lockup fork | aluminum_cast
  tcase.chain | Drive chain | steel_machined
  tcase.drive_sprocket | Drive sprocket | steel_machined
  tcase.driven_sprocket | Driven sprocket | steel_machined
  tcase.oil_pump | Oil pump | aluminum_cast
  tcase.oil_filter | Pump filter and hose | plastic_black
  tcase.retainer_plate | Bearing retainer plate | steel_stamped
  tcase.upper_output | Upper (rear) output shaft | steel_machined
  tcase.shift_cam | Shift cam and lever shaft | steel_machined
  tcase.shift_rail | Lockup rail | steel_machined
  tcase.reduction_fork | Reduction shift fork | aluminum_cast
  tcase.input_shaft | Input shaft | steel_machined
  tcase.planetary | Planetary reduction set and ring gear | steel_machined
  tcase.lower_output | Lower (front) output shaft | steel_machined
  tcase.adapter_gasket | Transmission adapter gasket | gasket_paper | gasket
  tcase.case | Transfer case (front half) | aluminum_cast
driveline | Driveshafts | - | asset:f150_driveshafts
  driveline.front_shaft | Front driveshaft with slip yoke | paint_chassis_black
  driveline.front_joint_{case,axle} | Front driveshaft universal joint, {transfer case,axle} end | steel_machined
  driveline.rear_shaft | Rear driveshaft with slip yoke | paint_chassis_black
  driveline.rear_joint_{case,axle} | Rear driveshaft universal joint, {transfer case,axle} end | steel_machined
```

### Fasteners

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `trans.clutch.master.nut` | Clutch master cylinder to dash panel nuts | 2 | Not published | Standard Grade 5/8 fastener torque by diameter | any | A | S504 S506 | Disconnect the pushrod from the pedal first. |
| `trans.clutch.dust_shield.bolt` | Dust shield bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S503 S505 | In Ford's clutch figure the dust shield is the rubber boot at the release lever window, and no bolts are drawn for it. The separate engine rear cover plate has its own bolts (12–17 ft-lb on the figure); their count could not be read. |
| `trans.clutch.housing.engine_bolt` | Clutch housing to engine bolts | TBD | Not published in the clutch section. The 1980 manual's table for a different 4-speed prints 7/16-14 × 1-3/4 in, with another bolt part number. | 40–50 ft-lb | any | A | S503 S505 S202 | Count not printed. The rating is for the torque. |
| `trans.clutch.pressure_plate.bolt` | Pressure plate to flywheel bolts and lock washers | TBD | Not published | Disputed, both in ft-lb: 20–29 (clutch section) or 12–18 (engine torque chart for 1986) | any | B | S503 S505 S206 | Count not printed. Mark the cover and flywheel before removal; centre the disc with an alignment shaft. |
| `trans.top.housing.bolt` | Gearshift housing bolts and lock washers | TBD | 3/8-16: two shouldered aligning bolts × 1-1/8 in, bolts × 3/4 in with lock washers, and in the 4x4 parts list two plain bolts × 1-1/8 in | 20–40 ft-lb | any | A | S502 S516 | The gasket has 8 holes and specialists say 8 bolts, but the 4x4 parts list itemises 10: two aligning, six short and two long. Count them on the truck. Fit the two aligning bolts first. |
| `trans.case.pto_cover.screw` | Power take-off cover screws | 6 | 3/8-16 | 12–18 ft-lb | any | A | S502 S516 | |
| `trans.case.adapter.bolt` | Adapter housing to case fasteners | TBD | 3/8-16 | 35–45 ft-lb | any | A | S502 | Count not printed for the 4x4. |
| `trans.case.front_retainer.bolt` | Input bearing retainer bolts | TBD | 5/16-18 × 3/4 in hex head with seal | 25–35 ft-lb | any | A | S502 S516 | Four in each of the other four versions of the parts list that were read; the 4x4 column is blank in the scan. The gasket pack sets input shaft end play (0.007–0.014 in). |
| `trans.case.counter_cap.bolt` | Countershaft rear bearing cap bolts and lock washers | 4 | 3/8-16 × 3/4 in | 20–40 ft-lb | any | A | S502 S516 | |
| `trans.case.lock_plate.bolt` | Idler shaft lock plate bolt and lock washer | 1 | 3/8-16 | 20–40 ft-lb | single | A | S502 S516 | |
| `trans.case.housing.clutch_housing_bolt` | Transmission to clutch housing bolts | TBD | 9/16-12 in the specification table | Disputed, both in ft-lb: 35–50 (figure) or 70–110 (specification table) | any | B | S502 S505 | Both figures are in the same Ford section. Use guide studs when fitting. |
| `trans.support.bracket.bolt` | Mount bracket to transfer case bolts | 3 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S502 S514 | Count from the removal steps of the transmission section, which is written around an older mount. Whether that bracket is the 1985–86 catalog's bracket 7A033 is not confirmed. |
| `trans.support.insulator.bolt` | Insulator to mount bracket bolts | TBD | Not published | 60–80 ft-lb | any | B | S502 S514 | The torque is printed on a shop manual figure that shows an older mount than the 1985–86 parts drawing. |
| `trans.support.insulator.nut` | Insulator stud nuts under the crossmember | TBD | Not published | Disputed, both in ft-lb: 50–70 (nut 45350 on the 4x2 figure) or 71–94 (a rear support nut on the 1987 4x4 figure) | any | B | S502 S514 S203 | The parts drawing puts nut 45350 on these studs, but its torque is printed only on the 4x2 figure. The 1987 figure's nut has a different part number (N621945-S2) and its joint is not stated. |
| `trans.support.crossmember.frame_bolt` | Crossmember to frame bolts and nuts | TBD | M12 × 30 hex flange head in one catalog table; another callout in the same catalog differs | Standard Grade 5/8 fastener torque by diameter | any | B | S514 | Two bolts and two nuts are listed without saying whether that is per side. Metric, so the inch chart does not cover it. The shop manual's 4x4 crossmember figure prints 35–45 ft-lb for a bolt (56771) whose joint could not be read. |
| `trans.support.gusset_{lh,rh}.nut` | {Left,Right} gusset to frame and to crossmember fasteners | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S502 S514 | The manual's older figure has two nuts to the frame and one bolt to the support on each side. |
| `tcase.cover.bolt` | Case cover bolts | 12 | Not published | 40–45 ft-lb | any | A | S501 | They also hold two wiring clips and the tag. Pry the halves apart only at the bosses. |
| `tcase.rear_yoke.nut` | Rear output yoke nut and washer | 1 | Not published | 150–180 ft-lb | single | A | S501 | |
| `tcase.front_yoke.nut` | Front output yoke nut and washer | 1 | Not published | 150–180 ft-lb | single | A | S501 | |
| `tcase.oil_pump.screw` | Oil pump cap screws | 4 | Not published | 36–49 in-lb | any | A | S501 | Thread-locking compound. |
| `tcase.shift_cam.setscrew` | Shift lever setscrew | 1 | Not published | 5–7 ft-lb | single | A | S501 | Thread-locking compound. |
| `tcase.case.adapter_bolt` | Transfer case to transmission adapter bolts | 6 | 3/8 in holes in a case made before 1987; pitch not printed | 25–43 ft-lb | any | A | S501 S502 S515 | New gasket; grease the transmission output splines. |
| `tcase.skid_plate.bolt` | Skid plate bolts and nuts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S515 | |
| `driveline.front_shaft.u_bolt_nut` | Front driveshaft U-bolt nuts | TBD | Not published for this truck | 8–15 ft-lb | any | B | S602 S508 | The 1987 manual prints 8–15 ft-lb for the front driveshaft at the axle yoke without a thread. The general driveshaft table gives the same figure for 5/16-18 U-bolts, 17–26 for 3/8 and 30–40 for 7/16-20; which size this truck has is not stated. Count, and which ends use U-bolts, not found. |
| `driveline.rear_shaft.u_bolt_nut` | Rear driveshaft U-bolt nuts | TBD | Not published for this truck | 8–15 ft-lb | any | B | S206 S701 S603 S205 S508 | Disputed: 8–15 ft-lb is the 1986 service data's row for the F-150 half-round flange; the axle section prints 7–15, Chilton 15 and Haynes 96–180 in-lb. 8–15 satisfies all four. The rear axle flange is the U-bolt type. Thread and count not found. |

Threaded parts:

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `trans.top.backup_switch` | 9/16-18 | 20–30 ft-lb | A | S502 | Disputed: the manual prints 28–54 N·m beside it, which is 20–40 ft-lb; 20–30 satisfies both. Left side of the gearshift housing. |
| `trans.case.drain_plug` | 3/4-14 in the torque table; the catalog also lists a 3/4-18 plug | 25–35 ft-lb | A | S502 S516 | Position on the case not legible in the figure. |
| `trans.case.fill_plug` | 3/4-14 in the torque table | 25–35 ft-lb | A | S502 S516 | |
| `tcase.drain_plug` | Pipe plug; size not published | 14–20 ft-lb | A | S501 | Disputed: the maker's manual prints 14–22 in one place and 10–20 in another. 14–20 satisfies both. No impact tools. Low in the rear cover. |
| `tcase.level_plug` | Pipe plug; size not published | 14–20 ft-lb | A | S501 | Disputed: as for the drain plug. Above the drain plug in the rear cover. |
| `tcase.switch_4wd` | Not published | 8–12 ft-lb | A | S501 | Disputed: the maker's manual prints 10.9–11.3 N·m beside it, which is about 8 ft-lb. In the rear cover. |
| `tcase.breather` | Not published | 6–14 ft-lb | A | S501 | |

BorgWarner's general guide for transfer case threads with no listed figure (S501): 5/16-18 15–25 ft-lb; 3/8-16 25–40; 7/16-14 35–55; 1/2-13 45–70.

### Procedures

**Transfer case** (S501; Ford's version inside the transmission section agrees, S502). The "support bracket" in step 5 is the mount bracket in the part tree:

1. Battery ground off. Transmission in neutral, transfer case in 4H.
2. Drain the case and refit the plugs.
3. Unplug the indicator switch; disconnect the shift link (cotter pin), the speedometer cable and the breather hose.
4. Disconnect the front driveshaft at the front yoke, then the rear driveshaft.
5. Remove the three support bracket bolts. Support the case on a jack.
6. Remove the six adapter bolts, slide the case straight back off the transmission splines and remove the gasket.

**Transmission, 4x4** (S502 S504):

1. In the cab: disconnect the clutch master cylinder pushrod from the pedal. Remove the shift lever boot, the floor mat, the transfer case lever and its boot, and the floor pan transmission cover.
2. Turn the lever retaining cap counter-clockwise with the cap tool; remove the spring and seat and lift the lever out.
3. Unplug the back-up lamp switch. Raise the truck; disconnect the speedometer cable and remove the rear driveshaft.
4. Remove the transfer case.
5. Support the transmission; remove the rear support.
6. Remove the transmission-to-clutch-housing bolts and draw the transmission back.

The transmission section does not list the slave cylinder. The hydraulic clutch section says it comes off for this job (lift its two tabs and slide it outward) and that the pushrod must be off the pedal first; it does not say at which step.

**Rear support** (S502, written around the older figure): skid plate off if fitted; remove the two nuts holding each gusset to the frame and the nut and bolt holding it to the support, and take off the left gusset; remove the bolts holding the transmission to the support plate; raise the transmission; remove the nuts and bolts joining the support plate to the crossmember, and take off the plate and the right gusset; remove the crossmember-to-frame nuts and bolts.

**Clutch** (S503): slave cylinder and transmission out; with a dust shield fitted, remove it and take the release lever out, mark the cover and flywheel, then unbolt the pressure plate and remove it with the disc through the bottom of the housing. Without a dust shield, remove the starter and the clutch housing first.

**Hydraulic clutch control** (S504): cotter pin and pushrod off the pedal; two nuts at the dash panel; lift the two tabs at the clutch housing and slide the slave cylinder out; remove master, tube and slave as one unit. After installation stroke the pedal ten times and check the pushrod travel.

**NP435 teardown order** (S502): gearshift housing off; adapter housing off; front bearing retainer and gaskets off; turn the input gear until the notch in its clutch teeth faces the countershaft gear and withdraw it; remove the output shaft rear snap ring and bearing; remove the roller thrust bearing from the front of the output shaft; slide the third and fourth synchronizer off and lift the output shaft out; remove the lock plate and pull the idler shaft; unbolt the countershaft rear cap and lift the cluster gear out.

**BorgWarner 1345 teardown order** (S501): rear yoke; switch, plugs and speedometer gear; twelve cover bolts and the cover; lockup hub, collar and fork; snap ring, then the chain with both sprockets together; oil pump; retainer plate and upper output shaft; clip ring, setscrew, shift lever and O-ring; then the cam, rail, fork, input shaft and planetary carrier as one group; front yoke and lower output shaft.

**Driveshafts** (S508): release the U-bolts at each fixed yoke. Grease the slip yoke splines on installation.

## Front axle, suspension and steering linkage (Dana 44 TTB)

No page of the 1986 shop manual was obtained for this section. The factory text read is the **1985** front drive axle section (S601) and the **1987** body and chassis manual (S602); 1986 sits between them. Chilton's 1976–86 manual (S603) is the only source with rows labelled 1986. Thread and wrench sizes are almost never printed; the wheel studs are the exception.

Left is the driver's side. The differential carrier bolts to the **left** axle arm, whose front face is the carrier's cover (S601 S602).

Two production splits matter:

- **Wheel bearing nut.** Manual-hub trucks built after June 30, 1985 use a one-piece self-locking adjusting nut; earlier trucks use an inner nut, lockwasher and outer locknut (S606). Which one this truck has depends on its build date, which is not known; the fastener row below describes the one-piece nut.
- **Caliper retention.** 1984–86 light-duty calipers are held by two driven pins, not by a key and screw (S603 S602). Chilton's torque chart still labels a key retaining screw "1976–86", against its own procedure text; model pins unless the truck shows a key and screw.

### Specifications

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Axle type | Dana 44-IFS, two axle arms pivoting at the frame, coil springs and radius arms | A | S601 S602 |
| Differential | Integral carrier, hypoid, pinion above the ring gear centreline; bolted to the left axle arm and sealed with RTV, no gasket | A | S601 S602 |
| Right stub shaft | Slip yoke and stub shaft in the right side of the carrier, held by a snap ring inside the differential; the carrier has to come off to release it. The 1985 text still describes an earlier three-bolt retainer plate. | B | S602 S603 S609 |
| Axle shafts | Left: one shaft with one universal joint at the knuckle. Right: outer shaft with a universal joint, splined into the stub shaft, which has its own joint; a rubber boot with two crimped clamps covers the slip joint. Three universal joints in all, counted from the illustration. The boot is on later trucks and is not in the 1985 text. | B | S601 S602 S605 |
| Universal joint size, spline counts | Axle shaft joints: Spicer 5-760X, the 1310 wheel-joint series, with 1.188 in caps, 2.188 in between the snap ring grooves and inside snap rings. Splines: 30 at the differential, 19 at the hub, 31 in the right shaft's slip joint, 26 on the pinion. Part makers' data, not Ford print. | B | S717 S612 S610 |
| Hubs | Manual locking, internal type (1985 manual); body held in the wheel hub by a lock ring, cap held by six socket-head capscrews (1987 manual and Chilton) | B | S601 S602 S603 |
| Ratios listed for a 1986 F-150 4WD | 3.07, 3.50, 3.54 and 4.09; which came with the 4.9L was not found. Read the tag under a carrier bolt. | A | S608 |
| Ring gear backlash | 0.005–0.009 in, no more than 0.003 in variation | A | S601 S602 |
| Pinion preload | Printed "2.25–2.43 N·m (20–40 in-lb)" in both years; the two figures do not convert to each other. Haynes prints 15–20 in-lb for used bearings. | A | S601 S602 S205 |
| Carrier spread limit | 0.015 in | B | S601 |
| Lubricant | Hypoid gear lubricant, 3.9 US pt (1987 factory); a repair database says SAE 90, 3.8 pt | B | S602 S605 |
| Drain | None. The factory drains the axle by separating the carrier from the axle arm. | A | S601 S602 |
| Front brake | Light-duty sliding caliper, single piston, positioned directly on the knuckle; no separate anchor plate | B | S602 S603 |
| Rotor minimum thickness | 1.120 in | B | S603 S602 |
| Rotor runout | 0.003 in maximum for an integral hub and rotor. An earlier printing of Ford's disc brake section prints 0.010 in for a separate hub and rotor in its table and 0.005 in for 4x4 two-piece units in its text. | B | S603 S602 S615 |
| Rotor diameter, new thickness, one-piece or two-piece | 11.72 in outside diameter, vented (replacement rotor data). New thickness 1.190 in in the earlier Ford printing; replacement makers print 1.185 and 1.195 in. The same Ford section says the 4x4 has a separate hub and rotor bolted together, and the 1985 axle figure draws them as two pieces; the parts catalog services them as one hub and rotor assembly, and replacement rotors are sold both ways. The model draws two pieces. | B | S717 S615 S601 S620 |
| Pad minimum lining | 1/16 in above the shoe plate | B | S602 S603 |
| Wheel studs | 5 per hub, 1/2-20 × 1-15/16 in | B | S602 S620 |
| Wheel bolt circle | Not found in the front axle sources (see the rear axle section) | U | — |
| Wheel bearing end play | 0.000–0.006 in | B | S602 S603 |
| Steering linkage | Drag link from the Pitman arm to the right knuckle; tie rod from the drag link to the left knuckle; an adjusting sleeve with two clamps in each | B | S602 |
| Stabilizer bar, steering damper, quad shocks | Not established for a base 1986 F-150 4x4. Not in the part tree; check the truck. | U | — |

### Layout the model is built on

The front axle model is drawn from published figures where there are any: the part makers' data for the axle shafts, universal joints, bearings, seals, rotor, pads, shocks and steering rods catalogued for this truck, the bearing maker's dimensions, and the few figures Ford prints. Replacement-part figures are good for drawing to scale; they are not Ford tolerances. **Rows rated U are estimates made so that the axle can be drawn in proportion; they are not specifications and must not be used for machining or parts selection.** Finer shape details live in the builder modules under `blender/assets/front_axle/` and are estimates throughout.

The front axle datum is the wheel spindle axis at ride height with the wheels straight ahead, midway between the two wheel mounting faces. The axle shafts are drawn in one straight line. The brackets that stay on the frame (the spring and shock brackets with their jounce bumpers, the radius arm brackets, the right axle pivot bracket) and the frame ends of the brake hoses and the vent tube are drawn where the frame would hold them.

Where things sit across the truck follows from the shaft lengths. Each maker's piece lengths add up to its assembly length, so they are taken as running from a shaft end to the centre of its universal joint. Working inward from the two outer joints, the differential centre comes out 10.33 in left of the truck's centre line and the centre universal joint 0.45 in right of it, with the right shaft 3.6 in into its slip yoke. The right axle arm is drawn pivoting on the centre universal joint's own centre, as the joint requires.

The gears are drawn as a 3.54 axle (46 and 13 teeth) to pair with the rear axle, which is drawn as a 3.55. The truck's ratio is on the tag under a carrier bolt, and the tooth counts are the drawing's, not a source's.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `faxle.width` | Width over the two wheel mounting faces (said of the F-150 and Bronco axle in general, no year) | 65 in | C | S613 |
| `faxle.kingpin_angle` | King pin angle, from the alignment table for the Bronco and F-150 4x4 (year not printed) | 13 deg | B | S614 |
| `faxle.ring_gear_diameter` | Ring gear diameter, reverse cut | 8.5 in | B | S717 S610 |
| `faxle.pinion_shaft_diameter` | Drive pinion shaft diameter | 1.377 in | B | S717 |
| `faxle.pinion_splines` | Drive pinion splines | 26 teeth | B | S717 S610 |
| `faxle.pinion_yoke_hub_length` | Pinion flange, centre of the joint to the end of the hub (Dana's 1330F U-bolt flange; whether this truck has the 1310 or the 1330F flange is not resolved) | 3.000 in | C | S717 |
| `faxle.pinion_yoke_hub_diameter` | Pinion flange hub diameter (same flange) | 1.562 in | C | S717 |
| `faxle.pinion_joint_cap_diameter` | Bearing cap diameter of the driveshaft joint at the front axle | 1.125 in | B | S717 |
| `faxle.side_gear_splines` | Splines at the differential end of the left shaft and of the right stub shaft | 30 teeth | B | S612 S610 |
| `faxle.inner_shaft_diameter` | Shaft diameter at those splines | 1.31 in | B | S612 S610 |
| `faxle.shaft_neck_diameter` | Smallest diameter of the axle shafts | 1.10 in | C | S610 |
| `faxle.outer_shaft_splines` | Splines at the hub end of each outer shaft | 19 teeth | B | S717 |
| `faxle.outer_shaft_diameter` | Outer shaft diameter at the hub splines (the same site also prints 1.25 in) | 1.21 in | C | S610 S611 |
| `faxle.outer_shaft_length` | Outer shaft, joint centre to the hub end | 9.920 in | B | S717 |
| `faxle.left_inner_shaft_length` | Left inner shaft, joint centre to the differential end | 15.77 in | B | S610 S717 |
| `faxle.right_inner_shaft_length` | Right inner shaft, joint centre to the slip-joint end | 24.77 in | B | S610 S717 |
| `faxle.stub_and_yoke_length` | Right stub shaft with its slip yoke, overall | 15.39 in | C | S611 |
| `faxle.slip_yoke_length` | Slip yoke length, 1984–96 | 5.062 in | C | S610 |
| `faxle.slip_splines` | Slip joint splines | 31 teeth | C | S611 |
| `faxle.slip_spline_diameter` | Right inner shaft diameter at the slip joint | 1.37 in | C | S611 |
| `faxle.joint_span` | Axle shaft universal joint, width over the snap ring grooves (Spicer 5-760X, three used) | 2.188 in | B | S612 S717 |
| `faxle.joint_cap_diameter` | Axle shaft universal joint bearing cap diameter | 1.188 in | B | S612 S717 |
| `faxle.side_bearing_bore` | Differential side bearing bore, cone 25590 (45.618 mm) | 1.796 in | B | S717 |
| `faxle.side_bearing_od` | Differential side bearing outside diameter, cup 25523 (82.931 mm) | 3.265 in | B | S717 |
| `faxle.side_bearing_width` | Differential side bearing cone width (25.4 mm) | 1.000 in | B | S717 |
| `faxle.pinion_inner_bearing_od` | Inner (gear end) pinion bearing outside diameter, cup 31520 (76.2 mm). Timken lists a different cup, HM88610, for the same place. | 3.000 in | C | S717 |
| `faxle.pinion_inner_bearing_width` | Inner pinion bearing cup width (23.812 mm) | 0.9375 in | C | S717 |
| `faxle.pinion_outer_bearing_bore` | Outer (flange end) pinion bearing bore, cone 02872 (28.575 mm) | 1.125 in | B | S717 |
| `faxle.pinion_outer_bearing_width` | Outer pinion bearing cone width (22.225 mm) | 0.875 in | B | S717 |
| `faxle.stub_bearing_bore` | Right stub shaft needle bearing bore (35.60 mm) | 1.402 in | B | S717 |
| `faxle.stub_bearing_od` | Right stub shaft needle bearing outside diameter (57.2 mm) | 2.252 in | B | S717 |
| `faxle.stub_bearing_width` | Right stub shaft needle bearing width (17.7 mm) | 0.697 in | B | S717 |
| `faxle.rotor_diameter` | Rotor outside diameter | 11.72 in | B | S717 |
| `faxle.rotor_thickness` | Rotor thickness, new, in an early printing of Ford's disc brake section (replacement rotors print 1.185 and 1.195 in) | 1.190 in | B | S615 |
| `faxle.rotor_height` | Rotor overall height, hat mounting face to the inboard braking face | 2.704 in | B | S717 |
| `faxle.rotor_centre_hole` | Rotor centre hole | 3.88 in | B | S717 |
| `faxle.rotor_hat_outside_diameter` | Rotor hat outside diameter (186 mm) | 7.32 in | B | S717 |
| `faxle.rotor_hat_inside_diameter` | Rotor hat inside diameter (166 mm) | 6.54 in | B | S717 |
| `faxle.hub_rotor_height` | Hub and rotor assembly overall height (relayed by the reading tool, not quoted) | 7.110 in | C | S612 |
| `faxle.outer_bearing_bore` | Outer wheel bearing bore (LM501349 cone, LM501310 cup) | 1.6250 in | A | S718 S717 |
| `faxle.outer_bearing_od` | Outer wheel bearing cup outside diameter | 2.8910 in | A | S718 S717 |
| `faxle.outer_bearing_width` | Outer wheel bearing assembled width | 0.77 in | A | S718 S717 |
| `faxle.inner_bearing_bore` | Inner wheel bearing bore (LM603049 cone, LM603011 cup) | 1.7812 in | A | S718 S717 |
| `faxle.inner_bearing_od` | Inner wheel bearing cup outside diameter | 3.0625 in | A | S718 S717 |
| `faxle.inner_bearing_width` | Inner wheel bearing assembled width | 0.7812 in | A | S718 S717 |
| `faxle.hub_seal_od` | Hub grease seal outside diameter | 3.307 in | B | S717 |
| `faxle.hub_seal_shaft` | Spindle diameter under the hub grease seal | 2.500 in | B | S717 |
| `faxle.hub_seal_width` | Hub grease seal width | 0.465 in | B | S717 |
| `faxle.spindle_bearing_bore` | Spindle needle bearing bore | 1.3125 in | B | S717 |
| `faxle.spindle_bearing_od` | Spindle needle bearing outside diameter | 1.6250 in | B | S717 |
| `faxle.spindle_bearing_width` | Spindle needle bearing width | 0.6250 in | B | S717 |
| `faxle.spindle_thread_diameter` | Spindle thread, 1-5/8-16 | 1.625 in | B | S717 |
| `faxle.bearing_nut_hex` | One-piece wheel bearing nut, across the hex (catalogued "From 12/85") | 2.5625 in | B | S717 |
| `faxle.bearing_nut_height` | One-piece wheel bearing nut height | 0.78125 in | B | S717 |
| `faxle.spindle_stud_diameter` | Spindle stud in the knuckle, 3/8-24 | 0.375 in | B | S612 |
| `faxle.spindle_stud_length` | Spindle stud length under the head | 1.330 in | B | S612 |
| `faxle.wheel_stud_length` | Front wheel stud length under the head (a replacement stud; Ford's parts catalog prints 1-15/16 in) | 2 in | B | S717 |
| `faxle.caliper_piston_diameter` | Caliper piston diameter | 2.875 in | B | S717 |
| `faxle.pad_inner_width` | Inner pad width | 6.2 in | B | S717 |
| `faxle.pad_inner_thickness` | Inner pad overall thickness | 0.63 in | B | S717 |
| `faxle.pad_outer_width` | Outer pad width | 7.2 in | B | S717 |
| `faxle.pad_outer_thickness` | Outer pad overall thickness | 0.55 in | B | S717 |
| `faxle.spring_outside_diameter` | Coil spring outside diameter (a heavy-duty replacement spring; the standard spring's listing prints no sizes) | 5.440 in | C | S717 |
| `faxle.spring_wire_diameter` | Coil spring wire diameter (same spring) | 0.71 in | C | S717 |
| `faxle.spring_installed_height` | Coil spring installed height (same spring) | 12.13 in | C | S717 |
| `faxle.shock_extended` | Front shock extended length, lower eye to the base of the stem | 14.75 in | B | S717 |
| `faxle.shock_compressed` | Front shock compressed length | 9.625 in | B | S717 |
| `faxle.pivot_bushing_diameter` | Axle pivot bushing diameter | 1.784 in | B | S717 |
| `faxle.drag_link_length` | Drag link, stud centre to the threaded end (the catalogue does not separate 4x2 and 4x4) | 33.800 in | C | S717 |
| `faxle.tie_rod_length` | Tie rod (connecting rod), stud centre to the threaded end (same caveat) | 17.610 in | C | S717 |
| `faxle.rod_end_length` | Outer rod end, stud centre to the threaded end (same caveat) | 5.433 in | C | S717 |
| `faxle.layout.joint_offset` | Wheel mounting face to the centre of the outer universal joint, which is where the king pin axis crosses the shaft | 5.8 in | U | — |
| `faxle.layout.ring_teeth` | Ring gear teeth as drawn (a 3.54 axle) | 46 teeth | U | — |
| `faxle.layout.pinion_teeth` | Drive pinion teeth as drawn | 13 teeth | U | — |
| `faxle.layout.pinion_offset` | Drive pinion centreline above the axle centreline | 1.5 in | U | — |
| `faxle.layout.pinion_joint_span` | Width of the driveshaft joint the pinion flange is drawn for (a 1330 series joint) | 3.625 in | U | — |
| `faxle.layout.tube_diameter` | Axle arm tube outside diameter | 3.0 in | U | — |
| `faxle.layout.left_pivot_offset` | Left axle arm pivot, right of the truck's centre line | 10 in | U | — |
| `faxle.layout.spring_centres` | Distance between the left and right coil spring centres | 41.5 in | U | — |
| `faxle.layout.radius_arm_length` | Radius arm, axle centreline to the frame bracket | 32 in | U | — |
| `faxle.layout.shock_length` | Front shock length between mounts as drawn, between the compressed and extended lengths above | 12.2 in | U | — |

Other estimates. The fasteners this section lists without a size are drawn at these sizes, which are guesses from the torque and the space: axle arm pivot bolts 5/8 in; pivot bracket bolts 1/2 in; carrier bolts 3/8 × 1 in; upper ball joint nut 5/8 in castellated and lower ball joint nut 9/16 in; hub cap screws No. 10 socket head; caliper pins 0.4 in; brake hose bolt 3/8 in; spring upper retainer screw 5/16 in; spring lower retainer nut 1/2 in; shock upper nut 3/8 in and lower bolt 1/2 in; jounce bumper screw 5/16 in; radius arm rear nut 3/4 in, upper stud and lower bolt 3/4 in (the stud's upper thread, which takes the spring's lower retainer nut, 1/2 in), axle bracket screws 5/16 in; steering ball stud nuts 9/16 in castellated; sleeve clamp nuts 5/16 in; lug nuts with a 13/16 in hex, as on the rear axle (the catalogue lists 3/4, 13/16 and 7/8 in nuts for this truck). The bleeder screw is drawn as the 7/16-20 screw one caliper maker lists (S717). Drawn to the sizes Ford's parts catalog prints (S620): the ring gear bolts, the bearing cap bolts, the spindle nuts (plain hex outside), the pinion nut (3/4-16 on a 1-1/2 in washer), the radius arm frame bracket bolt (M12 × 30, with a 19 mm hex that the catalog does not print) and the fill plug (3/4-14 with a square head, drawn 1.05 in over the threads). Where those fasteners sit is not printed: the ten carrier bolts are spaced evenly round the joint with the first at the top centre, their heads on the rear of the carrier's flange and the ratio tag under one of them; the six spindle studs are spaced evenly, the first 30 degrees from the top; the fill plug is in the front of the left arm's pocket, a little below the shaft centreline; the frame bracket bolt and the bracket's two rivet heads are on the plate that runs up the outside of the frame rail. Also estimated: every position along and around the axle that the table does not give, including the heights of both pivots (drawn on the shaft centreline), the left arm passing in front of the right arm's pivot, the caliper at the rear of the rotor and the steering linkage in front of the axle; the shapes of the axle arms, carrier, knuckles, calipers, brackets and radius arms; the hub flange and spindle flange thicknesses; the outer pinion bearing's outside diameter (2.875 in); the inner pinion bearing's bore, drawn at the published pinion shaft diameter; the pinion's splines, drawn just under the outer bearing's bore so that the bearing and the flange pass over them; the pinion flange drawn as a U-bolt flange, without U-bolts; the differential case, its two pinion gears and the tooth counts of the gears inside it; the coil count (7.5 turns); the shock behind the spring on a bracket astride the radius arm; the spring and shock bracket drawn as one plate against the frame rail that carries the spring's upper seat, the shock's upper mount and the jounce bumper; king pin angle drawn without caster or camber; where the steering rods meet and where the Pitman arm's stud is (the Pitman arm itself belongs to the steering gear and is not in this model). Fastener groups without a verified count are left out, and so are their holes: the support arm tab bolts on the carrier, the spring and shock bracket bolts and the shock lower bracket nuts.

### Part tree

```parttree
faxle | Front axle, suspension and steering linkage | - | asset:dana44_ttb
  faxle.arm_lh | Left axle arm | paint_chassis_black
  faxle.arm_rh | Right axle arm | paint_chassis_black
  faxle.pivot_bracket_rh | Right axle pivot bracket | paint_chassis_black
  faxle.diff | Differential | -
    faxle.diff.carrier | Carrier housing | cast_iron
    faxle.diff.case | Differential case | cast_iron_machined
    faxle.diff.ring_gear | Ring gear | steel_machined
    faxle.diff.pinion | Drive pinion | steel_machined
    faxle.diff.pinion_bearings | Drive pinion bearings and seal (not itemised in any source read) | steel_machined
    faxle.diff.yoke | Pinion flange | steel_machined
    faxle.diff.bearing_cap_{lh,rh} | {Left,Right} bearing cap | cast_iron_machined
    faxle.diff.side_bearing_{lh,rh} | {Left,Right} side bearing and shims | steel_machined
    faxle.diff.gear_set | Differential side gears, pinion gears and shaft (not itemised in any source read) | steel_machined
    faxle.diff.stub_shaft | Right slip yoke and stub shaft | steel_machined
    faxle.diff.stub_snap_ring | Stub shaft snap ring | steel_black_oxide
    faxle.diff.stub_bearing | Stub shaft needle bearing and seal | steel_machined
    faxle.diff.shaft_boot | Right axle shaft slip joint boot | rubber_black
    faxle.diff.shaft_boot_clamp | Boot clamp, crimped | steel_stamped | x2
    faxle.diff.fill_plug | Filler plug | zinc_plated | threaded
    faxle.diff.vent | Vent fitting and tube | rubber_black
  faxle.{lh,rh} | {Left,Right} front wheel end | -
    faxle.{lh,rh}.wheel | Wheel and tire | paint_argent
    faxle.{lh,rh}.hub_cap | Locking hub cap | aluminum_machined
    faxle.{lh,rh}.shaft_snap_ring | Axle shaft snap ring | steel_black_oxide
    faxle.{lh,rh}.lock_ring | Hub lock ring | steel_black_oxide
    faxle.{lh,rh}.hub_body | Locking hub body | steel_machined
    faxle.{lh,rh}.outer_bearing | Outer wheel bearing | steel_machined
    faxle.{lh,rh}.hub_rotor | Hub and rotor | cast_iron_machined
    faxle.{lh,rh}.inner_bearing | Inner wheel bearing | steel_machined
    faxle.{lh,rh}.grease_seal | Hub grease seal | rubber_black
    faxle.{lh,rh}.caliper | Brake caliper | cast_iron
    faxle.{lh,rh}.bleeder_screw | Caliper bleeder screw | zinc_plated | threaded
    faxle.{lh,rh}.pad_outer | Outer brake pad | friction_lining
    faxle.{lh,rh}.pad_inner | Inner brake pad and anti-rattle clip | friction_lining
    faxle.{lh,rh}.brake_hose | Brake hose | rubber_black | hose
    faxle.{lh,rh}.spindle | Spindle with needle bearing and seal | steel_machined
    faxle.{lh,rh}.splash_shield | Splash shield | steel_stamped
    faxle.{lh,rh}.axle_shaft | Axle shaft and joint | steel_machined
    faxle.{lh,rh}.shaft_seal_stack | Thrust washer, slinger, V-seal and plastic spacer on the shaft | plastic_black
    faxle.{lh,rh}.knuckle | Steering knuckle | cast_iron
    faxle.{lh,rh}.upper_ball_joint | Upper ball joint | steel_machined
    faxle.{lh,rh}.lower_ball_joint | Lower ball joint | steel_machined
    faxle.{lh,rh}.lower_ball_joint_snap_ring | Lower ball joint snap ring, if fitted | steel_black_oxide
    faxle.{lh,rh}.steering_stop | Steering stop screw and jam nut | zinc_plated
    faxle.{lh,rh}.camber_adjuster | Camber adjuster | steel_machined
    faxle.{lh,rh}.coil_spring | Coil spring | paint_chassis_black
    faxle.{lh,rh}.spring_retainer_upper | Spring upper retainer | steel_stamped
    faxle.{lh,rh}.spring_retainer_lower | Spring lower retainer | steel_stamped
    faxle.{lh,rh}.spring_seat | Lower spring seat and insulator | steel_stamped
    faxle.{lh,rh}.spring_tower | Spring and shock bracket (upper seat) | paint_chassis_black
    faxle.{lh,rh}.jounce_bumper | Jounce bumper | rubber_black
    faxle.{lh,rh}.shock | Shock absorber | paint_chassis_black | unit
    faxle.{lh,rh}.shock_bracket | Shock lower bracket | steel_stamped
    faxle.{lh,rh}.radius_arm | Radius arm | paint_chassis_black
    faxle.{lh,rh}.radius_arm_axle_bracket | Radius arm bracket at the axle tube | steel_stamped
    faxle.{lh,rh}.radius_arm_insulators | Radius arm insulators, spacer and washers | rubber_black
    faxle.{lh,rh}.radius_arm_bracket | Radius arm frame bracket | paint_chassis_black
  faxle.steering | Steering linkage | -
    faxle.steering.drag_link | Drag link | steel_machined
    faxle.steering.tie_rod | Tie rod | steel_machined
    faxle.steering.sleeve_drag | Drag link adjusting sleeve | steel_machined
    faxle.steering.sleeve_tie | Tie rod adjusting sleeve | steel_machined
```

### Fasteners

Quantities on `{lh,rh}` rows are per side.

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `faxle.arm_{lh,rh}.pivot_bolt` | {Left,Right} axle arm pivot bolt and nut | 1 | Not published | 120–150 ft-lb | single | A | S601 S602 S205 | Tighten with the axle at normal ride load. |
| `faxle.pivot_bracket_rh.bolt` | Right pivot bracket to crossmember bolts | 4 | Not published | 77–110 ft-lb | sequence | B | S602 S603 | 1987 factory text and Chilton's 1984–86 row. The two rear bolts are vertical, heads next to the oil pan. |
| `faxle.{lh,rh}.wheel.lug_nut` | {Left,Right} front wheel lug nuts | 5 | 1/2-20, 60 degree cone seat. Ford's hex size not found: one replacement nut listed for the truck has a 13/16 in hex, others 3/4 and 7/8 in. | 90–110 ft-lb | sequence | B | S603 S602 S717 | Chilton's 1986 row. The 1987 factory figure is 100 ft-lb. Clean, dry threads; recheck at 500 miles. |
| `faxle.{lh,rh}.hub_cap.screw` | {Left,Right} hub cap capscrews | 6 | Socket head; key size not published | 40–60 in-lb | any | B | S602 S603 S205 S605 | Disputed: 40–60 in-lb is Chilton's 1986 row and the 1987 factory inch figure; Haynes prints 35–55, the service data 35–53 and 35–45, and Chilton's 1983–85 row 35–55. Do not pack the cap with grease. |
| `faxle.{lh,rh}.hub_rotor.bearing_nut` | {Left,Right} wheel bearing adjusting nut | 1 | One-piece self-locking nut; four-slot spanner | Seat at 50–60 ft-lb while rotating the hub, back off, then 15 ft-lb | single | B | S602 S603 S606 | Disputed: the seat torque prints as 50, 50–60 and 70 ft-lb and the back-off as 45, 60, 90 and 180 degrees. The final 15 ft-lb and 0.000–0.006 in end play are not disputed. Stamped face inboard, key in the spindle keyway. |
| `faxle.{lh,rh}.caliper.pin` | {Left,Right} caliper pins | 2 | Driven pin, not threaded; driven out with a punch of about 7/16 in | No torque: driven fit | any | B | S602 S603 S605 | Use new pins. Tap in from the outboard end until the tabs touch the spindle face. |
| `faxle.{lh,rh}.brake_hose.bolt` | {Left,Right} brake hose to caliper bolt | 1 | Not published | 17–25 ft-lb | single | B | S602 S603 | New copper washer. |
| `faxle.{lh,rh}.spindle.nut` | {Left,Right} spindle-to-knuckle nuts | 6 | 3/8-24 lock nuts on studs in the knuckle (thread from the stud maker's data) | 50–60 ft-lb | any | B | S601 S602 S620 S717 | Disputed. 50–60 is the 1985 and 1987 axle sections; the 1987 wheel section prints 20–30 for the F-150, Chilton 60 and Haynes 35–40. Count: the parts catalog prints 12 studs and 12 lock nuts per axle for the 1986 axle lists, six a side. The 1987 exploded view shows five, and the catalog's lists for earlier axles print 16 per axle. Use new nuts. |
| `faxle.{lh,rh}.knuckle.lower_ball_joint_nut` | {Left,Right} lower ball joint nut | 1 | Not published | 90–110 ft-lb | single | A | S601 S602 | Disputed, the order only: in 1985 both nuts go on finger tight, then the lower to 90–110, then the upper. In 1987 the lower goes to 80 ft-lb, the upper to 100 and on to the cotter pin hole, then the lower to 90–110. New nut. |
| `faxle.{lh,rh}.knuckle.upper_ball_joint_nut` | {Left,Right} upper ball joint nut, castellated, with cotter pin | 1 | Not published | 100 ft-lb minimum, then advance to the next cotter pin hole | single | A | S601 S602 | Never back the nut off to fit the cotter pin. |
| `faxle.{lh,rh}.spring_retainer_upper.screw` | {Left,Right} spring upper retainer screw | 1 | Not published | 13–18 ft-lb | single | B | S601 S602 S603 | One is drawn; the text says "screws". The torque agrees across all three sources. |
| `faxle.{lh,rh}.spring_retainer_lower.nut` | {Left,Right} spring lower retainer nut, inside the coil | 1 | Not published | 70 ft-lb | single | B | S602 S603 S601 | Disputed: 70–100 in Chilton's 1983–86 row and the 1987 suspension section; 30–70 in the 1985 and 1987 axle sections. 70 satisfies both. One is drawn; the text says "nuts". |
| `faxle.{lh,rh}.shock.upper_nut` | {Left,Right} shock upper stud nut | 1 | Not published | 25 ft-lb | single | B | S603 S602 S601 | Disputed: 25–35 in Chilton's 1986 row and the 1987 manual; 15–25 on the 1985 figure. 25 satisfies both. |
| `faxle.{lh,rh}.shock.lower_bolt` | {Left,Right} shock lower bolt and nut | 1 | Not published | 48–60 ft-lb | single | B | S603 S602 S601 | Disputed: 40–60 in Chilton and the 1987 figure and table; 48–65 in the 1985 text and the 1987 spring-installation text. 48–60 satisfies both. Bolt head toward the tire. |
| `faxle.{lh,rh}.shock_bracket.nut` | {Left,Right} shock lower bracket to radius arm | TBD | Not published | 27–37 ft-lb | any | A | S601 S602 | |
| `faxle.{lh,rh}.jounce_bumper.screw` | {Left,Right} jounce bumper screw | 1 | Not published | 18 ft-lb | single | B | S602 S601 | Disputed: 13–18 in the 1987 manual, 18–22 on the 1985 figure. 18 satisfies both. Count as drawn. |
| `faxle.{lh,rh}.spring_tower.bolt` | {Left,Right} spring and shock bracket to frame | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | C | S607 S601 | The parts catalog view for the single-shock truck draws three bolts and three nuts (M10 × 1.5 × 35); the shop manual figures do not agree with each other. Count them on the truck. |
| `faxle.{lh,rh}.radius_arm.rear_nut` | {Left,Right} radius arm rear nut | 1 | Not published | 80–100 ft-lb | single | A | S601 S602 S603 | Disputed, the upper limit only: 80–120 in the 1985 manual and the 1987 text and table; 80–100 on the 1987 figure and in Chilton's 1981–86 row. 80–100 satisfies both. |
| `faxle.{lh,rh}.radius_arm.upper_stud` | {Left,Right} radius arm to axle arm stud | 1 | Not published | 240 ft-lb | single | B | S601 S602 | Disputed: 180–240 ft-lb in the 1985 and 1987 axle sections, 240–260 by hand in the 1987 suspension section. 240 satisfies both. Use a new stud, or clean it and apply thread-locking compound. |
| `faxle.{lh,rh}.radius_arm.lower_bolt` | {Left,Right} radius arm to axle arm lower bolt | 1 | Not published | 180–240 ft-lb | single | B | S601 S602 | Disputed: this is the 1985 and 1987 axle-section figure; the 1987 suspension section prints 320–340 by hand, and the 1985 figure itself carries a second note, "240–260 ft-lb hand torque". Needs the 1986 manual to settle. New bolt, installed in the direction shown in the factory figure. |
| `faxle.{lh,rh}.radius_arm_axle_bracket.screw` | {Left,Right} radius arm bracket to axle tube screws | 2 | Not published | 20–26 ft-lb | any | B | S602 | 1987 factory only. Tightened after the rear nut and before the stud and lower bolt. |
| `faxle.{lh,rh}.radius_arm_bracket.bolt` | {Left,Right} radius arm frame bracket bolts | 1 | M12-1.75 × 30 with nut | 77–110 ft-lb | any | B | S602 S603 S607 | From 12-3-79 each bracket is held to the frame by two rivets and one bolt with a nut: the parts catalog view draws each with its own leader, and the shop manual figure agrees. Earlier brackets used two bolts. The rivets are drawn as part of the bracket, not as fasteners. |
| `faxle.diff.carrier.bolt` | Carrier to left axle arm bolts | 10 | Not published | 30–40 ft-lb | any | B | S601 S602 S603 S620 | New bolts, or clean them and apply thread-locking compound. Work round in one direction on two guide pins. One bolt holds the ratio tag. Count: the parts catalog lists ten of one carrier bolt and two of a second, and the 1985 exploded view draws ten holes in this joint. Where the other two go is not printed. The rating is for the count; the torque is Ford's. |
| `faxle.diff.carrier.support_bolt` | Support arm tab bolts to the carrier | TBD | Not published | 85–100 ft-lb | any | B | S602 S603 S620 | 1987 factory and Chilton. The parts catalog lists two carrier bolts under a second part number, which may be these; it does not say. |
| `faxle.diff.bearing_cap_{lh,rh}.bolt` | {Left,Right} differential bearing cap bolts | 2 | 1/2-13 × 2-1/4 in | 80–90 ft-lb | any | A | S601 S602 S620 | Caps are marked to the carrier and are not interchangeable. The parts catalog lists four bolts per axle, which is two for each of the two caps. |
| `faxle.diff.ring_gear.bolt` | Ring gear bolts | 10 | 3/8-24 × 15/16 in | 50–60 ft-lb | any | A | S601 S602 S620 S717 | Disputed, the lower limit only: the 1985 manual prints 45–60 in two places and 50–60 in a third; 1987 prints 50–60. 50–60 satisfies both. New bolts, tightened alternately and evenly. Ten in the parts catalog and in the axle maker's data for the ring gear and case. |
| `faxle.diff.yoke.nut` | Pinion nut and washer | 1 | 3/4-16, with a washer 3/4 in inside, 1-1/2 in outside and 1/8 in thick | 200–220 ft-lb | single | A | S601 S602 S205 S620 | New nut. |
| `faxle.steering.drag_link.stud_nut` | Drag link ball stud nuts, castellated, with cotter pins | 2 | Not published | 52–74 ft-lb | any | B | S603 S602 | Disputed: 50–75 in Chilton's 1980–86 row, 52–74 in the 1987 manual. 52–74 satisfies both. At the Pitman arm and the right knuckle. Seat the studs in the tapers first; new cotter pins. |
| `faxle.steering.tie_rod.stud_nut` | Tie rod ball stud nuts, castellated, with cotter pins | 2 | Not published | 50–75 ft-lb | any | B | S603 S602 | At the drag link and the left knuckle. |
| `faxle.steering.sleeve_{drag,tie}.clamp_nut` | Adjusting sleeve clamp nuts, {drag link,tie rod} | 2 | Not published | 30–42 ft-lb | any | B | S603 S602 | Clamps positioned within 45 degrees of the factory figure. |

```seq
group: faxle.pivot_bracket_rh.bolt
positions: 1 and 2 are the forward bolts; 3 and 4 are the rear vertical bolts through the top of the crossmember
tighten: 1, 2, 3, 4
steps: Forward two first | Then the rear two
```

```seq
group: faxle.{lh,rh}.wheel.lug_nut
positions: numbered clockwise from the top stud
tighten: 1, 3, 5, 2, 4
steps: Snug in this star order | Final torque in the same order with the wheel on the ground
```

Threaded parts:

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `faxle.diff.fill_plug` | 3/4-14, square head | 20–30 ft-lb | B | S205 S620 | Thread and head from the parts catalog. Torque from Haynes only. |
| `faxle.{lh,rh}.bleeder_screw` | 7/16-20 on a replacement caliper listed for the truck; Ford's own figure not found | No published torque | B | S717 | {Left,Right} caliper. No torque is printed in any source read. |

### Procedures

Condensed from the 1987 factory text unless noted (S602); Chilton's 1986 procedures match (S603).

**Locking hub:** remove the six capscrews and the cap; the snap ring on the axle shaft; the lock ring in the hub groove; then the hub body (two capscrews can be used to pull it).

**Wheel bearing adjustment, one-piece nut:** hub lock off; with the spanner pushed in to release the locking splines, seat the nut while rotating the hub; back off; retighten to 15 ft-lb; end play 0.000–0.006 in.

**Caliper and pads:**

1. Siphon some fluid from the master cylinder. Wheel off.
2. Bottom the piston with a C-clamp on the caliper.
3. Tap the upper pin inboard until its tabs touch the spindle face; compress the outboard end with pliers while prying behind the tabs; drive the pin out with a punch. Repeat for the lower pin.
4. Lift the caliper off and support it. Do not hang it by the hose.
5. Remove the outer pad, the anti-rattle clip and the inner pad.

**Hub and rotor:** caliper off and wired up, locking hub off, adjusting nut off, then slide the hub and rotor off the spindle with the outer bearing. The inner bearing and seal come out of the hub afterwards.

**Spindle and axle shafts:**

1. Remove the spindle nuts, tap the spindle free of the knuckle studs, remove the splash shield.
2. Left side: pull the shaft and joint out of the carrier through the knuckle. (Chilton's wording. The 1987 Ford text prints "right side" for this step and then describes the right side again.)
3. Right side: cut the boot clamps, slide the boot back and pull the shaft off the stub shaft splines. The splines are phased and only go together one way.

**Knuckle and ball joints** (S601): free the tie rod or drag link stud; remove the upper cotter pin; loosen both ball joint nuts, remove the top nut, strike the top stud to free the knuckle, then remove and discard the bottom nut. Note which way the camber adjuster's arrow points. Press the lower joint out first, and install it first.

**Coil spring** (S603 S602):

1. Remove the shock lower bolt.
2. Remove the spring lower retainer nut from inside the coil, and the upper retainer screw.
3. Stands under the frame rails; lower the axle on a jack until the spring is free. Do not let the axle hang by the brake hose.

**Radius arm:** shock lower bolt out; spring lower retainer nut off; loosen the axle pivot bolt; remove the rear nut, spacer and insulator; let the axle move forward; remove the two bracket screws at the axle tube, then the stud and lower bolt. On installation tighten in this order: rear nut, bracket screws, lower bolt and stud, spring retainers, pivot bolt at ride load, shock.

**Complete axle** (S601): wheels and calipers off; springs out; shocks disconnected; radius arm stud and bolt out; vent tube off and the fitting replaced by a 1/8 in pipe plug; right pivot bolt out and the right arm removed, pulling its shaft from the slip yoke; then the left pivot bolt and the left arm with the carrier. The printed procedure does not mention the front driveshaft or the steering linkage. The separate carrier procedure starts by disconnecting the driveshaft, and the knuckle procedure covers freeing the tie rod.

**Carrier and right stub shaft:** driveshaft off the flange; both spindles and shafts out; support the carrier, remove its bolts and separate it from the axle arm (this is how the axle is drained); turn the stub shaft until the open side of the snap ring shows, remove the ring and pull the stub shaft. On installation apply RTV and fit the carrier within five minutes.

## Rear axle, drum brakes and leaf springs (Ford 8.8)

The axle data comes from the Ford shop manual section for the 8.8 inch integral carrier axle (S701) and the Ford Master Parts Catalog (S703). One page of that section carries the footer "REV: AUG. 85", which is 1986 model-year timing; the section is headed "Applies to E-250 – E-350, F-150 – F-250 and Bronco (4x2)" and its driveshaft steps describe the 4x2 layout. **The rear suspension torques are Chilton and Haynes values only**: Ford's rear suspension section could not be read. No source prints a wrench size.

### Specifications

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Axle | Ford 8.8 in ring gear, semi-floating, cast centre section with two pressed-in steel tubes and a stamped rear cover; open two-pinion differential | A | S701 S703 |
| Cover seal | Silicone bead 1/8 to 3/16 in wide on the housing face inside the bolt holes; no gasket. Fit the cover within 15 minutes. | A | S701 S703 |
| Drain | No drain plug. The axle is drained by removing the cover. | A | S701 |
| Filler plug | 1/2-14 magnetic plug. Position read from a factory illustration (C): the front face of the centre casting, beside the pinion nose; which side of the pinion was not recorded. | A | S701 S703 |
| Lubricant | Hypoid gear lubricant SAE 90 (Ford E0AZ-19580-A), filled to the bottom of the filler hole. Chilton prints 1/2 in below the hole. | A | S701 S705 S603 |
| Capacity | 5.5 US pt. An older general table prints 6.5 pt for every Ford axle. Fill to the level given below. | A | S702 S206 S205 S704 |
| Ring gear backlash | 0.008–0.015 in (0.012–0.015 preferred); 0.004 in maximum variation | A | S701 S702 |
| Pinion bearing preload | 8–14 in-lb with the original bearings (every source); 16–29 in-lb with new bearings (the 8.8 section and Chilton; the limited-slip section's table and the 1986 service data print 17–27) | A | S701 S702 S206 S603 |
| Side bearing shims | Start with 0.265 in on the left; after setting backlash add 0.006 in to each side for preload | A | S701 |
| Axle shafts | 31 splines, flange with 5 wheel studs. Right shaft 31-1/16 in, left shaft 33-7/32 in (catalog dimension A) for axle tags WDR-A to -G, 800A, 804P, 806A, 808A and 810P. Tags WDR-J, 364A and 364B take different shafts, also 31-spline; read the tag. | A | S703 |
| Axle shaft retention | C-lock on the inner end of each shaft, seated in a counterbore in the side gear, with an O-ring under it in the shaft groove | A | S701 S703 |
| Pinion flange | Half-round (U-bolt) type, 1330 joint size | A | S703 |
| Ring and pinion ratios catalogued | 2.47, 2.73, 3.08, 3.55, 3.73; which this truck has is on the tag under a cover bolt | A | S703 S701 |
| Vent | A hollow vent fitting passes through the brake junction block and threads into the housing, so it also holds the junction block on. Left axle tube. The catalog also draws a version without the vent valve, where a plain bolt holds the junction block. | A | S701 S703 S709 |
| Housing width, tube diameter, spring seat spacing | No width is printed for an F-150 8.8; the model takes the width over the axle shaft flange faces from the two shaft lengths (see the layout table). A 3.25 in tube is printed for 31-spline 8.8 axles in general, and the U-bolts listed for this truck are 3-1/4 in inside. Spring seat spacing was not found. | C | S720 S717 |
| Rear brake | 11 × 2-1/4 in Bendix, self-adjusting | A | S706 |
| Drum inside diameter | 11.03 in new; 11.09 in maximum after machining | B | S603 S206 |
| Wheel cylinder | 15/16 in bore, one bleeder screw | A | S706 |
| Drum retention | The drum slides over the axle flange studs and is held by push-on spring retainers; the wheel clamps it | A | S701 S603 |
| Rear anti-lock | Not fitted in 1986. The catalog lists the speed sensor ring only for 1987-on axles, the 1985–86 factory view shows no sensor, and a specialist page dates Ford's first use to 1987. | B | S703 S701 S714 |
| Rear brake lines | One flexible hose from the frame to the junction block on the axle, then a steel tube along each axle tube to its wheel cylinder | A | S701 S709 |
| Spring layout | Spring over the axle with a spacer block between spring and axle seat. Two U-bolts per side pass under the tube and up through a plate on top of the spring. Fixed eye in a frame hanger at the front; shackle at the rear. | A | S707 |
| Overload (auxiliary) leaf | Ford E3TZ 5588-A, 1983–86 F-150 4WD. Stacked on top of the main pack with a spacer and clamped by the same U-bolts. Its ends are free and sit under pads on frame-mounted brackets; the 1985 figure draws two per side, one over each end of the leaf. | A | S707 S723 |
| Leaf count, spring width | Ford's size chart prints 3 in wide, 25 in and 31 in from the centre bolt to the eyes and four leaves (three of 5/16 in over one of 5/8 or 19/32 in) for the F-150 4x4 springs read, including two of the 1986 spring codes. Replacement springs are listed the same way, three first-stage leaves over one second-stage leaf, short end at the fixed front eye. Since March 1981 the catalog picks the spring by the code on the door label, so this truck's own spring was not identified. | B | S722 S719 S707 |
| Drum | Composite drum, a cast iron ring on a stamped steel face, without cooling fins. Two rear drums are catalogued for 1986: centre hole 2.87 in and 3.45 in. The 1983–86 axle shaft has a 2.774 in pilot, so it takes the 2.87 in drum (Ford D6TZ-1126-A, E4TZ-1126-B). | B | S717 |
| Rear shocks | Lower eye bolted to a bracket on the axle; upper stud through a frame bracket, with one nut and a dished washer. The 1985 figure draws one side only: its shock stands ahead of the axle with the top leaning forward. Two replacement shocks are listed with an eye at the top instead of a stud. Whether the two sides are staggered was not found. | A | S707 S723 S717 |
| Wheel | 15 × 6.0 steel disc, 5 holes on a 5.50 in bolt circle (Ford E7TZ 1015-C) | A | S708 |
| Wheel studs | 1/2-20 (Chilton's wheel figure and the 1987 manual; Haynes prints only "1/2-inch") | B | S603 S602 S205 |

### Layout the model is built on

The rear axle model is built outward from published figures: Ford's two axle shaft lengths, ring gear and brake sizes, the bearing maker's dimensions for the bearings Ford's catalog lists, and the part makers' data for the drum, seals, studs, springs, U-bolts and shocks sold for this truck. Replacement-part figures are good for drawing to scale; they are not Ford tolerances. **Rows rated U are estimates made so that the axle can be drawn in proportion; they are not specifications and must not be used for machining or parts selection.** Finer shape details live in the builder modules under `blender/assets/rear_axle/` and are estimates throughout.

The rear axle datum is the axle shaft centreline, midway between the two axle shaft flange faces. The model is drawn at ride height, so the brackets that stay on the frame (spring hangers, shackle brackets, overload leaf brackets, shock brackets, axle bumpers) sit where the frame would hold them.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `raxle.ring_gear_diameter` | Ring gear outside diameter | 8.8 in | A | S701 S703 |
| `raxle.cross_shaft_diameter` | Differential pinion shaft diameter. The two axle shafts butt against it, so the width over the axle shaft flange faces is drawn as the two shaft lengths plus this figure: 65.03 in | 0.750 in | B | S717 |
| `raxle.shaft_splines` | Axle shaft splines | 31 teeth | A | S703 |
| `raxle.shaft_spline_diameter` | Axle shaft diameter at the splines (printed for 31-spline 8.8 axles in general) | 1.32 in | C | S720 |
| `raxle.shaft_pilot_diameter` | Brake drum pilot on the axle shaft flange, 1983–86 shaft | 2.774 in | B | S717 |
| `raxle.shaft_bearing_diameter` | Axle shaft diameter at the wheel bearing and seal | 1.619 in | B | S717 |
| `raxle.wheel_bearing_od` | Wheel bearing outside diameter | 2.532 in | B | S717 |
| `raxle.wheel_bearing_width` | Wheel bearing width | 0.823 in | B | S717 |
| `raxle.axle_seal_od` | Axle seal outside diameter | 2.580 in | B | S717 |
| `raxle.axle_seal_width` | Axle seal width | 0.500 in | B | S717 |
| `raxle.wheel_stud_length` | Rear wheel stud length under the head | 1.813 in | B | S717 |
| `raxle.side_bearing_bore` | Differential side bearing bore (LM603049 cone, LM603012 cup) | 1.7812 in | A | S718 S703 |
| `raxle.side_bearing_od` | Differential side bearing cup outside diameter | 3.0625 in | A | S718 S703 |
| `raxle.side_bearing_width` | Differential side bearing assembled width | 0.8437 in | A | S718 S703 |
| `raxle.pinion_rear_bearing_bore` | Rear (gear end) pinion bearing bore (M802048 cone, M802011 cup) | 1.6250 in | A | S718 S703 |
| `raxle.pinion_rear_bearing_od` | Rear pinion bearing cup outside diameter | 3.2500 in | A | S718 S703 |
| `raxle.pinion_rear_bearing_width` | Rear pinion bearing assembled width | 1.0450 in | A | S718 S703 |
| `raxle.pinion_front_bearing_bore` | Front (flange end) pinion bearing bore (M88048 cone, M88010 cup) | 1.3125 in | A | S718 S703 |
| `raxle.pinion_front_bearing_od` | Front pinion bearing cup outside diameter | 2.6875 in | A | S718 S703 |
| `raxle.pinion_front_bearing_width` | Front pinion bearing assembled width | 0.875 in | A | S718 S703 |
| `raxle.pinion_splines` | Drive pinion splines at the flange. Three yoke makers and one specialist page say 30; two gear-set listings say 28. | 30 teeth | C | S717 S720 |
| `raxle.tube_diameter` | Axle tube outside diameter (printed for 31-spline 8.8 axles in general; the U-bolts catalogued for this truck are 3-1/4 in inside) | 3.25 in | C | S720 S717 |
| `raxle.shoe_width` | Brake shoe width | 2.25 in | A | S706 |
| `raxle.drum_outside_diameter` | Drum outside diameter (replacement drum for the 1983–86 shaft; other makers print 12.75 in) | 12.72 in | B | S717 |
| `raxle.drum_height` | Drum overall height, face to open edge | 3.63 in | B | S717 |
| `raxle.drum_surface_width` | Drum braking surface width | 2.8 in | B | S717 |
| `raxle.drum_centre_hole` | Drum centre hole | 2.87 in | B | S717 |
| `raxle.spring_width` | Leaf spring width, 4x4 | 3 in | B | S719 S707 |
| `raxle.spring_front` | Main leaf, centre bolt to the front (fixed) eye: Ford's size chart and every replacement spring listed for a 1980–96 F-150 4x4 | 25 in | B | S722 S719 |
| `raxle.spring_rear` | Main leaf, centre bolt to the rear (shackle) eye, on every row of Ford's size chart that was read. One replacement spring is listed at 32 in. Which spring the truck carries is on its door label. | 31 in | B | S722 S719 |
| `raxle.leaf_thickness` | Thickness of each of the three first-stage leaves (5/16 in on Ford's chart rows; 0.307 in on a replacement spring) | 0.3125 in | B | S722 S719 |
| `raxle.second_stage_thickness` | Thickness of the single second-stage leaf at the bottom of the pack (5/8 in on two of Ford's chart rows, 19/32 in on a third) | 0.625 in | B | S722 S719 |
| `raxle.u_bolt_diameter` | Spring U-bolt rod diameter (9/16-18 thread, 3-1/4 in inside, round bend) | 0.5625 in | B | S717 |
| `raxle.shock_extended` | Rear shock extended length, between mounts (a second maker prints 23.7 in) | 24.63 in | B | S717 |
| `raxle.shock_compressed` | Rear shock compressed length (a second maker prints 13.98 in) | 14.97 in | B | S717 |
| `raxle.layout.pinion_offset` | Drive pinion centreline below the axle centreline (1.50 in is printed for the Ranger and Explorer 8.8) | 1.5 in | U | — |
| `raxle.layout.ring_teeth` | Ring gear teeth as drawn. The truck's ratio is on the axle tag; the model shows a 3.55 axle | 39 teeth | U | — |
| `raxle.layout.pinion_teeth` | Drive pinion teeth as drawn | 11 teeth | U | — |
| `raxle.layout.brake_offset` | Housing end flange face to the axle shaft flange face | 2.36 in | U | — |
| `raxle.layout.flange_diameter` | Axle shaft flange outside diameter | 6.6 in | U | — |
| `raxle.layout.spring_centres` | Distance between the left and right spring centres | 41 in | U | — |
| `raxle.layout.spacer_block_height` | Spring spacer block height | 2 in | U | — |
| `truck.layout.wheel_offset` | Wheel mounting face outboard of the rim centre | 0.5 in | U | — |
| `truck.layout.wheel_centre_bore` | Wheel centre hole (it has to pass the 3.88 in front hub pilot) | 4.0 in | U | — |

Other estimates in the rear axle model, none of them published: the shape and wall thickness of the centre casting and its 5.15 in cavity; the ring gear's 6.5 in bolt circle; the positions of the ten cover bolts, spaced evenly round an outline 10.6 in wide and 10.3 in high; the fill plug drawn to the left of the pinion nose with a square socket; the junction block and vent 8.7 in left of the differential centre on the left tube, and the route of both brake tubes; the four-stud pattern that holds each backing plate (2.8 × 3.4 in) and the 13.0 in backing plate; everything inside the brake except the shoe width and the drum; which three studs carry the drum retainers (drawn on the top stud and on the third and fourth, counted clockwise); the spring's shape at ride height (a 300 in radius), the lengths of the leaves below the main leaf, the 0.70 in eye bore, the 3.6 in shackle, the 0.50 in overload leaf on a 0.55 in spacer and the two overload brackets per side; both shocks drawn ahead of the axle, as the 1985 figure draws the one side it shows, 17.0 in between mounts (the published range is 14.97 to 24.63 in), the upper stud on a shelf that reaches through the rail's open side, just under its top flange, to a tab on the web (drawn so the bracket clears the box floor); the shape of every bracket. Fasteners whose thread is not printed are drawn at these sizes: differential pinion shaft lock bolt 5/16 × 1-1/4, front spring eye bolt 9/16 × 5 (the size the catalogue prints for the shackle bolts), shock upper stud nut 3/8, shock lower bolt 1/2 × 2-3/4, axle bumper stud nut 3/8. Lug nuts are drawn with a 13/16 in hex, the size of one replacement nut listed for the truck; nuts with 3/4 and 7/8 in hexes are listed too. The spring U-bolt nuts (9/16-18) and shackle bolts (9/16 × 5) are the part makers' sizes.

### Part tree

```parttree
raxle | Rear axle, brakes and suspension | - | asset:ford_88_rear
  raxle.housing | Axle housing | paint_chassis_black
  raxle.cover | Rear cover, stamped | steel_stamped
  raxle.fill_plug | Filler plug, magnetic | zinc_plated | threaded
  raxle.junction_block | Brake junction block | brass
  raxle.brake_hose | Rear brake hose | rubber_black | hose
  raxle.diff | Differential | -
    raxle.diff.pinion_shaft | Differential pinion shaft | steel_machined
    raxle.diff.pinion_gear | Differential pinion gear and thrust washer | steel_machined | x2
    raxle.diff.side_gear | Side gear and thrust washer | steel_machined | x2
    raxle.diff.case | Differential case | cast_iron_machined
    raxle.diff.ring_gear | Ring gear | steel_machined
    raxle.diff.bearing_cap_{lh,rh} | {Left,Right} bearing cap | cast_iron_machined
    raxle.diff.bearing_{lh,rh} | {Left,Right} side bearing and cup | steel_machined
    raxle.diff.shim_{lh,rh} | {Left,Right} side bearing shim | steel_machined
  raxle.pinion | Drive pinion | -
    raxle.pinion.flange | Pinion flange | steel_machined
    raxle.pinion.seal | Pinion seal | rubber_black
    raxle.pinion.slinger | Oil slinger | steel_stamped
    raxle.pinion.front_bearing | Front pinion bearing and cup | steel_machined
    raxle.pinion.spacer | Collapsible spacer | steel_machined
    raxle.pinion.gear | Drive pinion | steel_machined
    raxle.pinion.rear_bearing | Rear pinion bearing and cup | steel_machined
    raxle.pinion.shim | Pinion locating shim | steel_machined
  raxle.{lh,rh} | {Left,Right} rear wheel end | -
    raxle.{lh,rh}.wheel | Wheel and tire | paint_argent
    raxle.{lh,rh}.drum | Brake drum | cast_iron_machined
    raxle.{lh,rh}.axle_shaft | Axle shaft | steel_machined
    raxle.{lh,rh}.c_lock | Axle shaft C-lock and O-ring | steel_black_oxide
    raxle.{lh,rh}.wheel_bearing | Wheel bearing | steel_machined
    raxle.{lh,rh}.axle_seal | Axle seal | rubber_black
    raxle.{lh,rh}.shoe_primary | Primary brake shoe | friction_lining
    raxle.{lh,rh}.shoe_secondary | Secondary brake shoe | friction_lining
    raxle.{lh,rh}.spring_primary | Primary retracting spring (red) | steel_black_oxide
    raxle.{lh,rh}.spring_secondary | Secondary retracting spring (black) | steel_black_oxide
    raxle.{lh,rh}.anchor_plate | Anchor pin plate | steel_stamped
    raxle.{lh,rh}.hold_down | Hold-down pin, spring and cups | steel_black_oxide | x2
    raxle.{lh,rh}.cylinder_link | Wheel cylinder link | steel_machined | x2
    raxle.{lh,rh}.adjuster | Adjusting screw assembly | zinc_plated
    raxle.{lh,rh}.adjuster_spring | Adjusting screw spring (blue) | steel_black_oxide
    raxle.{lh,rh}.adjuster_lever | Adjusting lever, cable and guide | zinc_plated
    raxle.{lh,rh}.parking_lever | Parking brake lever | steel_stamped
    raxle.{lh,rh}.parking_lever_retainer | Parking lever pin retainer and spring washer | steel_black_oxide
    raxle.{lh,rh}.parking_spring_retainer | Parking brake link spring retainer | steel_stamped
    raxle.{lh,rh}.adjusting_hole_cover | Adjusting hole cover | rubber_black
    raxle.{lh,rh}.parking_strut | Parking brake link and spring | steel_stamped
    raxle.{lh,rh}.wheel_cylinder | Wheel cylinder | cast_iron
    raxle.{lh,rh}.brake_tube | Brake tube, junction block to wheel cylinder | steel_machined
    raxle.{lh,rh}.backing_plate | Backing plate | paint_chassis_black
    raxle.{lh,rh}.spring_plate | U-bolt plate | steel_stamped
    raxle.{lh,rh}.u_bolt | Spring U-bolt | steel_black_oxide | x2
    raxle.{lh,rh}.aux_spring | Overload (auxiliary) leaf and spacer | paint_chassis_black
    raxle.{lh,rh}.leaf_spring | Main leaf spring pack | paint_chassis_black
    raxle.{lh,rh}.spacer_block | Spring spacer block | cast_iron
    raxle.{lh,rh}.shackle | Rear shackle | paint_chassis_black
    raxle.{lh,rh}.front_hanger | Front spring hanger | paint_chassis_black
    raxle.{lh,rh}.rear_bracket | Rear shackle bracket | paint_chassis_black
    raxle.{lh,rh}.aux_bracket | Overload leaf frame brackets and pads (count per side not printed) | paint_chassis_black
    raxle.{lh,rh}.shock_bracket | Shock upper frame bracket | paint_chassis_black
    raxle.{lh,rh}.axle_bumper | Axle bumper | rubber_black
    raxle.{lh,rh}.shock | Shock absorber | paint_chassis_black | unit
```

### Fasteners

Quantities on `{lh,rh}` rows are per side.

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `raxle.cover.bolt` | Rear cover bolts | 10 | 5/16-18 × 5/8 in, self-locking | 25–35 ft-lb | any | A | S701 S703 | Tighten cross-wise. One bolt holds the ratio tag. |
| `raxle.diff.pinion_shaft.lock_bolt` | Differential pinion shaft lock bolt | 1 | Thread not published | 15–22 ft-lb | single | A | S701 S702 S703 S206 S205 S603 | Disputed: 15–30 in the 8.8 section, the limited-slip section, the 1986 service data and Haynes; 15–22 in Chilton. 15–22 satisfies both. Thread-locking compound on the threads. |
| `raxle.diff.bearing_cap_{lh,rh}.bolt` | {Left,Right} differential bearing cap bolts | 2 | 1/2-13 × 2-1/8 in, self-locking (size cross-referenced from another axle list in the same catalog) | 70–80 ft-lb | any | B | S701 S702 S703 S206 | Disputed: 70–85 in both Ford sections and the service data's table; the service data's overhaul text prints 70–80. 70–80 satisfies both. The torque is A; the count is read from the factory illustrations and the thread is cross-referenced, which makes the row B. Caps are not interchangeable; the cast triangle points outboard. |
| `raxle.diff.ring_gear.bolt` | Ring gear bolts | 10 | 7/16-20 × 3/4 in, self-locking | 70–85 ft-lb | any | A | S701 S702 S703 | Thread-locking compound. |
| `raxle.pinion.flange.nut` | Pinion nut | 1 | 3/4-20 locknut | 160 ft-lb minimum, then on until the bearing preload is met | single | A | S701 S703 S702 S206 S603 | Disputed: 160 ft-lb minimum in the 8.8 section, the service data and Chilton; the limited-slip section's table, for older axle tags, prints 140. 160 satisfies both. Never back the nut off to reduce preload; fit a new collapsible spacer and nut instead. |
| `raxle.junction_block.vent_fitting` | Axle vent fitting (holds the junction block) | 1 | 7/16-20 × 2-1/32 in in the catalog row, which does not name the 8.8 | No published torque | single | B | S701 S709 | |
| `raxle.{lh,rh}.wheel.lug_nut` | {Left,Right} rear wheel lug nuts | 5 | 1/2-20, 60 degree cone seat. Ford's hex size not found: one replacement nut listed for the truck has a 13/16 in hex, others 3/4 and 7/8 in. | 90–110 ft-lb | sequence | B | S603 S206 S205 S717 | Chilton's 1986 row. The repair database and Haynes say 100. Coned ends inward; clean, dry threads. |
| `raxle.{lh,rh}.drum.retainer` | {Left,Right} drum push-on retainers | 3 | Push-on spring retainer on a wheel stud | No torque: push-on retainer | any | B | S701 S603 S721 | Three per drum in an earlier printing of Ford's drum brake section, which covers the F-150 4x4; the 1985–86 axle section gives no count. Which three studs carry them is not printed. |
| `raxle.{lh,rh}.wheel_cylinder.bolt` | {Left,Right} wheel cylinder bolts and lockwashers | 2 | 5/16-18 × 1/2 in | 10–20 ft-lb | any | B | S706 S205 S603 | Count and thread from the parts catalog (four per vehicle); torque from Haynes only. Chilton's text says "attaching bolt", singular. |
| `raxle.{lh,rh}.backing_plate.nut` | {Left,Right} backing plate nuts | 4 | 3/8-24 (one catalog list prints 3/8-20, superseded) | 20–40 ft-lb | any | A | S701 S702 S706 | The backing plate comes off only after the axle shaft is out. No gasket. |
| `raxle.{lh,rh}.spring_plate.nut` | {Left,Right} spring U-bolt nuts | 4 | 9/16-18 on the replacement U-bolts listed for this truck (9/16 in rod, 3-1/4 in inside, round bend); Ford's own size not found | 75–100 ft-lb | any | B | S707 S603 S206 S205 S717 | Disputed: 75–115 in Chilton's 1984–86 row and the 1986 service data; 75–100 in Haynes, whose one row covers 1980–95. 75–100 satisfies both. Final torque with the truck on the ground. |
| `raxle.{lh,rh}.leaf_spring.front_bolt` | {Left,Right} spring front eye bolt and nut | 1 | Not published | 150–200 ft-lb | single | B | S707 S603 S205 | Disputed: 150–200 in Chilton's 1982–86 row, 150–210 in Haynes. 150–200 satisfies both. |
| `raxle.{lh,rh}.shackle.spring_bolt` | {Left,Right} shackle to spring eye bolt and nut | 1 | 9/16 × 5 in, 13/16 in hex, on the replacement bolt listed for this position; Ford's own size not found | 75–115 ft-lb | single | B | S707 S603 S205 S717 | Bolt head facing outward. |
| `raxle.{lh,rh}.shackle.frame_bolt` | {Left,Right} shackle to frame bracket bolt and nut | 1 | 9/16 × 5 in, 13/16 in hex, on the replacement bolt listed for this position; Ford's own size not found | 75–115 ft-lb | single | B | S707 S603 S205 S717 | |
| `raxle.{lh,rh}.shock.upper_nut` | {Left,Right} rear shock upper stud nut | 1 | Not published | 40–60 ft-lb | single | B | S707 S603 S205 | Disputed: 40–65 in Chilton's 1981–86 row, 40–60 in Haynes. 40–60 satisfies both. |
| `raxle.{lh,rh}.shock.lower_bolt` | {Left,Right} rear shock lower bolt and nut | 1 | Not published | 52–60 ft-lb | single | B | S707 S603 S206 S205 | Disputed: 40–60 in Chilton, 40–64 in the 1986 service data, 52–74 in Haynes. 52–60 satisfies all three. |
| `raxle.{lh,rh}.aux_bracket.bolt` | {Left,Right} overload leaf bracket bolts | TBD | Ford N801176-S; thread not published. The hosting site's own note says M10 × 1.5 flange head, which is not Ford print. | Standard Grade 5/8 fastener torque by diameter | any | C | S707 S723 | The catalog gives part numbers only. The 1985 figure draws two fastener positions in each bracket and shows a rivet in one. |
| `raxle.{lh,rh}.axle_bumper.nut` | {Left,Right} axle bumper to frame | 1 | Not published | 20–30 ft-lb | any | B | S707 S603 S723 | One nut on the bumper's own stud, above the frame rail's lower flange, in each bumper view of the 1985 rear suspension figure, which prints 19–30 ft-lb. |
| `raxle.{lh,rh}.front_hanger.bolt` | {Left,Right} front hanger to frame | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | S707 S723 | The catalog gives part numbers only. The 1985 figure draws the hanger riveted to the frame, three heads visible; a replacement hanger is sold with four bolts. Riveted or bolted on this truck was not found. |

```seq
group: raxle.{lh,rh}.wheel.lug_nut
positions: numbered clockwise from the top stud
tighten: 1, 3, 5, 2, 4
steps: Snug in this star order | Final torque in the same order with the wheel on the ground
```

Threaded parts:

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `raxle.fill_plug` | 1/2-14; drive not published | 25–30 ft-lb | A | S701 S702 S703 | Disputed: the 8.8 section text prints 25–50 and Ford's specification table 15–30. 25–30 satisfies both. |

### Procedures

**Cover and fluid** (S701):

1. Clean around the cover. Loosen the ten bolts, let the oil drain, then remove the cover.
2. Clean both sealing faces. Run a 1/8 to 3/16 in silicone bead on the housing face inside the bolt holes and fit the cover within 15 minutes; 25–35 ft-lb cross-wise.
3. Fill to the bottom of the filler hole, 5.5 US pt.

**Axle shaft** (S701):

1. Wheel off; remove the push-on retainers and the drum.
2. Drain by removing the cover.
3. Remove the pinion shaft lock bolt and slide out the pinion shaft.
4. Push the axle shaft inward and lift the C-lock off its inner end. Keep the O-ring in the groove.
5. Pull the shaft out without dragging the splines across the seal.

Installation: slide the shaft in, fit the C-lock and pull the shaft outward to seat it in the side gear; set the two pinion gears 180 degrees apart, insert the pinion shaft and fit the lock bolt with thread-locking compound.

**Differential case** (S701), with both shafts out:

1. Measure backlash before disturbing anything.
2. Mark one bearing cap. Loosen the cap bolts, pry the case, cups and shims loose, then remove the caps and lift the case out.
3. The ring gear is tapped off after its ten bolts are removed.

**Brake shoes** (S206):

1. Wheel and drum off. Clamp the wheel cylinder.
2. Back off the adjusting screw; unhook the adjusting lever; remove the adjusting screw spring and lever.
3. Remove the secondary retracting spring, then the primary.
4. Remove the cable anchor, the anchor pin plate and the cable guide.
5. Remove the hold-down springs, cups and pins; lift both shoes off with the adjusting screw.
6. Remove the parking brake link and spring; disconnect the cable; transfer the parking lever to the new secondary shoe.

The adjusting screws are side-specific: the socket is stamped R or L.

**Leaf spring** (S603 S205):

1. Raise the frame until the weight is off the spring, tire still touching.
2. Remove the four U-bolt nuts and drive the U-bolts out of the plate.
3. Remove the overload leaf and its spacer, and the spacer block.
4. Remove the front eye bolt, then the two shackle bolts.

On installation everything goes in finger tight; lower the truck, then tighten the U-bolt nuts, the front eye bolt and the shackle bolts, in that order.

**Axle housing** (S701): wheels, drums and driveshaft off; shafts out; remove the four nuts at each backing plate and wire the plates up with the hydraulics closed; disconnect the vent hose and remove the vent fitting; unclip the brake lines from the housing; lift the junction block off without opening the hydraulics; support the housing, remove the U-bolt nuts and plates and the shock lower bolts, and lower the housing. No procedure for removing the axle with its brakes attached was found.

## Fuel system

Carbureted, under 8500 GVW, mechanical pump: a **single-line system with no return lines and no in-tank pumps.** The 1985–86 EFI trucks and the 460 use a 6-port valve, in-tank pumps and return lines; none of that applies here (S310 S314).

### Components

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Midship tank | 16.5 gal, Ford E5TZ 9002-M (1985–86, 117 in and 139 in wheelbase). The sender list calls the same tank "17 gal". | A | S309 S312 |
| Midship tank material, 1985–86 | Not stated in the catalog rows read. The 1980–84 tank in this position is steel. | U | S312 |
| Aft-of-axle tank | 19 gal, steel, Ford E5TZ 9002-E | A | S309 |
| Midship sender | E5TZ 9275-H, one tube (supply only), gasket E1VZ 9417-B | A | S312 |
| Aft sender | E5TZ 9275-C, one tube, gasket E1VZ 9417-B | A | S312 |
| Sender retention | Lock ring (9A307 on the 1980–84 drawings; not separately called out for 1985–86) | B | S315 |
| Vapor (roll-over) valve | One in the top of each tank, in a rubber grommet | A | S315 S316 S322 |
| Selector valve | E5TZ 9189-A, 3 ports, single fuel line system. A solenoid valve with a two-wire connector: energised when the front tank is selected. | A | S310 S314 S403 |
| Selector valve location | "Mounted on LH side frame member behind cab" (1986 wiring manual), near the front of the midship tank | A | S403 S314 |
| Selector switch | In the heater control head, centre of the instrument panel. Two part numbers cover 1986: D5TZ 9A050-A (5 terminals) and E6TZ 9A050-C (6 terminals). The 4.9L wiring diagram shows five wires, which points to the 5-terminal switch. | A | S311 S403 |
| Supply tubes, 1985–86 | Nylon and steel tube assemblies with tube connectors: midship tank to valve, aft tank to valve, valve to engine. The last ends in a flexible hose at the pump. | A | S314 S316 |
| Supply tubes, 1980–84 | Steel tube with short rubber hoses and worm clamps; valve has three hose barbs | A | S315 |
| Line diameter | Retainers are listed in 5/16 in and 3/8 in; which one the 300 uses is not stated | U | S314 |
| Fuel pump | Mechanical, on the engine block. 5.0–7.0 psi, 1 pint in 20 seconds at idle (1983 aftermarket data) | B | S319 |
| Filter | In-line at the carburetor | A | S301 |
| Vapor system | Each tank's vapor valve feeds a hose; on a stock truck the two join at a tee and one line runs forward to the charcoal canister (1980–84 drawing; 1985–86 routing not found). The lines, tee and canister are not modelled until confirmed; see "Emission-control hardware". The vapor valve in each tank top is in the part tree. | C | S315 |
| Midship tank shields, 4x4 | Formed shield over the tank end and side, plus a flat skid plate underneath (E4TZ 9A147-B) | A | S313 S314 |
| Aft tank skid plates, 4x4 | Two, right and left (E0TZ 9A147-E, E5TZ 9A147-C). The tank rests in them; the two straps pass over the top of the tank. | A | S313 S314 |
| Skid plates as equipment | The 1986 brochure lists skid plates as a 4x4 option, not standard equipment. Confirm which are on the truck. | A | S802 |
| Fillers | One filler door per tank in the bed side. Filler pipe head screws to the body opening; a large rubber hose runs to the tank, with a small vent tube inside it. | A | S316 S317 |

### Part tree

```parttree
fuel | Fuel system | - | asset:chassis_body
  fuel.mid_tank | Midship tank assembly | -
    fuel.mid_tank.tank | Midship tank, 16.5 gal | steel_stamped
    fuel.mid_tank.strap_{front,rear} | Tank strap with insulator pad, {front,rear} | steel_stamped
    fuel.mid_tank.sender | Fuel gauge sender and pickup | steel_stamped | unit
    fuel.mid_tank.lock_ring | Sender lock ring | zinc_plated
    fuel.mid_tank.sender_gasket | Sender gasket | rubber_black | gasket
    fuel.mid_tank.vapor_valve | Vapor valve and grommet | plastic_black
    fuel.mid_tank.shield | Tank shield (optional equipment) | paint_chassis_black
    fuel.mid_tank.skid_plate | Skid plate (optional equipment) | paint_chassis_black
    fuel.mid_tank.filler | Filler pipe, hose and cap | steel_stamped
    fuel.mid_tank.filler_door | Filler door and housing | paint_dark_spruce
  fuel.aft_tank | Aft-of-axle tank assembly | -
    fuel.aft_tank.tank | Aft-of-axle tank, 19 gal | steel_stamped
    fuel.aft_tank.strap_{lh,rh} | Tank strap, {left,right} (fore and aft over the tank's top) | steel_stamped
    fuel.aft_tank.sender | Fuel gauge sender and pickup | steel_stamped | unit
    fuel.aft_tank.lock_ring | Sender lock ring | zinc_plated
    fuel.aft_tank.sender_gasket | Sender gasket | rubber_black | gasket
    fuel.aft_tank.vapor_valve | Vapor valve and grommet | plastic_black
    fuel.aft_tank.skid_plate_{lh,rh} | Skid plate, {left,right} (the tank rests in these in the catalog drawing) | paint_chassis_black
    fuel.aft_tank.filler | Filler pipe, hose and cap | steel_stamped
    fuel.aft_tank.filler_door | Filler door and housing | paint_dark_spruce
  fuel.selector_valve | Tank selector valve, 3-port | plastic_black | unit
  fuel.line_mid | Supply tube, midship tank to valve | plastic_natural
  fuel.line_aft | Supply tube, aft tank to valve | plastic_natural
  fuel.line_engine | Supply tube, valve to engine | plastic_natural
  fuel.pump_hose | Flexible hose at the fuel pump | rubber_black | hose
```

### Fasteners

No source read gives a thread size or torque for any tank, shield, skid plate or valve fastener; the parts catalog lists Ford hardware numbers only. Counts below are read from the factory drawings where a count is given.

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `fuel.mid_tank.strap_{front,rear}.bolt` | Midship tank {front,rear} strap bolt and nuts | 2 | Thread not published. Hanger end: bolt N802253-S down through the bracket on the rail's top flange, with nut N620481-S. Free end: nut N620482-S. | Standard Grade 5/8 fastener torque by diameter | any | B | S314 | Count read from the 1985-on drawing for the 116 in wheelbase, which draws each strap with its own callouts: one bolt with its nut at the hanger and one nut at the free end. |
| `fuel.mid_tank.shield.bolt` | Midship tank shield fasteners | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | |
| `fuel.mid_tank.skid_plate.bolt` | Midship skid plate fasteners | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | |
| `fuel.mid_tank.filler.screw` | Filler pipe to body screws | 3 | No. 8-32 × 1/2 in pan head, cross recess, tapping | No published torque (tapping screw) | any | A | S316 | |
| `fuel.mid_tank.filler.clamp` | Filler hose clamps | 3 | Worm-drive clamp | No published torque (hose clamp) | any | B | S316 | Count read from the drawing: one at the tank, two at the pipe joint. |
| `fuel.aft_tank.strap_{lh,rh}.bolt` | Aft tank {left,right} strap fasteners | TBD | Thread not published. The catalog lists six hardware numbers for the aft tank as a whole (N801032-S, N605801-S, N801380-S, 385208-S, 34976-S, N620482-S) without assigning them to a joint. | Standard Grade 5/8 fastener torque by diameter | any | U | S314 | Two straps over the top of the tank (count read from the drawing). |
| `fuel.aft_tank.skid_plate_{lh,rh}.bolt` | Aft tank {left,right} skid plate fasteners | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | |
| `fuel.aft_tank.filler.screw` | Filler pipe to body screws | 3 | No. 8-32 × 1/2 in pan head, cross recess, tapping | No published torque (tapping screw) | any | A | S316 | |
| `fuel.aft_tank.filler.clamp` | Filler hose clamps | 3 | Worm-drive clamp | No published torque (hose clamp) | any | B | S316 | |
| `fuel.selector_valve.bolt` | Selector valve to frame rail | TBD | Ford N605905-S | Standard Grade 5/8 fastener torque by diameter | any | B | S314 S403 | The 1985–87 parts drawing shows one bolt; the 1986 wiring manual figure shows two. Count on the truck. |

### Procedures

No factory or Chilton removal procedure for the tanks, the senders or the selector valve was found. The lists below are what the factory drawings show has to come off (S314 S315 S316). They are a parts inventory, not a printed sequence:

- **Midship tank:** filler hose clamp at the tank, supply tube and wiring at the sender, vapor hose, skid plate and shield if fitted, the two straps.
- **Aft tank:** filler hose clamp, supply tube and wiring at the sender, vapor hose, the two straps over the top, the skid plates the tank rests in.
- **Sender:** lock ring, sender, gasket.
- **Selector valve:** wiring connector, three tube connectors, then its mounting bolts.

**Other estimates.** Where every fuel part sits, and every size without a row above, is a drawing choice set at the top of `blender/assets/chassis/fuel.py`: the midship tank drawn inside the left rail as a stepped box (a 5.5 in deep body that passes under crossmember 2, with a raised step along its outboard half behind it); its strap brackets riveted on the rail's top flange; the aft tank as two pressed halves with a seam flange, between crossmembers 4 and 5, resting in its two skid plates; where each sender sits and which way its outlet and float arm point; the aft sender's hole, drawn like the midship tank's; the selector valve inside the left rail's channel ahead of the midship tank; the nylon tubes' routes, their 0.45 in bend radius and the clips that hold them to the rail web; the filler heads, pipes and hoses inside the left box side. The midship strap bolt and nuts are drawn 5/16 in. The aft tank's two straps run fore and aft over the tank, one each side, and are named left and right.

## Cooling system

### Specifications

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Radiator | Crossflow, a tank at each end. Standard and extra cooling: Ford E5TZ 8005-E | A | S215 S201 |
| Radiator mounting | Rests in two lower rubber pads; two upper brackets with pads screw to the radiator support | B | S201 |
| Core size, non-A/C | Not found | U | — |
| Shroud or guard | The catalog lists a full shroud for the 1985–86 300 only with super cooling or A/C. A base truck probably has a fan guard instead. Check the truck. | A | S217 S201 |
| Upper hose | 1-1/2 in inside diameter (Ford E5TZ 8260-J), thermostat housing to radiator | A | S216 |
| Lower hose | 1-3/4 in inside diameter (Ford E5TZ 8286-G), radiator to water pump | A | S216 |
| Heater hoses | One at the water pump, one at the water outlet housing. Sizes not found. | B | S201 |
| Recovery bottle | One combined coolant recovery and washer reservoir on a bracket bolted to the fender; the coolant hose enters at the bottom on 1985–86. Which side is not stated. | B | S220 |
| Capacity, manual transmission, no A/C | 13 qt | A | S206 S201 |
| Cap pressure | 13 psi | A | S206 S201 |

### Part tree

```parttree
cooling | Cooling system | - | asset:chassis_body
  cooling.radiator | Radiator, aluminium core and plastic tanks | aluminum_cast | unit
  cooling.cap | Radiator cap, 13 psi | zinc_plated
  cooling.insulator_{lh,rh} | {Left,Right} radiator ear insulator and sleeve | rubber_black
  cooling.lower_pad | Lower radiator pad, in the support's cup | rubber_black | x2
  cooling.fan_guard | Fan guard 8A611 (no A/C) | plastic_black
  cooling.upper_hose | Upper radiator hose | rubber_black | hose
  cooling.lower_hose | Lower radiator hose | rubber_black | hose
  cooling.heater_hose_pump | Heater hose at the water pump | rubber_black | hose
  cooling.heater_hose_outlet | Heater hose at the water outlet housing | rubber_black | hose
  cooling.recovery_bottle | Coolant recovery and washer reservoir | plastic_natural | unit
  cooling.recovery_bracket | Reservoir bracket | steel_stamped
  cooling.overflow_hose | Overflow hose | rubber_black | hose
```

### Fasteners

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `cooling.radiator.bolt` | Radiator ear to radiator support bolts, into clip nuts on the support | 2 | M8 × 1.25 × 38 mm hex, washer head (N606691-S in members' parts list; Ford's drawings print N606690), clip nut N801731-S2, through a rubber insulator and steel sleeve in each tank's ear | Standard Grade 5/8 fastener torque by diameter | any | B | S830 S828 S829 | One each side (members' text); Ford's 1985 drawing for the aluminium radiator shows one side only. The earlier mounting (1980–84 supports; copper radiator) used two brackets with four screws, 8–11 ft-lb (S828). |
| `cooling.fan_guard.screw` | Fan guard screws, into clip nuts | TBD | Screw N606676-S2 with clip nut N800854-S2 | 5–8 ft-lb | any | B | S828 S201 | The 1985 manual's figure draws one screw at the guard's top strap and none at its second strap; count on the truck. |
| `cooling.upper_hose.clamp` | Upper hose clamps | 2 | Hose clamp 8287 | 20–30 in-lb | any | B | S829 S828 | Ford's 1985 4.9L cooling drawing lists four radiator hose clamps in all; one at each end of each hose. Torque is in the 1985 manual. |
| `cooling.lower_hose.clamp` | Lower hose clamps | 2 | Hose clamp 8287 | 20–30 in-lb | any | B | S829 S828 | As the upper hose. |
| `cooling.recovery_bracket.screw` | Reservoir and bracket screws | TBD | Ford N611057-S; thread not published | No published torque | any | B | S220 S831 | Ford's drawing shows one screw at the bottle's upper ear and one at the bracket; whether the bracket has more cannot be told. |

### Procedure

Radiator (S204): the only printed step found is Chilton's, to remove the retaining bolts at the upper supports and lift the radiator out. The 1985 Ford manual says how it comes out: tilt the radiator back about one inch and lift it straight up, clear of the radiator support (S828). Draining, the two hoses, the overflow hose and the fan guard or shroud are what the parts drawings show in the way; no manual read lists them as steps.

**Other estimates.** How far the radiator stands from the support, its ears and feet and the support's cups, the fan guard's shape, the recovery bottle's place (drawn on the left, ahead of the front wheel; the side is not printed) and its bracket, and every hose route are drawing choices (`blender/assets/chassis/cooling.py`). Hose walls are drawn 0.19 in thick, so each radiator hose is drawn at its published bore plus 0.38 in; the heater hoses are drawn 0.95 in outside (5/8 in hose) and the overflow hose 0.42 in. The radiator bolts (M8) are drawn with a 5/16 in thread.

## Exhaust system

Single system only (S201). Order of parts from the factory catalog drawing for the 300 six (S214): manifold outlet flange with studs and a donut gasket; inlet pipe running down and back along the frame rail past a heat deflector; U-bolt clamp; catalytic converter with shields; U-bolt clamp; muffler and outlet pipe; hangers at the muffler and at the rear on the frame side rail. Ford's exhaust application chart lists both a system without a converter and one with a converter for the 1985–86 F-150 4x4 4.9L (S214). The model draws the version without the converter, which also keeps to the brief's rule of no smog equipment; check the truck. **Dimensioned positions, the tailpipe exit side and which frame rail the pipe follows were not found.**

```parttree
exhaust | Exhaust system | - | asset:chassis_body
  exhaust.flange_gasket | Inlet pipe gasket | gasket_composite | gasket
  exhaust.inlet_pipe | Inlet pipe | steel_stamped
  exhaust.deflector | Heat deflector | steel_stamped
  exhaust.muffler | Muffler and outlet pipe | steel_stamped | unit
  exhaust.clamp_muffler | U-bolt clamp at the muffler | zinc_plated
  exhaust.hanger_muffler | Muffler hanger | steel_stamped
  exhaust.hanger_rear | Rear hanger | steel_stamped
```

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `exhaust.inlet_pipe.flange_nut` | Inlet pipe to exhaust manifold nuts, with lockwashers | 2 | 7/16-14 nut on a stud | 25–38 ft-lb | any | B | S214 S201 S206 | Count read from the factory drawing (two-ear flange). Tighten evenly and alternately. Chilton: 25–35. |
| `exhaust.clamp_muffler.nut` | U-bolt clamp nuts | 2 | 3/8-16 | 30–45 ft-lb | any | B | S201 | Disputed: the 1980 figure prints 30–45; the same manual's table prints 30–90 for a pipe joint U-bolt and 10–15 for an outlet pipe clamp U-bolt. The row uses the figure's value, which also sits inside the table's pipe joint range. Count from the 1980 figure. |
| `exhaust.hanger_muffler.screw` | Muffler hanger nuts and screws | 4 | 5/16-18 or 3/8-16 | By thread, both in ft-lb: 12–17 (5/16-18) or 23–32 (3/8-16) | any | C | S201 S214 | Disputed: those are the 1980 table's figures for bracket-to-frame screws; the 1980 figure prints 17–24 ft-lb for hanger and bracket screws without naming a thread. Count read from the catalog drawing's hanger view: two studs with nuts at the top (one of the two nuts is drawn) and two screws into the bracket on the muffler. |
| `exhaust.hanger_rear.screw` | Rear hanger to frame screws | TBD | 5/16-18 or 3/8-16 | By thread, both in ft-lb: 12–17 (5/16-18) or 23–32 (3/8-16) | any | B | S201 S214 | Disputed: as for the muffler hanger screws. |

Alignment (S201): loosen every joint, tighten the manifold flange nuts first, then work rearward.

**Other estimates.** The route is a drawing choice (`blender/assets/chassis/exhaust.py`): down the inside of the right frame rail, outboard of the starter and bell housing, under the transmission's rear support, the muffler inboard of the right rail ahead of the rear axle, and the tail pipe up over the axle to leave behind the right rear wheel. Pipe diameters and bends, the heat deflector and both hangers are drawn to fit; the muffler's case is a replacement maker's size. The muffler hanger's screws and nuts are drawn 5/16 in.

## Frame, cab, front sheet metal and box

The shop-manual sections available for the body are from the **1985** Ford Truck Shop Manual (S803 S804 S809 S810); 1985 and 1986 share the same body, but the 1986 manual itself was not seen. Dimensions come from the 1986 sales brochure where it prints them (S802) and otherwise from the 1982 dealer facts book (S801) or the 1984 data book (S818). Thread and wrench sizes are almost never printed.

### Trim and paint

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Base trim level, 1986 | Called "Standard": argent grille with bright surround, chrome front bumper, bright hub caps, bright windshield moulding, tape FORD letters on the tailgate | A | S802 |
| Rear bumper | None on a Standard Styleside; a step bumper was an option | A | S802 |
| Interior, Standard | All-vinyl bench seat with folding back, black rubber floor mat, black steering wheel, argent instrument panel appliques, colour-keyed door trim panels. No headliner: the cab roof inside is painted body colour. | A | S802 |
| Gauges | Ammeter, fuel, temperature and oil pressure; a tachometer was an option. Cluster layout not found. | A | S802 |
| Tank selector switch | Legend "FRONT / FUEL / REAR". Position read from a brochure photo: the right end of the heater control panel. The wiring manual says only "Center of I/P". | C | S802 S403 |
| Exterior paint | Ford code 4J, "Dark Spruce Metallic" (catalog: "Med. Dark Spruce Metallic", 1981–86). It is a metallic. | A | S802 S811 |
| Paint colour value | No published sRGB or hex value was found. The model uses the brief's `#1B3B2B`. | U | — |
| Interior colours offered in 1986 | Canyon Red, Chestnut, Regatta Blue, Medium Grey. There is no "Tan" or "Beige" in the 1986 list; Chestnut is the nearest. The model uses the brief's `#C2B299` until the trim code on the door label is checked. | A | S802 S812 |
| Standard tire and wheel, 4x4 | P235/75R-15XL; 15 in wheel, 5-hole, 6 in rim | A | S802 S708 |
| Standard 4-speed in the brochure | The 1986 brochure names the T-18 as the standard 4-speed for this engine. This truck is specified with an NP435, which the spec follows. | A | S802 |
| Skid plates | An option on 4x4, not standard equipment | A | S802 |

### Dimensions

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `body.wheelbase` | Wheelbase | 116.8 in | A | S802 S801 |
| `body.length` | Overall length, without rear bumper | 192.1 in | A | S802 S801 |
| `body.width_max` | Maximum body width (1982 diagram) | 77.17 in | B | S801 |
| `body.cab_height` | Cab height, 1986 4x4, printed as "estimated empty" (the 1982 book prints 72.4 in) | 73.4 in | A | S802 S801 |
| `body.load_height` | Load floor height at the tailgate, 1986 4x4, printed as "estimated empty" (the 1982 book prints 31.1 in) | 32.7 in | A | S802 S801 |
| `body.front_overhang` | Front of bumper to front axle centreline (1982 diagram) | 28.66 in | B | S801 |
| `body.box_length` | Box interior length at the floor (1982) | 82.1 in | B | S801 |
| `body.box_width` | Box maximum inside width | 70 in | A | S802 S801 |
| `body.box_width_wheelhouses` | Box width between wheelhouses (1982 diagram) | 50.76 in | B | S801 |
| `body.headroom` | Regular cab headroom | 40.4 in | A | S802 |
| `body.shoulder_room` | Regular cab shoulder room | 64.2 in | A | S802 |
| `body.turning_diameter` | Turning diameter, curb to curb (1982) | 40.4 ft | B | S801 |
| `body.curb_weight` | Curb weight, base truck (1982): 2303 lb front, 1498 lb rear | 3801 lb | B | S801 |
| `body.gvwr` | Gross vehicle weight rating, 1986, payload package 1 (the highest regular cab rating is 6250 lb; read the door label) | 6100 lb | A | S802 |
| `chassis.rail_depth` | Frame side rail depth (1984 F-150 4x4, 116.8 in wheelbase) | 6.93 in | B | S818 |
| `chassis.rail_flange` | Frame side rail flange width (1984) | 2.19 in | B | S818 |
| `chassis.rail_thickness` | Frame side rail thickness (1984) | 0.146 in | B | S818 |
| `faxle.rating` | Front axle maximum rating | 3550 lb | A | S802 |
| `raxle.rating` | Rear axle maximum rating | 3750 lb | A | S802 |
| `raxle.wheel_bolt_circle` | Wheel bolt circle, 5 studs | 5.50 in | A | S708 |
| `raxle.wheel_diameter` | Wheel diameter (rim width 6.0 in) | 15 in | A | S708 S802 |
| `truck.wheel_rim_width` | Wheel rim width | 6.0 in | A | S708 |
| `truck.tire_section_width` | Tire section width, from the size P235/75R-15XL | 235 mm | A | S802 |
| `truck.tire_diameter` | Tire overall diameter, worked out from the size: 15 in plus twice 75 per cent of 235 mm | 28.88 in | B | S802 |
| `raxle.shaft_length_rh` | Right rear axle shaft, catalog dimension A (axle tags WDR-A to -G, 800A, 804P, 806A, 808A, 810P) | 31.0625 in | A | S703 |
| `raxle.shaft_length_lh` | Left rear axle shaft, catalog dimension A (same axle tags) | 33.21875 in | A | S703 |
| `raxle.drum_diameter` | Rear drum inside diameter, new | 11.03 in | B | S603 |
| `fuel.mid_tank.capacity` | Midship tank capacity | 16.5 gal | A | S309 S802 |
| `fuel.aft_tank.capacity` | Aft-of-axle tank capacity | 19 gal | A | S309 |
| `cooling.capacity` | Cooling system capacity | 13 qt | A | S206 |
| `brakes.pushrod_gauge` | Booster push rod length from the booster face (0.980 to 0.995 in) | 0.980 in | B | S805 S806 |
| `brakes.booster.diameter` | Vacuum booster housing diameter (replacement boosters for Ford E4TZ 2005-A: 10.879 and 10.9 in; the Ford figure is titled "11 inch") | 10.9 in | B | S821 S806 |
| `brakes.master_cylinder.bore` | Master cylinder bore (replacement for Ford D7TZ 2140-C; cast iron body, two outlets) | 1 in | B | S821 |
| `fuel.mid_tank.length` | Midship tank, overall length (three replacement tanks for Ford E5TZ 9002-M) | 42.375 in | B | S821 S823 |
| `fuel.mid_tank.width` | Midship tank, overall width (same tanks) | 14.375 in | B | S821 S823 |
| `fuel.mid_tank.height` | Midship tank, overall height (same tanks). A box of these three sizes holds about 1.7 times the rated 16.5 gal, so they are outside sizes over a stepped, rounded shape | 11 in | B | S821 S823 |
| `fuel.mid_tank.sender_hole` | Midship tank, sender opening ("large gauge hole") | 3.625 in | B | S823 |
| `fuel.mid_tank.strap_width` | Midship tank strap width (replacement set: one strap 28.5 in long, one 26.75 in) | 2 in | B | S821 |
| `fuel.aft_tank.length` | Aft tank, longest side (three replacement tanks for Ford E5TZ 9002-E). The retailers call it the length; the model lays it across the truck | 34.75 in | B | S821 |
| `fuel.aft_tank.width` | Aft tank, shorter side (same tanks) | 27 in | B | S821 |
| `fuel.aft_tank.height` | Aft tank, overall height (same tanks) | 7.875 in | B | S821 |
| `fuel.aft_tank.strap_width` | Aft tank strap width (replacement set: two straps, 31.75 in long) | 4 in | B | S821 |
| `cooling.radiator.core_height` | Radiator core height (replacement for Ford E5TZ 8005-E, no A/C, one row) | 18.125 in | B | S821 |
| `cooling.radiator.core_width` | Radiator core width (same radiator) | 27.5625 in | B | S821 |
| `cooling.radiator.core_thickness` | Radiator core thickness (same radiator) | 1 in | B | S821 |
| `cooling.radiator.tank_height` | Radiator end tank height (same radiator; the inlet tank is 1.875 in wide and the outlet tank 3 in) | 18.5 in | B | S821 |
| `cooling.radiator.inlet_tank_width` | Radiator inlet tank width (same radiator) | 1.875 in | B | S821 |
| `cooling.radiator.outlet_tank_width` | Radiator outlet tank width (same radiator) | 3 in | B | S821 |
| `cooling.upper_hose.bore` | Upper radiator hose inside diameter (Ford hose chart) | 1.5 in | A | S216 |
| `cooling.lower_hose.bore` | Lower radiator hose inside diameter (Ford hose chart) | 1.75 in | A | S216 |
| `cooling.fan_clutch.diameter` | Fan clutch diameter (replacement for Ford E3TZ 8A616-U, the 300 without A/C) | 7.2 in | B | S821 |
| `exhaust.muffler.body_length` | Muffler body length (two replacement mufflers) | 25 in | B | S821 |
| `exhaust.muffler.body_diameter` | Muffler body, round (Walker replacement) | 6 in | B | S821 |
| `exhaust.muffler.inlet` | Muffler inlet diameter (same mufflers) | 2.25 in | B | S821 |
| `exhaust.muffler.outlet` | Muffler outlet and tail pipe diameter (Walker replacements) | 2 in | B | S821 |
| `exhaust.tail_pipe.length` | Tail pipe overall length along the pipe (Walker replacement) | 48.5 in | B | S821 |
| `steering.pitman_arm_length` | Pitman arm, centre to centre (replacement for Ford E2TZ 3590-C: 5.748 in) | 5.75 in | B | S821 |
| `steering.gear.input_diameter` | Steering gear input shaft diameter (replacement gears for Ford E1TZ 3504-A) | 0.75 in | B | S821 |
| `steering.gear.sector_diameter` | Steering gear sector shaft diameter, 32 splines (same gears) | 1.31 in | B | S821 |
| `body.headlamp.width` | Headlamp lens width: sealed beam H6054, 200 mm (lamp standard, not Ford data) | 7.87 in | C | S821 S827 |
| `body.headlamp.height` | Headlamp lens height: sealed beam H6054, 142 mm | 5.59 in | C | S821 S827 |
| `body.mount.front_cab` | Front cab mount, behind the radiator support mount, along the rail (measured on owners' trucks; "approximate") | 46 in | C | S815 |
| `body.mount.rear_cab` | Rear cab mount, behind the radiator support mount (same table: 46 in plus 48 in) | 94 in | C | S815 |
| `body.mount.box_1` | First box bolt, behind the rear cab mount (same table, hole 4) | 6.5 in | C | S815 |
| `body.mount.box_2` | Second box bolt, behind the rear cab mount (same table, hole 7) | 50.25 in | C | S815 |
| `body.mount.box_3` | Third box bolt, behind the rear cab mount (same table, hole 9) | 81.7 in | C | S815 |
| `elec.battery.length` | Battery case length, BCI group 64. The 1986 service data gives group 64 or 62; a battery maker's page shows a group 56 for this truck. Not settled: see Open items | 11.625 in | C | S824 S206 |
| `elec.battery.width` | Battery case width, group 64 | 6.375 in | C | S824 |
| `elec.battery.height` | Battery case height, group 64 | 8.875 in | C | S824 |

Not found: front and rear track, ground clearance, tailgate opening width, frame width between the rails, crossmember positions for this wheelbase, wheel offset.

### Layout the truck is assembled on

Each assembly is modelled around its own datum and placed in the truck by the figures below. The vehicle frame has its origin on the ground under the middle of the front axle: X is across the truck (positive to the left), Y runs toward the rear and Z is up. Tires are drawn round, so both axle centrelines stand half the tire diameter above the ground. The axles, frame and body are drawn level. The engine, transmission and transfer case are one line, tipped down toward the rear by Ford's engine and driveline angle about the point the two layout rows below place.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `body.box_depth` | Load floor to the top of the box side (unlabelled on the 1982 side view; read from what its extension lines touch) | 19.49 in | C | S801 |
| `body.bumper_to_cab_back` | Front of bumper to back of cab, regular cab (1982 chassis-cab drawing, F-250 and F-350 page; the cab is the same) | 105.47 in | B | S801 |
| `body.frame_to_roof` | Top of the frame to the top of the cab roof at the cab back (same drawing) | 50.87 in | B | S801 |
| `truck.powertrain_angle` | Engine and driveline angle: the crankshaft line falls toward the rear by this much (Ford's figure for F-100 to F-350, 4x2 and 4x4) | 5.5 deg | A | S508 |
| `truck.layout.engine_setback` | Crankshaft centreline at the rear face of the engine block, behind the front axle centreline | 22.75 in | U | — |
| `truck.layout.crank_height` | The same point above the ground | 22.5 in | U | — |
| `truck.layout.engine_offset` | Crankshaft line to the right of the truck's centreline | 1.8 in | U | — |
| `truck.layout.firewall` | Engine side of the dash panel behind the front axle centreline | 26.0 in | U | — |
| `truck.layout.front_frame_width` | Width over the frame rails from the front end to the dash panel | 34.625 in | U | — |
| `truck.layout.mid_frame_width` | Width over the frame rails under the cab | 36.0 in | U | — |
| `truck.layout.front_frame_height` | Underside of the frame rail above the front wheel axis at ride height | 6.5 in | U | — |
| `truck.layout.rear_frame_width` | Width over the frame rails from the rear kick-up to the rear end | 37.25 in | U | — |
| `truck.layout.floor_stack` | Top of the frame to the load floor at the rear (cross sills and floor) | 2.3 in | U | — |

### Frame

Ladder frame with open-channel side rails, flared at the rear, with a kick-up over the rear axle (S818). The factory parts drawing shows five crossmembers front to rear plus a lower bar across the front frame horns marked for the F-100/150 (S813). That drawing covers four wheelbases and is not dimensioned, and it does not show the bolt-in transmission support. Body mount brackets are riveted to the rails (S803).

```parttree
chassis | Frame | - | asset:chassis_body
  chassis.rail_{lh,rh} | {Left,Right} side rail | paint_chassis_black
  chassis.crossmember_{1..5} | Crossmember {1..5}, counted from the front | paint_chassis_black
  chassis.front_bar | Front lower bar | paint_chassis_black
  chassis.engine_bracket_{lh,rh} | {Left,Right} engine support bracket | paint_chassis_black
```

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `chassis.engine_bracket_{lh,rh}.bolt` | {Left,Right} engine support bracket to crossmember | TBD | Not published | 52–73 ft-lb | any | B | S206 S201 | Disputed: 52–73 on a low-resolution figure marked 1981–87, 48–64 in the 1980 manual. The row uses the figure that covers 1986. |
| `chassis.front_bar.bolt` | Front lower bar bolts and nuts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S813 | |

### Cab, sheet metal and box

The regular cab sits on four mounts, two at the front and two at the rear, and the radiator support sits on two more at the front frame horns. Each is a through-bolt with a rubber absorber above and below a frame bracket (S803).

```parttree
body | Cab, front sheet metal and box | - | asset:chassis_body
  body.hood | Hood | paint_dark_spruce
  body.hood_hinge_{lh,rh} | {Left,Right} hood hinge | paint_chassis_black
  body.hood_link_{lh,rh} | {Left,Right} hood link and spring | zinc_plated
  body.hood_latch | Hood latch | zinc_plated
  body.hood_latch_brace | Hood latch support and brace | paint_chassis_black
  body.grille | Grille insert | paint_argent
  body.grille_moulding_upper | Upper grille moulding | steel_machined
  body.grille_moulding_lower | Lower grille moulding | steel_machined
  body.headlamp_door_{lh,rh} | {Left,Right} headlamp door | paint_argent
  body.headlamp_{lh,rh} | {Left,Right} headlamp (one door per side is drawn; one lamp or two is not stated) | glass
  body.bumper_front | Front bumper | steel_machined
  body.fender_{lh,rh} | {Left,Right} front fender | paint_dark_spruce
  body.apron_{lh,rh} | {Left,Right} inner fender apron | paint_chassis_black
  body.radiator_support | Radiator support | paint_chassis_black
  body.cab | Cab shell | paint_dark_spruce
  body.door_{lh,rh} | {Left,Right} door | paint_dark_spruce
  body.windshield | Windshield | glass
  body.rear_window | Rear window | glass
  body.seat | Bench seat | interior_beige
  body.floor_mat | Floor mat | rubber_black
  body.dash | Instrument panel | interior_beige
  body.box | Pickup box, Styleside | paint_dark_spruce
  body.tailgate | Tailgate | paint_dark_spruce
  body.tailgate_handle | Tailgate handle | steel_machined
  body.tailgate_latch_bracket | Latch bracket assembly inside the tailgate | zinc_plated
  body.tailgate_latch_{lh,rh} | {Left,Right} tailgate latch on the box pillar | zinc_plated
```

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `body.cab.mount_bolt` | Cab mount bolts | 4 | Not published | 50–70 ft-lb | any | B | S803 | One per mount: two front, two rear. Mount surfaces must be free of any lubricant. |
| `body.radiator_support.mount_bolt` | Radiator support mount bolt and nut | 2 | Not published | Disputed, all in ft-lb: nut 35–50 and bolt 55–70 on the 1985 figure; 30–35 in the 1980 cooling table | any | B | S803 S201 | One per side. The 1985 figure prints both of its values for the one mount; the 1980 table's row is for radiator support insulator bolts. Shim to a 32.2 mm stack height. |
| `body.grille.screw` | Grille insert screws | 8 | Ford 56904-S43B; thread not published | 1.5–2.9 ft-lb | any | B | S803 | One at the hood latch brace, two each side, three along the top. Printed as 2–4 N·m (1.5–2.9 ft-lb), about 18–35 in-lb. |
| `body.grille_moulding_upper.screw` | Upper grille moulding screws | 3 | Not published | No published torque (trim screw) | any | B | S803 | Headlamp doors come off first. |
| `body.hood_latch.screw` | Hood latch screws | 2 | Ford N611056-S36; thread not published | Standard Grade 5/8 fastener torque by diameter | any | B | S804 | |
| `body.hood_latch_brace.screw` | Hood latch support and brace screws | TBD | Ford N606675-S2 screw and washer; thread not published | 7–10 ft-lb | any | B | S803 | Printed at two places on the grille and hood latch figure. |
| `body.hood.hinge_bolt` | Hood to hinge bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S804 | |
| `body.hood.link_bolt` | Hood link to hood bolts | 2 | Ford N606689-S2; thread not published | Standard Grade 5/8 fastener torque by diameter | any | B | S804 | One per link: the text has "two link assembly bolts" for the hood and the figure draws one at each link's top. Each link's lower end is held to the fender by one more bolt and washer (drawn, not counted here). |
| `body.fender_{lh,rh}.support_bolt` | {Left,Right} fender to radiator support | TBD | Not published | 7–10 ft-lb | any | B | S803 | Upper and lower. |
| `body.fender_{lh,rh}.cab_bolt` | {Left,Right} fender rear lower end to cab corner | 1 | Ford N606703-S36B; thread not published | 34–51 ft-lb | single | B | S803 | The figure's torque is matched to this bolt by its leader line. |
| `body.fender_{lh,rh}.cowl_screw` | {Left,Right} fender rear lower end to cowl, from inside the cab | 1 | Not published | Standard Grade 5/8 fastener torque by diameter | single | B | S803 | |
| `body.fender_{lh,rh}.cowl_bolt` | {Left,Right} fender top rear edge to cowl extension, with shims | TBD | Ford N606689-S36 with nut N801107-S100; thread not published | 17–25 ft-lb | any | B | S803 | Matched to this joint by the figure's leader lines; treat as probable. |
| `body.fender_{lh,rh}.apron_bolt` | {Left,Right} fender to apron, along the top and round the wheel opening | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S803 | Sealer along the top of the apron. |
| `body.bumper_front.bolt` | Front bumper to frame bolts | 4 | Torx T55 bumper bolts with nut N621945-S2 | 17–23 ft-lb | any | B | S803 | Two at each frame horn, counted on the bumper figure. |
| `body.box.bolt` | Pickup box to frame bolts | 6 | Step bolt 1/2-13 × 3-3/4 in with lock nut (Ford catalog, Styleside) | Standard Grade 5/8 fastener torque by diameter | any | B | S815 S820 | Three each side for the short Styleside box in 1985–86: a table of owners' measurements on the hosting site, which agrees with the 1985-on drawing's three positions a side. Forum posts say six or eight. No factory torque; a forum quotes 40–70 ft-lb (C). |
| `body.tailgate_latch_{lh,rh}.screw` | {Left,Right} tailgate latch screws | 2 | Not published | 17–25 ft-lb | any | B | S809 | |
| `body.tailgate_handle.screw` | Tailgate handle screws | 3 | Not published | 7–10 ft-lb | any | B | S809 | |
| `body.tailgate_latch_bracket.screw` | Latch bracket to tailgate screws | 2 | Not published | 17–25 ft-lb | any | B | S809 | Reached after the handle is off. |
| `body.door_{lh,rh}.hinge_screw` | {Left,Right} door hinge to pillar screws | 6 | Ford 388053; thread not published | 14–24 ft-lb | any | B | S810 | Two hinges a door, three screws each into the pillar, counted on the hinge figure. The screws from each hinge into the door are not countable on that figure and are not modelled. |
| `body.seat.track_bolt` | Seat track to floor bolts | 4 | Ford N605920-S on one track, 384871-S on the other; threads not published | Standard Grade 5/8 fastener torque by diameter | any | B | S816 | Two per track, one at each end, counted on the catalog's seat track drawing. |

### Body procedures

No factory procedure was found for removing the cab, the box or the radiator support.

**Hood** (S804): remove the two link bolts, then the hinge bolts, and lift the hood off with a helper.

**Grille** (S803): remove the one screw at the hood latch brace, the two screws each side, and the three upper screws.

**Front fender** (S803):

1. Remove the headlamp assembly.
2. Remove the screws to the radiator support, upper and lower.
3. Remove the screw at the lower rear corner of the cab, and the one reached from inside the cab into the cowl.
4. Remove the screws at the top rear into the cowl extension.
5. Remove the screws round the wheel opening and the bolts along the top of the apron.
6. Right side: unbolt the battery tray and free the main harness. Left side: free the hood latch cable.
7. Remove the hood prop spring screw.

**Tailgate** (S809): unhook the support straps at the pillar pivots, lift the tailgate off the right hinge, then pull it off the left. Handle and latch bracket: remove the three handle screws and disconnect the release links, then remove the two latch bracket screws.

**Other estimates.** Beyond the rows above, the frame's crossmember positions and shapes, the rails' section and kick-up, and the body mount brackets (drawn as part of the rails) are drawing choices (`blender/assets/chassis/layout.py`, `frame.py` and `blender/assets/common/truck.py`). The body is hung on stations set in `layout.py` from the 1982 side view and the brochure's photos: the dash panel 26.0 in behind the front axle, the cowl top 46.0 in above the ground, the cab's back panel 76.8 in behind the front axle, and the windshield, door opening, floor, tunnel, belt and roof between them. Every panel shape, pressing, lamp and trim detail not printed is a drawing proportion; the body side's crease runs unbroken from the fender through the doors to the box. The floor hump, the lever holes and the instrument panel's lower edges are shaped round the drawn transmission, transfer case, levers and steering column. Threads not printed are drawn as: radiator support mount bolt 1/2 × 3.94 in (Ford prints M12 × 1.75 × 100 mm), grille, moulding and hood latch screws 1/4 in, hood link bolts 5/16 in, fender-to-cab bolt 3/8 in, fender-to-cowl screw 5/16 in, bumper bolts 7/16 × 3.4 in, door hinge screws 5/16 in, seat track bolts 3/8 in, tailgate latch and latch bracket screws 1/4 in, tailgate handle screws No. 10.

## Brake hydraulics

From the Ford shop manual sections for the pedal, master cylinder and valves and for the Bendix dash-mounted booster (S805 S806). The hosting page does not print the year; the content is 1984–86.

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Booster | Bendix single diaphragm, 11 in, dash mounted; replaced as a unit, only the check valve is serviced | B | S806 |
| Master cylinder | One-piece body with two reservoirs side by side under one cover held by a wire bail. The front reservoir feeds the rear brakes; the rear reservoir feeds the front. Body material not stated. | B | S805 |
| Combination valve | Pressure differential and proportioning valve with the brake warning switch in its top. Position read from the figure (C): on a bracket below the master cylinder at the driver-side frame rail. The text says it is held "to the mounting bracket or frame rail". | B | S805 |
| Lines at the valve | Five: two from the master cylinder, one to each front brake, one to the rear | B | S805 |
| Line and fitting sizes | Not found | U | — |
| Booster vacuum | Hose from the intake manifold to the booster check valve, a clamp at each end | B | S805 S806 |
| Fluid | Ford Heavy Duty Brake Fluid C6AZ-19542-A or -B (Ford specification ESA-M6C25-A) or an equivalent, to within 1/4 in of the top. A DOT grade was not recorded from the page. | B | S805 |

```parttree
brakes | Brake hydraulics and pedals | - | asset:chassis_body
  brakes.master_cylinder | Master cylinder, dual reservoir | cast_iron | unit
  brakes.booster | Vacuum brake booster | paint_chassis_black | unit
  brakes.check_valve | Booster check valve | plastic_natural
  brakes.vacuum_hose | Booster vacuum hose | rubber_black | hose
  brakes.combination_valve | Combination (proportioning) valve | brass | unit
  brakes.valve_bracket | Combination valve bracket | steel_stamped
  brakes.line_mc_{1,2} | Master cylinder to valve tube {1,2} | steel_machined
  brakes.line_front_{lh,rh} | Valve to {left,right} front brake tube | steel_machined
  brakes.line_rear | Valve to rear brake tube | steel_machined
  brakes.pedal | Brake pedal and stoplamp switch | steel_stamped
  brakes.clutch_pedal | Clutch pedal | steel_stamped
  brakes.accelerator_pedal | Accelerator pedal | steel_stamped
  brakes.pedal_shaft | Pedal shaft | steel_machined
  brakes.pedal_support | Pedal support, carrying the pedals, the booster and the column support | steel_stamped
```

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `brakes.master_cylinder.nut` | Master cylinder to booster nuts | 2 | On two studs; size not published | 13–25 ft-lb | any | B | S805 S806 | Check the booster push rod length first. |
| `brakes.booster.nut` | Booster to dash and pedal support nuts | TBD | Not published | 13–25 ft-lb | any | B | S805 S806 | Reached from inside the cab. |
| `brakes.combination_valve.screw` | Combination valve to bracket screw | TBD | Not published | 14–19 ft-lb | any | B | S805 | The text is singular on installation and plural on removal. |
| `brakes.combination_valve.tube_nut` | Brake tube nuts at the valve | 5 | Not published | No published torque (tube nut) | any | B | S805 | The manual says only to tighten the tube nuts securely. |
| `brakes.valve_bracket.bolt` | Valve bracket to frame bolt and nut | TBD | Not published | 28–36 ft-lb | any | B | S805 | |
| `brakes.pedal.shaft_nut` | Brake pedal shaft nut, manual transmission | 1 | Not published | 21–30 ft-lb | single | B | S805 | |

**Master cylinder** (S805): pump the pedal with the engine off to exhaust the vacuum; disconnect the two lines; remove the two nuts. Before installing, set the booster push rod to 0.980–0.995 in from the booster face.

**Booster** (S806): disconnect the stoplamp switch; prop the master cylinder; remove the vacuum hose and check valve; remove the master cylinder nuts and pull the cylinder forward on its lines; inside the cab remove the cotter pin and slide the switch, spacers and bushing off the pedal pin; remove the booster-to-dash nuts.

**Combination valve** (S805): unplug the warning switch; disconnect the five lines; remove the valve screws. Bleed afterwards.

**Other estimates.** The booster's depth (4.2 in over both shells) and its place on the dash panel ahead of the driver, the pedal support under the instrument panel, all three pedals' shapes, the accelerator's bracket and place (right of the brake pedal), the combination valve bracket at the left rail, the vacuum hose route and every steel line's route are drawing choices (`blender/assets/chassis/brakes.py`). Line sizes were not found: every line is drawn 3/16 in outside diameter. The rear line runs back in the top outer corner of the left rail's channel. The vacuum hose is drawn 0.8 in outside, the master cylinder studs 3/8 in and the pedal shaft 1/2 in.

## Steering gear and column

From the 1985 shop manual section for the Ford integral power steering gear (S807) and an undated section of the same era for the column (S808); the 1987 manual and Chilton are cross-checks (S602 S603).

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Gear | Ford integral power gear, recirculating ball with torsion bar valve, 17:1, 4 turns lock to lock, on the frame side rail | B | S807 |
| Fluid | Type F, about 1.6 pt in the gear | B | S807 |
| Coupling | Flex coupling on the gear input shaft with one pinch bolt on an indexing flat, then a slip-joint intermediate shaft up to the column | B | S807 S808 |
| Column | Passes through a floor opening with a cover plate; hangs from the pedal support bracket on a support bracket with two bolts | B | S808 |

```parttree
steering | Steering gear, column and hoses | - | asset:chassis_body
  steering.gear | Power steering gear | cast_iron | unit
  steering.pitman_arm | Pitman arm | steel_machined
  steering.flex_coupling | Flex coupling | rubber_black
  steering.intermediate_shaft | Intermediate shaft | steel_machined
  steering.column | Steering column | paint_chassis_black
  steering.wheel | Steering wheel | plastic_black
  steering.horn_pad | Horn pad | plastic_black
  steering.pressure_hose | Power steering pressure hose | rubber_black | hose
  steering.return_hose | Power steering return hose | rubber_black | hose
```

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `steering.gear.bolt` | Steering gear to frame bolts | 3 | Not published | 54–66 ft-lb | any | B | S807 S602 S603 S821 S813 | Disputed: 54–66 is the 1985 and 1987 factory figure; Chilton's 1981–86 row prints 65–75. The row uses the factory figure; 65 ft-lb is the one value inside both. Count: replacement gears for this truck have three mounting holes, and Ford's frame drawing shows three bosses on the left rail. |
| `steering.pitman_arm.nut` | Pitman arm nut and washer | 1 | Not published | 170–230 ft-lb | single | A | S807 S602 S603 | Disputed: the text, the drawing and Chilton print 170–230; one specification table in the same section prints 190–230 beside the same metric figure. The row uses 170–230. Wheels straight ahead. The arm needs a puller. |
| `steering.flex_coupling.bolt` | Flex coupling to gear input shaft bolt | 1 | Not published | 28–34 ft-lb | single | A | S807 S808 S602 | Disputed: 25–34 in the steering gear section, 28–35 in the column section. 28–34 satisfies both. Align the flats. |
| `steering.intermediate_shaft.coupling_nut` | Intermediate shaft to flex coupling nuts | TBD | Not published | 17–21 ft-lb | any | B | S808 | Large and small pins match large and small cutouts. |
| `steering.intermediate_shaft.column_bolt` | Intermediate shaft to column bolt and nut | 1 | Square-shouldered bolt | 45–59 ft-lb | single | B | S808 | |
| `steering.intermediate_shaft.pot_joint_nut` | Intermediate shaft pot joint nut | TBD | Ford 801206; thread not published | 35–50 ft-lb | any | B | S808 | The table's line reads "pot joint to steering shaft and flex coupling nut"; how it relates to the two rows above is not clear from the section. |
| `steering.column.support_bolt` | Column support bracket to pedal support bolts | 2 | Ford 56341; thread not published | 19–27 ft-lb | any | B | S808 | |
| `steering.column.bracket_nut` | Column support bracket to column nuts | TBD | Ford 383481; thread not published | 13–38 ft-lb | any | B | S808 | Turn signal wiring goes on the outboard side of the column. |
| `steering.column.cover_plate_screw` | Floor opening cover plate screws | TBD | Not published | 6–10 ft-lb | any | B | S808 | The clamp bolt is 8–18 ft-lb. |
| `steering.wheel.nut` | Steering wheel nut | 1 | Not published | 30–42 ft-lb | single | B | S808 | Use a puller; do not hammer. |
| `steering.horn_pad.screw` | Horn pad screws | TBD | Not published | 7–11 in-lb | any | B | S808 | One under each steering wheel spoke. |
| `steering.pressure_hose.gear_nut` | Pressure hose fitting at the gear | 1 | Not published | 16–25 ft-lb | single | B | S807 S202 | Disputed: 16–25 in the 1985 gear section, 14–29 in the 1980 pump table. 16–25 satisfies both. |
| `steering.pressure_hose.pump_nut` | Pressure hose tube nut at the pump | 1 | Tube nut; use a tube-nut wrench | 10–15 ft-lb | single | B | S202 | 1980 factory table. |
| `steering.return_hose.gear_nut` | Return hose fitting at the gear | 1 | Not published | 25–32 ft-lb | single | B | S807 S202 | Disputed: 25–34 in the 1985 gear section, 17–32 in the 1980 pump table. 25–32 satisfies both. |
| `steering.return_hose.clamp` | Return hose clamp at the pump | 1 | Hose clamp | 12–24 in-lb | single | B | S202 S807 | |

**Steering gear** (S807):

1. Disconnect and plug the pressure and return lines.
2. Remove the flex coupling bolt.
3. Remove the Pitman arm nut and washer and pull the arm off the sector shaft.
4. Support the gear, remove the gear-to-frame bolts and work the gear free of the flex coupling.

Install with the steering wheel spokes horizontal and the input shaft centred with its flat down.

**Other estimates.** The column's angle (32 degrees above level), the 16 in wheel and its reach (27.5 in from the dash panel along the column), the column's 2.0 in jacket, the intermediate shaft (0.8 in), the gear's piston housing (3.6 in), the hose routes and sizes (pressure hose 0.75 in and return hose 0.66 in outside), the column support bracket and the floor cover plate are drawing choices (`blender/assets/chassis/steering.py`). Threads not printed are drawn as: gear bolts 7/16 in, Pitman arm nut 3/4 in, coupling bolt 3/8 in, column bolt 7/16 in, support bolts 5/16 in, wheel nut 1/2 in.

## Electrical: ignition, charging, starting, tank selector

This truck left the factory with EEC-IV and a TFI ignition. It now runs **Duraspark II**. Two things follow:

- The ignition tables below show how Ford wired a Duraspark II F-series. The 1981 and 1986 factory wiring manuals agree on every circuit number and colour (S401 S407). In the 1986 manual the Duraspark 4.9L engine views are captioned "(Canada)"; the 50-state 4.9L view shows the TFI module and EEC-IV, which is what this truck was built with.
- The module's own six wires belong to the module and are rated A. The harness wires on the engine side of connectors C323 and C325 are rated B: they are Ford's Duraspark II harness, and whether the conversion used one is not known. The cab-side circuits (16, 20, 32 and 262) are in this truck's own 1986 harness and are rated A.
- How this particular truck was converted (donor harness or hand splices, and where its coil feed really comes from) is not in any document. Trace it on the truck before trusting the overlay for diagnosis.

Ford's wiring manuals label splices S101, S216 and so on. They are written here as "splice 216" so that they cannot be mistaken for the source ids used in this document.

### Wire colour codes

Ford's table is the same in the 1981 and 1986 wiring manuals (S406 S408). The first colour is the wire's base colour and the second is its stripe.

| Code | Colour | Code | Colour | Code | Colour |
| --- | --- | --- | --- | --- | --- |
| BK | Black | GY | Gray | PK | Pink |
| BR | Brown | LB | Light blue | P | Purple |
| DB | Dark blue | LG | Light green | R | Red |
| DG | Dark green | N | Natural | T | Tan |
| GR | Green | O | Orange | W | White |
| BL | Blue | Y | Yellow | | |

The 1981 manual marks some wires with dots or hash marks instead of a stripe (for example orange with yellow hash marks). The 1986 manual dropped those marks; base and second colours are unchanged (S406 S408).

### Duraspark II module pinout

The blue-grommet module has two connectors. **The colours cross at the two-wire connector**: the module's white wire mates with the harness red wire, and the module's red wire mates with the harness white wire. This is read from the factory diagram in both years (S401 S407).

| Connector | Module wire | Mates with harness wire | Circuit | Goes to | Function |
| --- | --- | --- | --- | --- | --- |
| C321 (black, 3 cavities, 2 used) | White | Red / light blue stripe | 32 | Ignition switch START | Start signal |
| C321 | Red | White / light blue stripe | 20 | Ignition switch RUN, via splice 401 | Module run power |
| C323 (black, 4 cavities) | Orange | Orange / yellow stripe | 144 | Distributor pickup, via C322 | Pickup signal |
| C323 | Purple | Purple / light blue stripe | 147 | Distributor pickup, via C322 | Pickup signal |
| C323 | Black / light green stripe as printed in 1981 and 1986; plain black in the 1980 manual and in specialist write-ups | Black / light green stripe | 60 | Distributor, grounded inside it, via C322 | Module ground |
| C323 | Dark green | Dark green / yellow stripe | 11 | Coil TACH terminal, with a branch to the tachometer | Coil switching |

The manuals show these in schematic order only. The physical cavity positions in each connector were not found.

### Coil and ballast

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Coil terminal names | BATT and TACH | A | S401 S407 |
| Wire on BATT | Red / light green, circuit 16, from splice 216 through connector C325 | A | S401 S407 |
| Wire on TACH | Dark green / yellow, circuit 11, from the module's dark green wire | A | S401 S407 |
| Ballast | A resistance wire in the harness, not a ceramic block: 1.1 ohm (1986: 1.1 ± 0.05 ohm). It sits in circuit 16 between splice 401 (near the headlamp switch) and splice 216 (near the module takeout). A specialist article gives 0.8–1.6 ohm for Duraspark II in general. | A | S401 S402 S407 S420 |
| Start bypass | Ignition switch terminal I2, closed in START only, circuit 262 brown / pink, joins at splice 216 downstream of the resistance wire. A specialist article on Duraspark II in general has the bypass come from the starter relay's I terminal instead; the F-series manuals leave that terminal unused. A converted truck could have either. | A | S401 S407 S411 S420 |
| Coil primary resistance | 1.13–1.23 ohm (1986 manual); 1.17 ohm (1981 manual) | A | S401 S407 |
| Coil secondary resistance | 7.7–9.3 k ohm | A | S401 S407 |
| Pickup coil resistance | 400–1000 ohm between the two pickup leads; more than 70 k ohm from each lead to ground | A | S401 S407 |
| Duraspark II coil, 300 six | Ford D5AZ-12029-A (Motorcraft DG-314), 1980–83 | A | S413 |
| Duraspark II module, 300 six | Ford D9VZ-12A199-A (Motorcraft DY-184-C), remote mounted | A | S413 |
| Coil markings and horseshoe connector layout | Not found in a factory source | U | — |

A second, different resistance wire (8 to 9 ohm) in the instrument panel harness feeds the gauge voltage regulator. It is not the ignition ballast (S403).

### What the 1986 harness already provides

Read from the 1986 factory diagram for the EEC-IV 4.9L, which is the harness this truck was built with (S401):

- Connector C321 on the left fender apron carries circuit 20 (run) and circuit 32 (start), the same two circuits the Duraspark II module needs.
- Connector C325, beside it, carries circuit 16 from splice 216: the resistance wire and the start bypass are both still in the 1986 harness upstream of it.
- The tach lead is circuit 11, dark green / yellow.
- On the EEC truck, circuit 20 also feeds the coil at full voltage through a splice drawn beyond C321 and C325. A Duraspark II coil must be fed through the resistance wire instead, so **measure coil BATT voltage in RUN on the truck.**

### Wire runs

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.ign.module_white` | Ignition module pigtail | Ignition module | Connector C321 | W | 32 | Start signal into the module. Mates with the red / light blue harness wire. | A | S401 S407 |
| `elec.ign.module_red` | Ignition module pigtail | Ignition module | Connector C321 | R | 20 | Run power into the module. Mates with the white / light blue harness wire. | A | S401 S407 |
| `elec.ign.module_orange` | Ignition module pigtail | Ignition module | Connector C323 | O | 144 | Pickup signal | A | S401 S407 |
| `elec.ign.module_purple` | Ignition module pigtail | Ignition module | Connector C323 | P | 147 | Pickup signal | A | S401 S407 |
| `elec.ign.module_black` | Ignition module pigtail | Ignition module | Connector C323 | BK/LG | 60 | Module ground. Printed BK/LG at the module in the 1981 and 1986 manuals; plain BK in the 1980 manual and in specialist write-ups. Look at the module. | B | S401 S407 S411 S420 |
| `elec.ign.module_green` | Ignition module pigtail | Ignition module | Connector C323 | DG | 11 | Coil switching output | A | S401 S407 |
| `elec.ign.w20` | Ignition | Ignition switch I1 (RUN), via splice 401 | Connector C321 | W/LB | 20 | Module run power | A | S401 S407 |
| `elec.ign.w32` | Ignition | Circuit 32 after connector C121 | Connector C321 | R/LB | 32 | Start signal to the module | A | S401 S407 |
| `elec.ign.w144` | Ignition | Connector C323 | Distributor connector C322 | O/Y | 144 | Pickup signal | B | S401 S407 |
| `elec.ign.w147` | Ignition | Connector C323 | Distributor connector C322 | P/LB | 147 | Pickup signal | B | S401 S407 |
| `elec.ign.w60` | Ignition | Connector C323 | Distributor connector C322 | BK/LG | 60 | Ground, terminated inside the distributor | B | S401 S407 |
| `elec.ign.w11` | Ignition | Connector C323 | Coil TACH terminal | DG/Y | 11 | Coil primary switching | B | S401 S407 |
| `elec.ign.w11_tach` | Ignition | Circuit 11 at connector C323 | Instrument cluster connector C208A pin 11 | DG/Y | 11 | Tachometer signal, through connector C169. The factory page marks this branch 8-cylinder only (the site owner's annotation disagrees), and a base cluster has no tachometer. Not expected on this truck. | C | S401 S403 |
| `elec.ign.w16_resistor` | Ignition | Ignition switch I1 (RUN), via splice 401 | Splice 216 | R/LG | 16 | Run feed to the coil through the 1.1 ohm resistance wire | A | S401 S402 S407 |
| `elec.ign.w262` | Ignition | Ignition switch I2 (START only) | Splice 216 | BR/PK | 262 | Start bypass: full battery voltage to the coil while cranking | A | S401 S407 S411 |
| `elec.ign.w16_coil` | Ignition | Splice 216 | Connector C325, then coil BATT terminal | R/LG | 16 | Coil primary feed | B | S401 S407 |
| `elec.pwr.w37_ign` | Power distribution | Fuse link M (14 gauge, green) | Ignition switch BATT terminals, via splice 208 | Y | 37 | Feed to the ignition switch, hot at all times | A | S401 S402 |
| `elec.pwr.w38_lights` | Power distribution | Fuse link L (16 gauge, orange) | Main light switch and fuse panel | BK/O | 38 | Headlamp switch supply | A | S402 |
| `elec.chg.w38_shunt` | Charging | Fuse link J at the starter relay, via splice 203 | Splice 202 | BK/O | 38 | This length of wire is the ammeter shunt | A | S402 |
| `elec.chg.w38_output` | Charging | Splice 202, via splice 204 | Alternator output (connector C185, both B+ terminals) | BK/O | 38 | Alternator output | A | S402 |
| `elec.chg.w36` | Charging | Splice 203 | Regulator terminal A (connector C186) | Y/W | 36 | Battery sense and field supply | A | S402 |
| `elec.chg.w904` | Charging | Run feed at splice 401, via connector C610 | Regulator (connector C186) | LG/R | 904 | Regulator turn-on. The factory page lands it on terminal I; the site owner's correction and the 1985 diagram put it on S. | A | S402 S412 |
| `elec.chg.w4` | Charging | Alternator stator terminal S (connector C185) | Choke heater, via connectors C233 and C231 | W/BK | 4 | Stator voltage to the electric choke | A | S402 |
| `elec.chg.w655` | Charging | Splice 203 side of the shunt | Ammeter, via connectors C610 and C208A | R/O | 655 | Ammeter lead | A | S402 |
| `elec.chg.w654` | Charging | Splice 202 side of the shunt | Ammeter, via connectors C610 and C208A | Y/LG | 654 | Ammeter lead | A | S402 |
| `elec.chg.w37` | Charging | Splice 202 | Splice 101, via connector C610 | Y | 37 | Feed toward fuse links L and M | A | S402 |
| `elec.chg_ext.w36` | Charging, external regulator variant | Splice 203 | Fender-mounted regulator terminal A | Y/W | 36 | Battery sense (1985 diagram). The 1981 diagram has circuits 36 and 38 the other way round. | B | S412 S410 |
| `elec.chg_ext.w35` | Charging, external regulator variant | Fender-mounted regulator terminal F | Alternator field terminal F | O/LB | 35 | Field (1985 diagram) | B | S412 |
| `elec.chg_ext.w904` | Charging, external regulator variant | Run feed, via connector C610 | Fender-mounted regulator terminal S | LG/R | 904 | Regulator turn-on on ammeter trucks (1985 diagram) | B | S412 |
| `elec.start.cable_battery` | Starting | Battery positive | Starter relay battery stud | R | — | Battery cable, 10 in long (Ford D1PZ-14300-AG) | A | S401 S415 |
| `elec.start.cable_starter` | Starting | Starter relay starter stud | Starter motor | R | — | Starter cable, 45-1/2 in long (Ford E1TZ-14431-B). Drawn red in 1986, black in 1981. | A | S401 S407 S415 |
| `elec.start.w32_switch` | Starting | Ignition switch ST | Clutch lockout switch (connector C190) | R/LB | 32 | Start command | A | S401 |
| `elec.start.w32_relay` | Starting | Clutch lockout switch, via connectors C121 and C128 | Starter relay small terminal | R/LB | 32 | Energises the relay. Switch is closed with the clutch pedal down. | A | S401 |
| `elec.start.cable_ground` | Starting | Battery negative | Ground G203 on the right side of the engine | BK | 57 | Main ground cable | A | S401 S404 |
| `elec.gnd.engine_body` | Grounds | Ground G208 on the left side of the engine | Dash panel: ground G209 on the start and ignition page, ground G710 on the grounds page | BK | — | Engine-to-body ground. The two pages name different body ends, and the grounds page labels G710 "FRAME" while listing it on the left side of the dash panel. | B | S401 S404 S416 |
| `elec.fuel.w973` | Tank selector | Fuse panel position 15 (10 A), hot in START or RUN | Selector switch terminal 2 | R | 973 | Switch supply | A | S403 S405 |
| `elec.fuel.w674` | Tank selector | Selector switch terminal 1 | Selector valve solenoid, via connector C127 | BR/W | 674 | Energises the valve when the front tank is selected | A | S403 |
| `elec.fuel.w57_valve` | Tank selector | Selector valve solenoid | Ground G701, via splice 155 and connector C127 | BK | 57 | Solenoid ground | A | S403 |
| `elec.fuel.w29` | Tank selector | Selector switch terminal 5 | Fuel gauge, via connector C208A pin 4 | Y/W | 29 | Gauge signal, common | A | S403 |
| `elec.fuel.w673` | Tank selector | Selector switch terminal 4 (FRONT) | Front tank sender, via connector C127 | DB/Y | 673 | Front sender | A | S403 |
| `elec.fuel.w675` | Tank selector | Selector switch terminal 6 (REAR) | Rear tank sender, via connector C127 | Y/LB | 675 | Rear sender | A | S403 |
| `elec.fuel.w57_senders` | Tank selector | Both tank senders | Ground G701, via splices 154 and 155 and connector C127 | BK | 57 | Sender grounds | A | S403 |
| `elec.fuel.w30` | Tank selector | Ignition feed, hot in RUN or ACC | Instrument voltage regulator, via an 8 to 9 ohm resistance wire and connector C208A pin 1, where it becomes circuit 48 | BK/LG | 30 | Gauge supply | A | S403 |

### How the tank selector works on the 4.9L

The dash switch itself switches the fuel gauge between the two senders. The frame-mounted valve is a **solenoid** with two wires (circuit 674 and ground) and only switches the fuel source. Ford's diagram notes that the solenoid "OPERATES WHEN FRONT TANK IS SELECTED" (S403), so with the solenoid off the engine draws from the rear tank. Ford's text says the 6.9L, 5.0L and 7.5L use motor-driven valves; the six-terminal switch is drawn on the page for the 7.5L and the 5.8L four-barrel over 8500 lb. Neither applies to this truck.

The 4.9L diagram shows five wires at the switch (circuits 29, 673, 674, 675 and 973), which matches the 5-terminal switch in the parts catalog. That match is an inference from the two documents, not a statement in either.

### Connectors

The wiring manual identifies no single bulkhead connector. The harness passes through the dash panel on the driver side and breaks at a group of inline connectors (S402).

| Connector | Location | Body | Circuits | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| C121 | Below the junction block, left side of dash panel | 8 cavities | 32 (start) | A | S401 |
| C127 | Below the junction block, left side of dash panel | Gray, 4 cavities | 673, 675, 674, 57 (senders, selector valve, ground) | A | S403 S404 |
| C128 | Left side of the centre crossmember | Gray, 18 cavities | 32 (start) | A | S401 |
| C190 | At the clutch lockout switch, on top of the clutch pedal (if the truck has the switch) | Gray, 2 cavities | 32 | A | S401 |
| C208A | On the instrument cluster | Gray, 18 cavities | Ammeter 654 and 655, fuel gauge 29, tach 11 and 60, gauge feed 48 | A | S402 S403 |
| C321 | Left fender apron near the ignition module | Black, 3 cavities | 20 (run), 32 (start) | A | S401 |
| C322 | At the distributor | Black, 3 cavities | 144, 147, 60 | A | S401 S407 |
| C323 | At the ignition module | Black, 4 cavities | 144, 147, 60, 11 | A | S401 S407 |
| C325 | Left fender apron near the ignition module | Black, 4 cavities | 16 (coil feed), 39 (temperature sender), 31 (oil pressure sender) | A | S401 S403 |
| C610 | Below the voltage regulator, top of the right front wheel well. A factory connector drawing of unstated year seems to read left-hand forward; the scan is poor. | Brown, 4 cavities | 655, 654, 904, 37 | A | S402 S417 |
| C185, C186 | On the alternator (integral-regulator version) | 3 cavities each | B+, B+, S and A, S, I | A | S402 |

### Component locations

| Component | Location | Conf | Src |
| --- | --- | --- | --- |
| Ignition module | Left inner fender well, with its connectors on short leads beside it | A | S401 S407 S409 |
| Ignition coil | Read from figures: left side of the engine in its own bracket, low and forward of the distributor. The wiring manuals' text says only "At distributor". The conversion may have put it elsewhere. | C | S401 S407 S413 |
| Distributor | Left side of the block (the figures' titles); about mid-length (read from the figures) | C | S401 S407 |
| Starter relay | Right fender apron (printed). Beside the battery, screwed on through its bracket (catalog illustration); it grounds through the mounting. | A | S401 S402 S415 |
| Fuse links | Bundled at the starter relay battery stud. Links L and M sit apart, "near RH fender apron and dash panel", fed from splice 101 through connector C610. | A | S402 |
| Voltage regulator, if external | Right fender apron (printed); drawn just below and behind the starter relay | A | S402 S410 |
| Battery | Right front of the engine compartment (read from the catalog illustration) | C | S415 |
| Alternator | Right side of the engine, low at the front (read from figures) | C | S407 S414 |
| Starter motor | Rear lower right side of the engine (printed); below the exhaust manifold (figure) | A | S402 S407 |
| Battery ground on engine (G203) | Right side of the engine | A | S404 |
| Engine ground (G208) | Left side of the engine, near the throttle solenoid | A | S401 S404 |
| Body ground (G710) | Left side of the dash panel | A | S402 S404 |
| Main interior ground (G701) | Behind the instrument panel near the right side of the radio | A | S404 |
| Clutch lockout switch | On a bracket on top of the clutch pedal. Drawn for 1986 manual-transmission trucks; whether this truck has one is not established. | A | S401 |
| Tank selector switch | Centre of the instrument panel | A | S403 |
| Tank selector valve | Left frame rail behind the cab | A | S403 |
| Oil pressure sender | Left rear of the engine at the oil filter | A | S401 S403 |
| Coolant temperature sender | Rear right side of the cylinder head | A | S403 |
| Fuse panel | Behind the left side of the instrument panel | A | S402 S405 |

### Part tree

```parttree
elec | Electrical | - | asset:chassis_body
  elec.battery | Battery | plastic_black | unit
  elec.battery_tray | Battery tray | paint_chassis_black
  elec.battery_clamp | Battery hold-down clamp and hook bolts | zinc_plated
  elec.starter_relay | Starter relay | plastic_black | unit
  elec.fuse_links | Fuse link bundle at the starter relay | rubber_black
  elec.ign_module | Duraspark II ignition module, blue grommet | aluminum_cast | unit
  elec.c321 | Connector C321, module two-wire | plastic_black | connector
  elec.c323 | Connector C323, module four-wire | plastic_black | connector
  elec.c325 | Connector C325, coil feed and senders | plastic_black | connector
  elec.c322 | Connector C322, distributor | plastic_black | connector
  elec.c610 | Connector C610, charge and ammeter | plastic_natural | connector
  elec.c121 | Connector C121, start circuit | plastic_black | connector
  elec.c127 | Connector C127, fuel senders and valve | plastic_black | connector
  elec.regulator | Voltage regulator, external (only if the truck has one) | steel_stamped | unit
  elec.dash_grommet | Dash panel harness grommet | rubber_black
  elec.clutch_switch | Clutch lockout switch (confirm on the truck) | plastic_black | unit
  elec.selector_switch | Fuel tank selector switch | plastic_black | unit
  elec.harness | Harness: chassis wires and cables | -
    elec.harness.loom_engine_rh | Harness covering, right apron from connector C610 to splice 101 | plastic_black
    elec.harness.loom_cowl | Harness covering, right apron and across the dash panel under the cowl | plastic_black
    elec.harness.loom_cab | Harness covering, through the dash panel grommet into the cab | plastic_black
    elec.harness.loom_apron_lh | Harness covering, left apron to the ignition module connectors | plastic_black
    elec.harness.loom_dash | Harness covering, under the instrument panel | plastic_black
    elec.harness.loom_column | Harness covering, down to the ignition switch on the column | plastic_black
    elec.harness.loom_alternator | Harness covering, relay splices to the alternator | plastic_black
    elec.harness.loom_frame | Harness covering, down the dash panel and along the left frame rail | plastic_black
    elec.harness.chg_w38_shunt | Ammeter shunt wire, splice 203 to splice 202 (circuit 38) | rubber_black | wire wire:elec.chg.w38_shunt
    elec.harness.chg_w38_output | Alternator output wire (circuit 38) | rubber_black | wire wire:elec.chg.w38_output
    elec.harness.chg_w36 | Regulator battery sense wire (circuit 36) | rubber_black | wire wire:elec.chg.w36
    elec.harness.chg_w904 | Regulator turn-on wire (circuit 904) | rubber_black | wire wire:elec.chg.w904
    elec.harness.chg_w4 | Choke heater wire (circuit 4) | rubber_black | wire wire:elec.chg.w4
    elec.harness.chg_w655 | Ammeter lead, splice 203 side (circuit 655) | rubber_black | wire wire:elec.chg.w655
    elec.harness.chg_w654 | Ammeter lead, splice 202 side (circuit 654) | rubber_black | wire wire:elec.chg.w654
    elec.harness.chg_w37 | Feed to splice 101 (circuit 37) | rubber_black | wire wire:elec.chg.w37
    elec.harness.chg_ext_w36 | External regulator variant: battery sense wire (circuit 36) | rubber_black | wire wire:elec.chg_ext.w36
    elec.harness.chg_ext_w35 | External regulator variant: field wire (circuit 35) | rubber_black | wire wire:elec.chg_ext.w35
    elec.harness.chg_ext_w904 | External regulator variant: turn-on wire (circuit 904) | rubber_black | wire wire:elec.chg_ext.w904
    elec.harness.pwr_w37_ign | Ignition switch feed (circuit 37) | rubber_black | wire wire:elec.pwr.w37_ign
    elec.harness.pwr_w38_lights | Light switch and fuse panel feed (circuit 38) | rubber_black | wire wire:elec.pwr.w38_lights
    elec.harness.start_cable_battery | Battery positive cable | rubber_black | wire wire:elec.start.cable_battery
    elec.harness.start_cable_starter | Starter cable | rubber_black | wire wire:elec.start.cable_starter
    elec.harness.start_cable_ground | Battery ground cable | rubber_black | wire wire:elec.start.cable_ground
    elec.harness.start_w32_switch | Start wire, ignition switch to clutch switch (circuit 32) | rubber_black | wire wire:elec.start.w32_switch
    elec.harness.start_w32_relay | Start wire, clutch switch to starter relay (circuit 32) | rubber_black | wire wire:elec.start.w32_relay
    elec.harness.gnd_engine_body | Engine-to-body ground strap | rubber_black | wire wire:elec.gnd.engine_body
    elec.harness.ign_module_white | Module pigtail, white (circuit 32) | rubber_black | wire wire:elec.ign.module_white
    elec.harness.ign_module_red | Module pigtail, red (circuit 20) | rubber_black | wire wire:elec.ign.module_red
    elec.harness.ign_module_orange | Module pigtail, orange (circuit 144) | rubber_black | wire wire:elec.ign.module_orange
    elec.harness.ign_module_purple | Module pigtail, purple (circuit 147) | rubber_black | wire wire:elec.ign.module_purple
    elec.harness.ign_module_black | Module pigtail, black (circuit 60) | rubber_black | wire wire:elec.ign.module_black
    elec.harness.ign_module_green | Module pigtail, green (circuit 11) | rubber_black | wire wire:elec.ign.module_green
    elec.harness.ign_w20 | Module run power wire (circuit 20) | rubber_black | wire wire:elec.ign.w20
    elec.harness.ign_w32 | Module start signal wire (circuit 32) | rubber_black | wire wire:elec.ign.w32
    elec.harness.ign_w144 | Pickup signal wire, harness end (circuit 144) | rubber_black | wire wire:elec.ign.w144
    elec.harness.ign_w147 | Pickup signal wire, harness end (circuit 147) | rubber_black | wire wire:elec.ign.w147
    elec.harness.ign_w60 | Module ground wire, harness end (circuit 60) | rubber_black | wire wire:elec.ign.w60
    elec.harness.ign_w11 | Coil switching wire, harness end (circuit 11) | rubber_black | wire wire:elec.ign.w11
    elec.harness.ign_w11_tach | Tachometer signal wire (circuit 11) | rubber_black | wire wire:elec.ign.w11_tach
    elec.harness.ign_w16_resistor | Coil resistance wire (circuit 16) | rubber_black | wire wire:elec.ign.w16_resistor
    elec.harness.ign_w262 | Start bypass wire (circuit 262) | rubber_black | wire wire:elec.ign.w262
    elec.harness.ign_w16_coil | Coil feed wire, harness end (circuit 16) | rubber_black | wire wire:elec.ign.w16_coil
    elec.harness.fuel_w973 | Selector switch supply wire (circuit 973) | rubber_black | wire wire:elec.fuel.w973
    elec.harness.fuel_w674 | Selector valve wire (circuit 674) | rubber_black | wire wire:elec.fuel.w674
    elec.harness.fuel_w57 | Selector ground, splice 155 to ground G701 (circuit 57) | rubber_black | wire wire:elec.fuel.w57_valve
    elec.harness.fuel_w57_valve | Selector valve ground wire (circuit 57) | rubber_black | wire wire:elec.fuel.w57_valve
    elec.harness.fuel_w57_mid | Front tank sender ground wire (circuit 57) | rubber_black | wire wire:elec.fuel.w57_senders
    elec.harness.fuel_w57_aft | Rear tank sender ground wire (circuit 57) | rubber_black | wire wire:elec.fuel.w57_senders
    elec.harness.fuel_w29 | Fuel gauge signal wire (circuit 29) | rubber_black | wire wire:elec.fuel.w29
    elec.harness.fuel_w673 | Front tank sender wire (circuit 673) | rubber_black | wire wire:elec.fuel.w673
    elec.harness.fuel_w675 | Rear tank sender wire (circuit 675) | rubber_black | wire wire:elec.fuel.w675
    elec.harness.fuel_w30 | Gauge supply wire (circuit 30) | rubber_black | wire wire:elec.fuel.w30
```

### Fasteners

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.ign_module.screw` | Ignition module to fender well | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | Count on the truck. |
| `elec.starter_relay.screw` | Starter relay to fender apron | TBD | Self-tapping screws through the relay bracket | No published torque (tapping screw) | any | B | S415 S401 | Count not printed. The relay grounds through its bracket; the wiring manual says to make sure the brackets are grounded tightly. |
| `elec.battery_clamp.nut` | Battery hold-down nuts | TBD | Ford 55734-S, on hook-ended bolts | No published torque (battery hold-down) | any | B | S219 | Count not printed. |
| `elec.battery_tray.screw` | Battery tray and support brace to fender screws | TBD | Ford N606677-S2 screw and washer; thread not published | 8–11 ft-lb | any | B | S803 | The same view prints 20–40 in-lb for a nut and washer without saying which joint it serves. |
| `elec.selector_switch.nut` | Selector switch to instrument panel nut | 1 | 1/2-28 | No published torque (panel nut) | single | A | S311 | |
| `elec.selector_switch.screw` | Selector switch retainer screw | 1 | No. 8-18 × 3/4 in pan head, cross recess, tapping | No published torque (tapping screw) | single | A | S311 | |

**Other estimates (chassis wiring).** Every wire, cable and connector position and route in the chassis model is a drawing choice (`blender/assets/chassis/electrical.py`), placed to clear the parts round it: the battery tray, clamp and hook bolts; the starter relay and the external regulator on the right apron; connector C610 and the harness up the right apron, over the cowl and into the cab through a grommet in the dash panel on the left; the left-apron branch to the ignition module's connectors C321, C323 and C325; the cab branches to the fuse panel, the instrument cluster, the ignition switch on top of the column, the clutch switch and the selector switch; connectors C121 and C127 behind the left kick panel; splices 101, 202, 203, 216 and 155; the frame harness down the dash panel into the left rail's channel and back to the selector valve and both senders. The ignition switch, fuse panel and instrument cluster are not drawn: their wires end where those parts would be. Splice 154 is not drawn on its own: the sender grounds meet at splice 155. Both charging versions (integral regulator, and external regulator on the apron) are drawn together. Wires are drawn 0.14 in over the insulation (14 to 18 gauge), the fuse links and circuit 38 0.2 in, the battery and starter cables 0.44 in and the ground cable 0.4 in; each bundle's covering is drawn as a plain sleeve. The cables come out shorter than the catalogue lengths: about 8 in of battery cable between the post clamp and the relay stud (catalogue 10 in overall, with its terminals) and about 38.6 in of starter cable (catalogue 45-1/2 in); the real cables have more slack. The battery is drawn to group 64, which is not settled (see Open items).

### Firing order and distributor

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Firing order | 1-5-3-6-2-4 | A | S206 S201 S203 |
| Cylinder numbering | Cylinder 1 at the front, 6 at the rear | B | S206 S205 S419 |
| Distributor rotation | Clockwise seen from above: printed on the 1986 service data figure and in Haynes, and drawn as an arrow in the 1983 service data. No statement in a Ford manual's text was found. | B | S206 S205 S419 |
| Cap construction | Large cap on a separate adapter ring over the housing | A | S413 S418 |
| Cap, 300 six Duraspark II | Ford E5DZ-12106-A (replaces D7DZ-12106-A) | A | S413 |
| Rotor | Ford E6TZ-12200-D | A | S413 |
| Cap adapter | Ford E3DZ-12A217-A | A | S413 |
| Coil | Canister coil in a bracket; Ford D5AZ-12029-A is the Duraspark II coil for the 300 six. Primary 1.13–1.23 ohm in the 1986 wiring manual (the 1981 manual prints 1.17 ohm), secondary 7.7–9.3 k-ohm. | A | S413 S401 S407 |
| Spark plugs | Six, on the left side of the head; gap 0.044 in. A Ford recall kit (91E05) for 1985–86 4.9L high-altitude calibrations lists BSF42C; Haynes lists BSF44C. Thread 18 mm (1986 dealer sheet); reach and seat type not found. | B | S206 S205 S603 S106 S229 |
| Vacuum advance | One diaphragm on the distributor. The 3/16 in hose size comes from a forum how-to only (C). | A | S413 S422 |

### Ignition hardware on the engine

How the cap is held to its adapter, the adapter to the housing, and the armature and stator inside were not found in any source; those parts carry no fastener groups until they are looked at. Where the No. 1 tower sits on the cap, and so where the rotor points with No. 1 firing, is likewise not in any source read: the model puts it at the rear and follows the firing order clockwise from there.

**Wiring in the engine model.** The ignition module is on the left fender apron, so it and its connectors belong to the chassis model. The engine model carries the engine end of the five harness wires that reach the engine: circuits 144, 147 and 60 from the distributor's plug, and circuits 11 and 16 from the coil's horseshoe connector. Each is a `wire` line below that names its row in "Wire runs", which is where its colour comes from. They stop together beside the engine, where the chassis harness will take over. The distributor's own pigtail is drawn as one black lead because its wire colours are not confirmed. The coil is on the cylinder head (1985 manual, S228); where on the head is an estimate. The colours of the stator's own three pigtail wires are commonly quoted as orange, purple and black, which is not confirmed by a factory source.

```parttree
eng
  eng.ign | Distributor, coil, wires and plugs | -
    eng.ign.plug_wire_{1..6} | No. {1..6} spark plug wire | rubber_black | wire
    eng.ign.coil_wire | Coil high-tension wire | rubber_black | wire
    eng.ign.plug_{1..6} | No. {1..6} spark plug | steel_machined | threaded
    eng.ign.cap | Distributor cap | plastic_black
    eng.ign.rotor | Rotor | plastic_black
    eng.ign.cap_adapter | Cap adapter ring | plastic_black
    eng.ign.armature | Armature | steel_machined
    eng.ign.stator | Stator (magnetic pickup) and pigtail | plastic_black
    eng.ign.vacuum_advance | Vacuum advance diaphragm | zinc_dichromate
    eng.ign.vacuum_hose | Distributor vacuum hose | rubber_black | hose
    eng.ign.dist_clamp | Distributor hold-down clamp | steel_stamped
    eng.ign.distributor | Distributor housing and shaft | aluminum_cast
    eng.ign.dist_o_ring | Distributor base O-ring | rubber_black | gasket
    eng.ign.coil_connector | Coil horseshoe connector | plastic_black | connector
    eng.ign.coil | Ignition coil | plastic_black | unit
    eng.ign.coil_bracket | Coil bracket | steel_stamped
    eng.ign.w144 | Pickup signal wire, engine end (circuit 144) | rubber_black | wire wire:elec.ign.w144
    eng.ign.w147 | Pickup signal wire, engine end (circuit 147) | rubber_black | wire wire:elec.ign.w147
    eng.ign.w60 | Distributor ground wire, engine end (circuit 60) | rubber_black | wire wire:elec.ign.w60
    eng.ign.w11 | Coil switching wire, engine end (circuit 11) | rubber_black | wire wire:elec.ign.w11
    eng.ign.w16 | Coil feed wire, engine end (circuit 16) | rubber_black | wire wire:elec.ign.w16_coil
```

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `eng.ign.dist_clamp.bolt` | Distributor hold-down bolt and lock washer | 1 | 5/16-18 × 7/8 in (1985 key; the 1980 and 1981 keys print 1 in); head size not published | 17–25 ft-lb | single | A | S201 S206 S203 S228 | The distributor also drives the oil pump through an intermediate shaft. |
| `eng.ign.coil_bracket.bolt` | Coil bracket to cylinder head bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S206 S201 | One procedure says "bolt" and another "bolts". |

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `eng.ign.plug_{1..6}` | 18 mm thread (1986 dealer sheet); reach, seat type and hex size not published | 10–15 ft-lb | A | S206 S201 S203 S603 S229 | Disputed: 10–15 in Ford's torque charts; the spark plug page of the 1986 service data prints 15–20. The row uses the chart figure; 15 ft-lb is the one value inside both. |

## On the road

How the truck goes in the live simulation (`src/sim/road.ts`). The tachometer and speedometer are worked out exactly from the gears, the transfer case, the axle and the tire. How fast the engine revs and the truck gathers speed are educated guesses, not worked out from power or weight: they make it rev from idle to the red line in about 0.8 s in neutral and reach 60 mph in about 16 s flat out. **No idle speed for this engine could be read in a Ford source, and no red line or cranking speed was found**: those rows say what they rest on.

| Dim ID | Dimension | Value | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `road.idle` | Curb idle, manual transmission | 650 rpm | C | S835 | Forum figures only: 650–700 rpm seen on an owner's 1986 4.9 manual truck, 600–700 rpm quoted from Chilton for 1985. The emission label under the hood rules |
| `road.cranking` | Starter cranking speed | 180 rpm | C | S836 | Ford gives 140–220 rpm for its 4 in starter on the 1993 Mustang; no figure for the 4.9 was found |
| `road.redline` | Most the engine is run to | 4000 rpm | U | — | Not published, and no tachometer was offered with the six. A guess, a little above the rated power speed of 3200 rpm (S229) |
| `road.tire_diameter` | Tire rolling diameter | 27.95 in | C | S837 | From 720–723 revolutions a mile for two current P235/75R15 tires; `truck.tire_diameter`, 28.88 in, is the unladen size |
| `road.rev_up` | Engine revving up in neutral, gas floored | 5000 rpm/s | U | — | A guess |
| `road.rev_down` | Engine dropping back in neutral, off the gas | 2000 rpm/s | U | — | A guess |
| `road.pull` | Pull flat out in top gear, low in the rev range | 0.15 g | U | — | A guess. Lower gears and low range pull harder by their ratios, up to the tires' grip |
| `road.top_speed` | Top speed | 85 mph | U | — | A guess; sets the air drag |

## Service jobs

The app's walkthroughs and its Shop Manual rules are written here, in terms of the part tree and the fastener rows above, so that a torque figure, a count or a tightening sequence is never written twice: a reassembly step shows the torque, size and sequence of the fastener row it names.

**Parts in the way** says what has to come off before a part or a fastener group can, beyond a part's own fasteners (a part is always held by the fastener groups whose id starts with its own). Reassembly runs the other way: a part goes back on only after the parts it was in the way of. Ids after `in the truck:` count only in the assembled truck, not on the workbench. **Comes off with it** lists parts that are carried away with the part, such as the manifolds that lift with the cylinder head. An assembly is removed as a unit only if it has a row here. Each row reads its order from a procedure in this document; rows rated C are the model's reading of a parts drawing where no procedure was found.

**Jobs** are fenced `job` blocks. A step reads `action ids | text | reassembly note`:

- `remove`: take off the parts and fastener groups named, in the order written. The text is the name of what comes off ("air cleaner"): the app writes "Remove air cleaner" and "Install air cleaner" from it, and adds the torque of every fastener group in the step when it goes back on. The note is for an order or a setting that matters on the way back, and nothing else.
- `note`: an action the model does not draw (draining, disconnecting a cable). Its text is for disassembly and its note for reassembly. A note with no reassembly text is left out of reassembly; a text of `-` leaves it out of disassembly.
- `show`: point at parts without removing them (the wiring tours).
- `after`: do another job's removal steps first. A step or job already pulled in is not repeated.

Keep every text to a few words. The app shows no sources: they stay here, in `src` and `basis`. A job whose `basis` says "no printed procedure" is in the order the parts come apart in the model, not a manual's.

A job whose id holds an `@` is written once for both sides: it becomes a left and a right job, with `lh` or `rh` for every `@`.

A step that names a fastener group with no verified count (`TBD` above) shows its torque, but the model draws no fasteners for it. Every job is checked by `npm run spec`: its ids must exist, and its steps must be possible in order under the Shop Manual rules.

### Vacuum hoses

Hose sizes are printed only for the choke pulldown; the distributor figure is an owner's. How the others branch on this truck has to be looked at.

| Vac ID | From | To | Inside diameter | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `eng.ign.vacuum_hose` | Carburetor | Distributor vacuum advance | 3/16 in | C | S422 |
| `eng.top.pcv_hose` | PCV valve, valve cover | Intake manifold | Not published | B | S228 |
| `brakes.vacuum_hose` | Intake manifold | Brake booster check valve | Not published | B | S805 |

### Supplies

What a job needs besides hand tools. A row applies when the job takes off any part or fastener in its "When" cell.

| Supply ID | When | Kind | Item | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `oil` | `eng.oil.drain_plug eng.oil.pan` | fluid | Engine oil, 6 qt with filter | A | S201 S206 |
| `coolant` | `cooling.upper_hose cooling.lower_hose cooling.radiator cooling.heater_hose_pump cooling.heater_hose_outlet` | fluid | Coolant, 13 qt | A | S206 |
| `gear_oil_np435` | `trans.case.drain_plug trans` | fluid | NP435 gear oil, SAE 85W-90, 6.5 US pt | B | S204 S502 |
| `atf_bw1345` | `tcase.drain_plug tcase` | fluid | Dexron II, 6.5 US pt | A | S501 S512 |
| `gear_oil_front` | `faxle.diff.carrier` | fluid | Hypoid gear oil SAE 90, 3.9 US pt (front) | A | S601 S602 |
| `gear_oil_rear` | `raxle.cover` | fluid | Hypoid gear oil SAE 90, 5.5 US pt (rear) | A | S701 S705 |
| `clutch_fluid` | `trans.clutch.slave trans.clutch.master` | fluid | DOT 3 fluid (clutch) | B | S204 S504 |
| `brake_fluid` | `brakes.master_cylinder brakes.combination_valve faxle.{lh,rh}.brake_hose raxle.{lh,rh}.wheel_cylinder` | fluid | Ford heavy-duty brake fluid C6AZ-19542 | B | S805 |
| `grease_bearing` | `faxle.{lh,rh}.hub_rotor` | fluid | Wheel bearing grease C1AZ-19590-B | A | S602 |
| `grease_yoke` | `driveline.front_shaft driveline.rear_shaft` | fluid | Grease, slip yoke splines | A | S508 |
| `grease_module` | `eng.tfi.module` | sealant | Silicone grease, module base | B | S206 |
| `seal_water_pump` | `eng.cool.water_pump` | sealant | Sealer, pump bolts and gasket | A | S206 S207 |
| `seal_flywheel` | `eng.rot.flywheel.bolt` | sealant | Pipe sealant with Teflon, flywheel bolts | A | S206 |
| `seal_tcase` | `tcase.cover` | sealant | Silicone sealer, case halves | A | S501 |
| `seal_front_diff` | `faxle.diff.carrier` | sealant | RTV, carrier face | A | S601 S602 |
| `seal_rear_cover` | `raxle.cover` | sealant | RTV silicone, rear cover | A | S701 |
| `graphite` | `eng.manifold` | sealant | Graphite grease, manifold faces | A | S201 S206 |
| `oil_head_bolts` | `eng.head.casting.bolt` | sealant | Oil, head bolt threads | A | S206 |
| `flange_holder` | `raxle.pinion.flange.nut faxle.diff.yoke.nut` | tool | Flange holder T57T-4851-B | A | S602 |
| `puller_wheel` | `steering.wheel` | tool | Steering wheel puller | B | S808 |
| `puller_gear` | `eng.front.cam_gear` | tool | Gear puller and installer | A | S201 |
| `puller_ps` | `eng.ps.pulley` | tool | Power steering pulley puller | A | S202 |

### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `eng.air_cleaner` | `eng.air_cleaner.cover.nut` | — | The wing nut holds the cover and the air cleaner on the carburetor stud | C | S308 |
| `eng.air_cleaner.element` | `eng.air_cleaner.cover` | — | Under the cover | C | S308 |
| `eng.top.valve_cover` | `eng.air_cleaner eng.top.pcv_valve` | `eng.top.oil_cap` | Valve cover: the air cleaner off and the PCV valve pulled out first | B | S201 |
| `eng.top.valve_cover_gasket` | `eng.top.valve_cover` | — | Under the cover | B | S201 |
| `eng.top.rocker_{1..12}` | `eng.top.valve_cover` | — | Under the valve cover | B | S206 S201 |
| `eng.top.pushrod` | `eng.top.rocker_{1..12}` | — | Rocker arms and pushrods: rockers off, then the pushrods lifted out | B | S206 S201 |
| `eng.top.tappet` | `eng.top.pushrod eng.top.pushrod_cover` | — | Tappets: pushrods out and the pushrod cover off first | B | S201 S203 |
| `eng.top.pushrod_cover_gasket` | `eng.top.pushrod_cover` | — | Under the cover | B | S201 |
| `eng.top.rocker_{1..12}.bolt` | `eng.top.valve_cover` | — | Under the valve cover | B | S206 S201 |
| `eng.head.casting.bolt` | `eng.top.valve_cover` | — | Cylinder head: the valve cover comes off before the head bolts | B | S206 |
| `eng.head.casting` | `eng.top.pushrod eng.ign.plug_wire_{1..6} eng.top.pcv_valve eng.top.pcv_hose eng.ign.vacuum_hose brakes.vacuum_hose elec.harness.chg_w4 cooling.upper_hose cooling.heater_hose_outlet exhaust.inlet_pipe.flange_nut` | `eng.manifold eng.carb eng.carb_stack eng.air_cleaner eng.throttle_bracket eng.ign.plug_{1..6} eng.cool.thermostat_housing eng.cool.thermostat eng.cool.thermostat_gasket eng.head.valve_spring eng.head.stem_seal eng.head.intake_valve eng.head.exhaust_valve eng.top.fulcrum_guide eng.top.rocker_{1..12}` | Cylinder head: the head lifts with both manifolds attached. The booster hose and the choke wire are on the manifold and the carburetor in the model. | B | S206 |
| `eng.head.gasket` | `eng.head.casting` | — | Under the head | B | S206 |
| `eng.manifold` | `eng.air_cleaner eng.ign.vacuum_hose eng.top.pcv_hose brakes.vacuum_hose elec.harness.chg_w4 exhaust.inlet_pipe.flange_nut` | `eng.carb eng.carb_stack eng.throttle_bracket` | Manifolds: air cleaner, lines at the carburetor, exhaust pipe and booster line off; both manifolds lift off together | B | S206 S201 |
| `eng.carb` | `eng.air_cleaner eng.ign.vacuum_hose eng.top.pcv_hose elec.harness.chg_w4` | — | Carburetor off the engine: air cleaner, vacuum lines and the choke wire first | B | S301 |
| `eng.carb_stack.upper_gasket` | `eng.carb` | — | Under the carburetor | B | S301 |
| `eng.carb_stack.spacer` | `eng.carb_stack.upper_gasket` | — | The stack comes off in order | B | S301 |
| `eng.carb_stack.lower_gasket` | `eng.carb_stack.spacer` | — | The stack comes off in order | B | S301 |
| `eng.carb.air_horn` | `eng.carb.choke_cap eng.carb.fast_idle_link eng.carb.dashpot eng.carb.pulldown eng.carb.feedback.solenoid` | — | YFA teardown order, steps 1 to 4 | B | S301 |
| `eng.carb.air_horn_gasket` | `eng.carb.air_horn` | — | Under the air horn | B | S301 |
| `eng.carb.float` | `eng.carb.air_horn eng.carb.float_pin` | — | YFA teardown order, step 5 | B | S301 |
| `eng.carb.needle_seat` | `eng.carb.float` | — | YFA teardown order, step 5 | B | S301 |
| `eng.carb.choke_shaft` | `eng.carb.choke_plate` | — | YFA teardown order, step 6 | B | S301 |
| `eng.carb.pump_housing` | `eng.carb.air_horn eng.carb.pump_link eng.carb.fast_idle_cam` | — | YFA teardown order, steps 8 to 10 | B | S301 |
| `eng.carb.pump_diaphragm` | `eng.carb.pump_housing` | — | YFA teardown order, step 10 | B | S301 |
| `eng.carb.metering_rod` | `eng.carb.pump_housing` | — | YFA teardown order, step 10 | B | S301 |
| `eng.carb.main_jet` | `eng.carb.air_horn eng.carb.metering_rod` | — | YFA teardown order, step 11 | B | S301 |
| `eng.carb.low_speed_jet` | `eng.carb.air_horn` | — | YFA teardown order, step 11 | B | S301 |
| `eng.carb.flange_gasket` | `eng.carb.throttle_body` | — | YFA teardown order, step 12 | B | S301 |
| `eng.carb.throttle_shaft` | `eng.carb.throttle_plate` | — | YFA teardown order, step 13 | B | S301 |
| `eng.front.pulley` | `eng.ps.belt eng.smog.belt` | — | The power steering belt runs on the add-on pulley | B | S201 S206 |
| `eng.front.damper` | `eng.front.pulley eng.alt.belt` | — | Timing cover: belts and pulleys off, then the damper bolt and the damper | B | S201 S206 |
| `eng.front.cover` | `eng.front.damper` | `eng.front.crank_seal` | Timing cover: the damper is pulled before the cover comes off; the seal is in the cover | B | S201 S206 |
| `eng.front.cover_gasket` | `eng.front.cover` | — | Under the cover | B | S201 |
| `eng.front.slinger` | `eng.front.cover` | — | Behind the cover | B | S201 |
| `eng.front.cam_gear` | `eng.front.cover` | — | Timing gears: behind the cover | B | S201 |
| `eng.front.crank_gear` | `eng.front.cover eng.front.slinger` | — | Timing gears: behind the cover | B | S201 |
| `eng.cool.fan_clutch` | `eng.cool.fan eng.cool.pulley.bolt` | — | Water pump: the fan, then the clutch and pulley on the hub's four bolts. Whether this truck's clutch is on four screws or one nut is an open item. | C | S201 S228 |
| `eng.cool.pulley` | `eng.cool.fan_clutch eng.alt.belt` | — | Water pump: belt off, then fan, fan clutch and pulley | B | S201 S206 |
| `eng.cool.water_pump` | `eng.cool.pulley eng.alt.belt cooling.lower_hose cooling.heater_hose_pump` | — | Water pump: pulley, belt and both hoses off first | B | S201 S206 |
| `eng.cool.water_pump_gasket` | `eng.cool.water_pump` | — | Under the pump | B | S201 |
| `eng.cool.thermostat_housing` | `cooling.upper_hose` | — | The upper hose is on the water outlet housing | B | S206 |
| `eng.cool.thermostat` | `eng.cool.thermostat_housing` | — | Under the housing | B | S206 |
| `eng.cool.thermostat_gasket` | `eng.cool.thermostat_housing` | — | Under the housing | B | S206 |
| `eng.oil.pan` | `eng.oil.pickup.screw eng.oil.pickup.nut in the truck: eng.starter eng.mount_lh.stud_nut eng.mount_rh.stud_nut` | `eng.oil.pickup eng.oil.pickup_gasket eng.oil.drain_plug` | Oil pan, engine in the truck: starter out and the engine raised off its mounts; the inlet tube is unscrewed and stays in the pan. The printed step names only the two screws; the tube's nut on the main cap stud has to come off too for the tube to drop with the pan (the oil pump text lists that nut). | B | S206 S201 |
| `eng.oil.pump` | `eng.oil.pan eng.oil.pickup.nut` | — | Oil pump: pan off, then the pump bolts and the inlet tube nut | B | S206 |
| `eng.oil.pump_shaft` | `eng.oil.pump` | — | Behind the pump | B | S206 |
| `eng.oil.pump_gasket` | `eng.oil.pump` | — | Under the pump | B | S206 |
| `eng.oil.pump.bolt` | `eng.oil.pan` | — | Oil pump: inside the pan | B | S206 |
| `eng.rot.cyl_{1..6}.rod_cap` | `eng.oil.pan` | — | Pistons and rods: pan off | B | S201 |
| `eng.rot.cyl_{1..6}` | `eng.head.casting eng.rot.cyl_{1..6}.rod_cap` | — | Pistons and rods: head and pan off, the cap off, the piston pushed out through the top | B | S201 |
| `eng.rot.main_cap_{1..7}` | `eng.oil.pan eng.oil.pump` | — | Crankshaft: pan and pump off | B | S201 |
| `eng.rot.main_bearing_{1..7}` | `eng.rot.main_cap_{1..7}` | — | Under the cap | B | S201 |
| `eng.rot.main_cap_{1..7}.bolt` | `eng.oil.pan` | — | Crankshaft: inside the pan | B | S201 |
| `eng.rot.cyl_{1..6}.rod_cap.nut` | `eng.oil.pan` | — | Pistons and rods: inside the pan | B | S201 |
| `eng.rot.crankshaft` | `eng.rot.main_cap_{1..7} eng.rot.cyl_{1..6}.rod_cap eng.front.crank_gear eng.front.damper eng.rot.flywheel eng.rot.rear_plate eng.oil.pump` | — | Crankshaft: damper, cover, flywheel, rear plate, pan and pump off, rod caps off, gear pulled, main caps out | B | S201 |
| `eng.rot.flywheel` | `trans.clutch.pressure_plate trans.clutch.disc` | — | The clutch is bolted to the flywheel | B | S503 |
| `eng.rot.flywheel.bolt` | `trans.clutch.pressure_plate` | — | Behind the clutch | B | S503 |
| `eng.rot.rear_plate` | `eng.rot.flywheel` | — | Behind the flywheel | B | S201 |
| `eng.cam.camshaft` | `eng.top.tappet eng.front.cover eng.front.thrust_plate.bolt eng.ign.distributor eng.tfi.distributor eng.fuel_pump in the truck: cooling.radiator` | `eng.front.cam_gear eng.front.thrust_plate eng.front.cam_spacer` | Camshaft: radiator, tappets, timing cover, fuel pump and distributor out; the camshaft comes forward with its gear and thrust plate | B | S206 S201 |
| `eng.cam.bearing` | `eng.cam.camshaft` | — | Behind the camshaft | B | S201 |
| `eng.ign.rotor` | `eng.ign.cap` | — | Under the cap (model) | C | S413 |
| `eng.ign.distributor` | `eng.ign.cap eng.ign.dist_clamp eng.ign.vacuum_hose` | `eng.ign.rotor eng.ign.armature eng.ign.stator eng.ign.vacuum_advance eng.ign.cap_adapter eng.ign.dist_o_ring` | The model's reading of the distributor drawing: cap, vacuum line and hold-down clamp off; the pickup and advance parts come out with the housing | C | S413 |
| `eng.tfi.module` | `eng.tfi.module_plug` | — | Unplugged first | B | S206 |
| `eng.tfi.stator` | `eng.ign.rotor eng.tfi.module` | — | Inside the bowl, under the rotor; the module plugs into it | B | S206 |
| `eng.tfi.distributor` | `eng.ign.cap eng.ign.dist_clamp eng.tfi.module_plug` | `eng.ign.rotor eng.ign.cap_adapter eng.ign.dist_o_ring eng.tfi.module eng.tfi.stator` | The cap, plug and hold-down clamp off; the module and stator come out with it | B | S206 |
| `eng.tfi.coil` | `eng.tfi.coil_plug eng.ign.coil_wire` | — | Unplugged first | C | S426 |
| `eng.smog.pulley` | `eng.smog.belt` | — | The belt runs on it | C | S230 |
| `eng.smog.pump` | `eng.smog.belt eng.smog.hose_pump eng.smog.arm` | `eng.smog.pulley` | Belt, hose and adjusting arm off, then the pivot bolt | C | S230 |
| `eng.smog.bracket` | `eng.smog.pump` | — | The pump hangs on it | C | S230 |
| `eng.smog.valve` | `eng.smog.hose_pump eng.smog.hose_upper eng.smog.hose_lower` | — | Its hoses off first | C | S230 |
| `eng.smog.valve_bracket` | `eng.smog.valve` | — | The valve is bolted to it | C | S230 |
| `eng.smog.check_upper` | `eng.smog.hose_upper` | — | Its hose off first | C | S230 |
| `eng.smog.check_lower` | `eng.smog.hose_lower` | — | Its hose off first | C | S230 |
| `eng.ign.plug_{1..6}` | `eng.ign.plug_wire_{1..6}` | — | The wire's boot is on the plug | C | S201 |
| `eng.fuel_pump` | `fuel.pump_hose` | — | Fuel pump: the lines off first | B | S201 |
| `eng.fuel_pump_gasket` | `eng.fuel_pump` | — | Under the pump | B | S201 |
| `eng.starter` | `elec.harness.start_cable_starter` | — | Starter: the cable off at the starter | B | S201 |
| `eng.ps.pump` | `steering.pressure_hose steering.return_hose eng.ps.belt` | `eng.ps.pulley eng.ps.adjust_bracket` | Power steering pump: hoses off, belt off, the pump lifts out on its adjustment bracket | B | S202 |
| `eng.alt` | — | — | Engine removal: unbolted and tied aside with its wires attached; the model lifts it away | B | S201 |
| `eng.ps` | — | — | Engine removal: unbolted and tied aside with its hoses attached; the model lifts it away | B | S201 |
| `eng` | `body.hood eng.air_cleaner cooling.radiator cooling.heater_hose_pump cooling.heater_hose_outlet fuel.pump_hose brakes.vacuum_hose exhaust.inlet_pipe.flange_nut elec.harness.start_cable_ground elec.harness.gnd_engine_body elec.harness.ign_w16_coil elec.harness.ign_w11 elec.harness.chg_w4 elec.harness.ign_w144 elec.harness.ign_w147 elec.harness.ign_w60 eng.cool.fan eng.cool.fan_clutch eng.cool.pulley eng.alt eng.ps eng.starter eng.mount_lh.stud_nut eng.mount_rh.stud_nut trans.clutch.housing.engine_bolt` | `trans.clutch.pressure_plate trans.clutch.disc` | Engine removal, engine only. The clutch stays on the flywheel. The model also frees the choke wire and the distributor wires, which it draws to the engine. | B | S201 S203 |
| `cooling.radiator` | `cooling.upper_hose cooling.lower_hose cooling.overflow_hose cooling.fan_guard` | `cooling.cap cooling.insulator_lh cooling.insulator_rh` | The parts drawings show the hoses and the fan guard in the way | B | S204 S828 S829 |
| `body.grille_moulding_upper` | `body.headlamp_door_lh body.headlamp_door_rh` | — | The headlamp doors come off first | B | S803 |
| `body.fender_lh` | `body.headlamp_door_lh body.headlamp_lh` | — | Front fender: the headlamp assembly out first | B | S803 |
| `body.fender_rh` | `body.headlamp_door_rh body.headlamp_rh elec.battery_tray` | — | Front fender: the headlamp assembly out; on the right the battery tray unbolted | B | S803 |
| `elec.battery` | `elec.battery_clamp elec.harness.start_cable_battery elec.harness.start_cable_ground` | — | Hold-down and both cables off first | C | S219 |
| `elec.battery_tray` | `elec.battery` | — | The battery sits in the tray | C | S219 S803 |
| `body.radiator_support` | `cooling.radiator body.grille body.grille_moulding_upper body.grille_moulding_lower body.headlamp_door_lh body.headlamp_door_rh body.headlamp_lh body.headlamp_rh body.fender_lh body.fender_rh body.hood_latch body.hood_latch_brace` | `cooling.lower_pad` | No removal procedure was found: these are the parts the drawings fasten to the support or seat in it. The aprons are left on in the model. | C | S803 S830 |
| `body.cab` | `body.fender_lh body.fender_rh steering.intermediate_shaft brakes.booster trans.clutch.master trans.shifter.lever tcase.shift_lever elec.harness` | `body.door_lh body.door_rh body.windshield body.rear_window body.seat body.floor_mat body.dash steering.column steering.wheel steering.horn_pad brakes.pedal brakes.clutch_pedal brakes.pedal_shaft brakes.pedal_support elec.selector_switch elec.clutch_switch` | No removal procedure was found: what is bolted to the cab or passes through it in the model | C | S803 |
| `elec.harness` | `elec.battery` | — | No procedure: the model lifts the chassis harness out as one piece once the battery is out | C | S402 |
| `body.box` | `fuel.mid_tank.filler fuel.aft_tank.filler` | `body.tailgate body.tailgate_handle body.tailgate_latch_bracket body.tailgate_latch_lh body.tailgate_latch_rh fuel.mid_tank.filler_door fuel.aft_tank.filler_door` | No removal procedure was found: the filler heads are screwed to the box side | C | S316 S815 |
| `body.tailgate` | — | `body.tailgate_handle body.tailgate_latch_bracket` | Tailgate: lifted off its hinges with the handle and latch in it | B | S809 |
| `body.tailgate_latch_bracket` | `body.tailgate_handle` | — | Reached after the handle is off | B | S809 |
| `body.floor_mat` | `trans.shifter.boot` | — | Transmission, 4x4: the shift lever boot, then the floor mat | B | S502 |
| `tcase.shift_lever` | `body.floor_mat` | — | Transmission, 4x4: the transfer case lever after the mat | B | S502 |
| `trans.shifter.cap` | `trans.shifter.boot` | — | Transmission, 4x4 | B | S502 |
| `trans.shifter.spring` | `trans.shifter.cap` | — | Transmission, 4x4 | B | S502 |
| `trans.shifter.lever` | `trans.shifter.cap trans.shifter.spring` | — | Transmission, 4x4: cap, spring and seat off, then the lever lifts out | B | S502 |
| `driveline.front_shaft` | — | `driveline.front_joint_case driveline.front_joint_axle` | The joints come off on the shaft | B | S508 |
| `driveline.rear_shaft` | — | `driveline.rear_joint_case driveline.rear_joint_axle` | The joints come off on the shaft | B | S508 |
| `tcase` | `driveline.front_shaft driveline.rear_shaft tcase.shift_link tcase.skid_plate trans.support.bracket.bolt tcase.case.adapter_bolt` | — | Transfer case: shift link and both driveshafts off, the support bracket bolts and the six adapter bolts out | B | S501 S502 |
| `trans.support` | `trans.support.bracket.bolt` | — | Rear support: the bracket is bolted to the transfer case | B | S502 |
| `trans.clutch` | — | — | On the truck the clutch housing and clutch stay on the engine when the transmission comes out; on the bench they are set aside first | B | S502 S503 |
| `trans.case` | `tcase trans.support trans.case.housing.clutch_housing_bolt trans.shifter.lever trans.clutch.slave body.floor_mat` | `trans.top` | Transmission, 4x4: lever out, transfer case and rear support off, slave cylinder out, then the bolts to the clutch housing | B | S502 S504 |
| `trans.top` | `trans.shifter.lever trans.top.housing.bolt` | — | NP435 teardown: the gearshift housing comes off first, after the lever | B | S502 |
| `trans.case.adapter` | `tcase` | — | NP435 teardown: the adapter housing | B | S502 |
| `trans.case.front_retainer` | `trans.clutch` | — | NP435 teardown: the front bearing retainer is inside the clutch housing | B | S502 |
| `trans.case.input_shaft` | `trans.case.front_retainer trans.top` | `trans.case.pilot_rollers` | NP435 teardown: notch to the countershaft and withdraw the input gear | B | S502 |
| `trans.case.rear_bearing` | `trans.case.adapter` | — | NP435 teardown | B | S502 |
| `trans.case.output_thrust_bearing` | `trans.case.input_shaft` | — | NP435 teardown | B | S502 |
| `trans.case.sync_34` | `trans.case.input_shaft trans.top` | — | NP435 teardown | B | S502 |
| `trans.case.output_shaft` | `trans.case.sync_34 trans.case.rear_bearing trans.case.output_thrust_bearing trans.top` | `trans.case.gear_3rd trans.case.gear_2nd trans.case.sync_2nd trans.case.gear_1st trans.case.output_spacer` | NP435 teardown: the output shaft lifts out with its gears | B | S502 |
| `trans.case.idler_shaft` | `trans.case.lock_plate` | — | NP435 teardown: the lock plate, then the idler shaft | B | S502 |
| `trans.case.idler_gear` | `trans.case.idler_shaft` | — | NP435 teardown | B | S502 |
| `trans.case.countershaft` | `trans.case.counter_cap trans.case.output_shaft trans.case.lock_plate` | `trans.case.counter_thrust_bearing trans.case.counter_thrust_washer_front trans.case.counter_thrust_washer_rear` | NP435 teardown: the rear cap off, then the cluster gear lifts out | B | S502 |
| `trans.case.counter_cap_gasket` | `trans.case.counter_cap` | — | Under the cap | B | S502 |
| `trans.clutch.release_lever` | `trans.case trans.clutch.slave trans.clutch.dust_shield` | `trans.clutch.release_bearing` | Clutch: transmission and slave cylinder out, the dust shield off, the lever taken out | B | S503 |
| `trans.clutch.pressure_plate` | `trans.case trans.clutch.release_lever` | `trans.clutch.disc` | Clutch: the pressure plate comes out with the disc through the bottom of the housing | B | S503 |
| `tcase.cover` | `tcase.rear_yoke tcase.speedo_gear` | — | BW1345 teardown: rear yoke and speedometer gear, then the cover | B | S501 |
| `tcase.magnet` | `tcase.cover` | — | Inside the cover | B | S501 |
| `tcase.lockup_hub` | `tcase.cover` | — | BW1345 teardown | B | S501 |
| `tcase.lockup_collar` | `tcase.cover` | — | BW1345 teardown | B | S501 |
| `tcase.lockup_fork` | `tcase.cover` | — | BW1345 teardown | B | S501 |
| `tcase.chain` | `tcase.lockup_hub tcase.lockup_collar tcase.lockup_fork` | `tcase.drive_sprocket tcase.driven_sprocket` | BW1345 teardown: the chain comes off with both sprockets together | B | S501 |
| `tcase.oil_pump` | `tcase.chain` | `tcase.oil_filter` | BW1345 teardown | B | S501 |
| `tcase.retainer_plate` | `tcase.oil_pump` | — | BW1345 teardown | B | S501 |
| `tcase.upper_output` | `tcase.retainer_plate tcase.chain` | — | BW1345 teardown | B | S501 |
| `tcase.shift_cam` | `tcase.upper_output` | `tcase.shift_rail tcase.reduction_fork tcase.input_shaft tcase.planetary` | BW1345 teardown: cam, rail, fork, input shaft and planetary carrier as one group | B | S501 |
| `tcase.lower_output` | `tcase.front_yoke tcase.chain` | — | BW1345 teardown: front yoke and lower output shaft last | B | S501 |
| `faxle.{lh,rh}.shaft_snap_ring` | `faxle.{lh,rh}.hub_cap` | — | Locking hub: cap off, then the snap ring on the shaft | B | S602 |
| `faxle.{lh,rh}.lock_ring` | `faxle.{lh,rh}.shaft_snap_ring` | — | Locking hub | B | S602 |
| `faxle.{lh,rh}.hub_body` | `faxle.{lh,rh}.lock_ring` | — | Locking hub | B | S602 |
| `faxle.{lh,rh}.caliper` | `faxle.{lh,rh}.wheel` | — | Caliper and pads: wheel off | B | S602 |
| `faxle.{lh,rh}.pad_{outer,inner}` | `faxle.{lh,rh}.caliper` | — | Caliper and pads: the pads come out after the caliper | B | S602 |
| `faxle.{lh,rh}.hub_rotor` | `faxle.{lh,rh}.hub_body faxle.{lh,rh}.caliper faxle.{lh,rh}.wheel` | `faxle.{lh,rh}.outer_bearing` | Hub and rotor: caliper and locking hub off, the nut off, then hub and rotor slide off with the outer bearing | B | S602 S603 |
| `faxle.{lh,rh}.grease_seal` | `faxle.{lh,rh}.hub_rotor` | — | Out of the hub afterwards | B | S602 |
| `faxle.{lh,rh}.inner_bearing` | `faxle.{lh,rh}.hub_rotor faxle.{lh,rh}.grease_seal` | — | Out of the hub afterwards, behind the seal | B | S602 |
| `faxle.{lh,rh}.spindle` | `faxle.{lh,rh}.hub_rotor faxle.{lh,rh}.inner_bearing faxle.{lh,rh}.grease_seal` | — | Spindle and axle shafts | B | S602 |
| `faxle.{lh,rh}.splash_shield` | `faxle.{lh,rh}.spindle` | — | Spindle and axle shafts | B | S602 |
| `faxle.lh.axle_shaft` | `faxle.lh.spindle faxle.lh.splash_shield` | `faxle.lh.shaft_seal_stack` | Left side: the shaft and joint pull out through the knuckle | B | S602 S603 |
| `faxle.rh.axle_shaft` | `faxle.rh.spindle faxle.rh.splash_shield faxle.diff.shaft_boot_clamp` | `faxle.rh.shaft_seal_stack` | Right side: the boot clamps cut, the shaft pulled off the stub shaft | B | S602 S603 |
| `faxle.diff.carrier` | `driveline.front_shaft faxle.lh.axle_shaft faxle.rh.axle_shaft` | `faxle.diff.case faxle.diff.ring_gear faxle.diff.pinion faxle.diff.pinion_bearings faxle.diff.yoke faxle.diff.bearing_cap_lh faxle.diff.bearing_cap_rh faxle.diff.side_bearing_lh faxle.diff.side_bearing_rh faxle.diff.gear_set faxle.diff.stub_shaft faxle.diff.stub_snap_ring faxle.diff.stub_bearing faxle.diff.shaft_boot faxle.diff.fill_plug faxle.diff.vent` | Carrier: driveshaft off the flange and both axle shafts out; the gears and the stub shaft come away in it | B | S602 |
| `faxle.{lh,rh}.coil_spring` | `faxle.{lh,rh}.shock.lower_bolt faxle.{lh,rh}.spring_retainer_lower faxle.{lh,rh}.spring_retainer_upper` | — | Coil spring: shock lower bolt and both retainers first | B | S603 S602 |
| `raxle.{lh,rh}.drum` | `raxle.{lh,rh}.wheel` | — | Axle shaft: wheel off, then the drum | B | S701 |
| `raxle.diff.pinion_shaft` | `raxle.cover` | — | Axle shaft: the cover off to drain | B | S701 |
| `raxle.diff.pinion_shaft.lock_bolt` | `raxle.cover` | — | Inside the cover | B | S701 |
| `raxle.{lh,rh}.c_lock` | `raxle.diff.pinion_shaft` | — | Axle shaft: the pinion shaft out, then the shaft pushed in and the C-lock lifted off | B | S701 |
| `raxle.{lh,rh}.axle_shaft` | `raxle.{lh,rh}.c_lock raxle.{lh,rh}.drum` | — | Axle shaft | B | S701 |
| `raxle.diff.bearing_cap_{lh,rh}` | `raxle.cover` | — | Differential case | B | S701 |
| `raxle.diff.bearing_cap_{lh,rh}.bolt` | `raxle.cover` | — | Inside the cover | B | S701 |
| `raxle.diff.case` | `raxle.diff.bearing_cap_lh raxle.diff.bearing_cap_rh raxle.lh.axle_shaft raxle.rh.axle_shaft` | `raxle.diff.ring_gear raxle.diff.pinion_gear raxle.diff.side_gear raxle.diff.bearing_lh raxle.diff.bearing_rh raxle.diff.shim_lh raxle.diff.shim_rh` | Differential case, with both shafts out | B | S701 |
| `raxle.{lh,rh}.adjuster_lever` | `raxle.{lh,rh}.drum` | — | Brake shoes | B | S206 |
| `raxle.{lh,rh}.adjuster_spring` | `raxle.{lh,rh}.drum` | — | Brake shoes | B | S206 |
| `raxle.{lh,rh}.spring_secondary` | `raxle.{lh,rh}.drum` | — | Brake shoes: the secondary spring first | B | S206 |
| `raxle.{lh,rh}.spring_primary` | `raxle.{lh,rh}.spring_secondary` | — | Brake shoes: then the primary | B | S206 |
| `raxle.{lh,rh}.anchor_plate` | `raxle.{lh,rh}.spring_primary raxle.{lh,rh}.adjuster_lever` | — | Brake shoes: cable anchor, anchor pin plate and cable guide | B | S206 |
| `raxle.{lh,rh}.hold_down` | `raxle.{lh,rh}.drum` | — | Brake shoes | B | S206 |
| `raxle.{lh,rh}.shoe_primary` | `raxle.{lh,rh}.hold_down raxle.{lh,rh}.spring_primary raxle.{lh,rh}.anchor_plate raxle.{lh,rh}.adjuster_spring raxle.{lh,rh}.adjuster_lever` | `raxle.{lh,rh}.adjuster` | Brake shoes: both shoes lift off with the adjusting screw | B | S206 |
| `raxle.{lh,rh}.shoe_secondary` | `raxle.{lh,rh}.hold_down raxle.{lh,rh}.spring_secondary raxle.{lh,rh}.anchor_plate raxle.{lh,rh}.adjuster_spring raxle.{lh,rh}.adjuster_lever` | `raxle.{lh,rh}.parking_lever raxle.{lh,rh}.parking_lever_retainer` | Brake shoes: the parking lever stays on the secondary shoe until it is transferred | B | S206 |
| `raxle.{lh,rh}.parking_strut` | `raxle.{lh,rh}.shoe_primary raxle.{lh,rh}.shoe_secondary` | — | Brake shoes: the parking brake link and spring after the shoes | B | S206 |
| `raxle.{lh,rh}.u_bolt` | `raxle.{lh,rh}.spring_plate.nut` | — | Leaf spring: the U-bolt nuts off, the U-bolts driven out of the plate | B | S603 S205 |
| `raxle.{lh,rh}.leaf_spring` | `raxle.{lh,rh}.spring_plate raxle.{lh,rh}.u_bolt raxle.{lh,rh}.aux_spring raxle.{lh,rh}.spacer_block raxle.{lh,rh}.shackle.spring_bolt raxle.{lh,rh}.shackle.frame_bolt` | `raxle.{lh,rh}.shackle` | Leaf spring: U-bolts, overload leaf and spacer block off, then the front eye bolt and both shackle bolts | B | S603 S205 |
| `brakes.booster` | `brakes.master_cylinder brakes.vacuum_hose brakes.check_valve` | — | Booster: hose and check valve off, the master cylinder pulled forward | B | S806 |
| `brakes.check_valve` | `brakes.vacuum_hose` | — | Booster | B | S806 |
| `brakes.combination_valve` | `brakes.line_mc_1 brakes.line_mc_2 brakes.line_front_lh brakes.line_front_rh brakes.line_rear` | — | Combination valve: the five lines off | B | S805 |
| `steering.gear` | `steering.pressure_hose steering.return_hose steering.flex_coupling.bolt steering.pitman_arm` | — | Steering gear: lines, coupling bolt and Pitman arm off, then the frame bolts | B | S807 |
| `steering.wheel` | `steering.horn_pad` | — | Horn pad off to reach the nut | B | S808 |
| `fuel.mid_tank.strap_{front,rear}` | `fuel.mid_tank.skid_plate fuel.mid_tank.shield` | — | Midship tank: skid plate and shield if fitted, then the straps | B | S314 |
| `fuel.mid_tank.tank` | `fuel.line_mid elec.harness.fuel_w673 elec.harness.fuel_w57_mid fuel.mid_tank.filler fuel.mid_tank.strap_front fuel.mid_tank.strap_rear` | `fuel.mid_tank.vapor_valve` | Midship tank: filler hose, supply tube, sender wiring, straps | B | S314 S315 S316 |
| `fuel.mid_tank.lock_ring` | `fuel.mid_tank.tank` | — | The lock ring is on the tank's top: reached with the tank down | C | S314 |
| `fuel.mid_tank.sender` | `fuel.mid_tank.lock_ring` | — | Sender: lock ring, sender, gasket | B | S314 S315 |
| `fuel.mid_tank.sender_gasket` | `fuel.mid_tank.sender` | — | Sender: lock ring, sender, gasket | B | S314 S315 |
| `fuel.aft_tank.skid_plate_{lh,rh}` | `fuel.aft_tank.strap_lh fuel.aft_tank.strap_rh` | — | Aft tank: the tank rests in the skid plates under the two straps | C | S313 S314 |
| `fuel.aft_tank.tank` | `fuel.line_aft elec.harness.fuel_w675 elec.harness.fuel_w57_aft fuel.aft_tank.filler fuel.aft_tank.strap_lh fuel.aft_tank.strap_rh fuel.aft_tank.skid_plate_lh fuel.aft_tank.skid_plate_rh` | `fuel.aft_tank.vapor_valve` | Aft tank: filler hose, supply tube, sender wiring, straps and the skid plates it rests in | B | S314 S315 S316 |
| `fuel.aft_tank.lock_ring` | `fuel.aft_tank.tank` | — | The lock ring is on the tank's top: reached with the tank down | C | S314 |
| `fuel.aft_tank.sender` | `fuel.aft_tank.lock_ring` | — | Sender: lock ring, sender, gasket | B | S314 S315 |
| `fuel.aft_tank.sender_gasket` | `fuel.aft_tank.sender` | — | Sender: lock ring, sender, gasket | B | S314 S315 |
| `fuel.selector_valve` | `fuel.line_mid fuel.line_aft fuel.line_engine elec.harness.fuel_w674 elec.harness.fuel_w57_valve` | — | Selector valve: wiring connector and the three tube connectors, then its bolts | B | S314 |
| `exhaust.inlet_pipe` | `exhaust.clamp_muffler` | — | The inlet pipe is clamped into the muffler | B | S214 |
| `exhaust.muffler` | `exhaust.clamp_muffler exhaust.hanger_muffler exhaust.hanger_rear` | — | Clamp and both hangers | B | S214 |
| `elec.ign_module` | — | `elec.harness.ign_module_{white,red,orange,purple,black,green}` | The module's six wires are its own pigtails, unplugged at C321 and C323 | A | S401 S407 |
| `elec.starter_relay` | `elec.harness.start_cable_battery elec.harness.start_cable_starter elec.harness.start_w32_relay elec.fuse_links` | — | The relay's studs carry both cables, the start wire and the fuse links | B | S402 S415 |

### Jobs: tune-up

```job
id: spark_plugs
title: Spark plugs
search: spark plugs, plugs, tune up, misfire
src: S206 S201 S205
basis: Electrical > Firing order and distributor (no printed procedure)
- remove eng.ign.plug_wire_{1..6} | spark plug wires | Firing order 1-5-3-6-2-4.
- remove eng.ign.plug_{1..6} | spark plugs | Gap 0.044 in.
```

```job
id: plug_wires
title: Spark plug wires
search: plug wires, ignition wires, spark plug leads, tune up
src: S206 S201
basis: Electrical > Firing order and distributor (no printed procedure)
- remove eng.ign.plug_wire_{1..6} | spark plug wires | Firing order 1-5-3-6-2-4, clockwise at the cap.
- remove eng.ign.coil_wire | coil wire
```

```job
id: cap_rotor
title: Distributor cap and rotor
search: distributor cap, rotor, cap and rotor, tune up
src: S413
basis: Electrical > Ignition hardware on the engine (no printed procedure)
- remove eng.ign.plug_wire_{1..6} eng.ign.coil_wire | plug and coil wires | Firing order 1-5-3-6-2-4, clockwise at the cap.
- remove eng.ign.cap | distributor cap
- remove eng.ign.rotor | rotor
```

```job
id: air_filter
title: Air filter
search: air filter, air cleaner, breather filter
src: S308
basis: Carter YFA carburetor, mounting stack and air cleaner (no printed procedure)
- remove eng.air_cleaner.cover.nut eng.air_cleaner.cover | air cleaner cover
- remove eng.air_cleaner.element eng.air_cleaner.breather | filter and breather
```

```job
id: pcv_valve
title: PCV valve
search: pcv valve, pcv hose, crankcase ventilation
src: S201
basis: Engine long block > Procedures > Valve cover
- remove eng.top.pcv_hose | PCV hose
- remove eng.top.pcv_valve | PCV valve
```

```job
id: oil_change
title: Oil and filter change
search: oil change, change oil, oil filter, drain plug, engine oil
src: S206 S201
basis: Engine long block > Specifications
- note | - | Refill with 6 qt of oil.
- remove eng.oil.drain_plug | oil drain plug
- remove eng.oil.filter | oil filter
```

```job
id: transmission_fluid
title: Transmission gear oil
search: transmission fluid, gear oil, np435 fluid, drain transmission
src: S502 S511
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Specifications
- remove trans.case.fill_plug | filler plug
- remove trans.case.drain_plug | drain plug | Then refill with 6.5 US pt.
```

```job
id: transfer_case_fluid
title: Transfer case fluid
search: transfer case fluid, bw1345 fluid, atf, drain transfer case
src: S501 S512
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Specifications
- remove tcase.level_plug | level plug
- remove tcase.drain_plug | drain plug | Then fill with Dexron II to the level hole, about 6.5 US pt.
```

### Jobs: engine

```job
id: valve_cover_gasket
title: Valve cover gasket
search: valve cover, rocker cover, rocker arm cover, tappet cover, valve cover leak, oil leak top of engine
src: S201 S206
basis: Engine long block > Procedures > Valve cover
- remove eng.air_cleaner.cover.nut eng.air_cleaner | air cleaner
- note | Move the accelerator cable aside. | Refit the accelerator cable.
- remove eng.top.pcv_valve | PCV valve
- remove eng.top.valve_cover.bolt eng.top.valve_cover | valve cover
- remove eng.top.valve_cover_gasket | gasket | Tabs in the cover's notches.
```

```job
id: rockers_pushrods
title: Rocker arms and pushrods
search: rocker arms, rockers, pushrods, bent pushrod, rocker arm replacement, valve train
src: S206 S201
basis: Engine long block > Procedures > Rocker arms and pushrods
- remove eng.air_cleaner.cover.nut eng.air_cleaner | air cleaner
- remove eng.top.pcv_valve | PCV valve
- remove eng.top.valve_cover.bolt eng.top.valve_cover | valve cover
- remove eng.top.rocker_{1..12}.bolt eng.top.rocker_{1..12} | rocker arms, kept in order
- remove eng.top.pushrod | pushrods, kept in order
```

```job
id: lifters
title: Lifters
search: lifters, hydraulic lifters, tappets, lifter tick, noisy lifters
src: S201 S203
basis: Engine long block > Procedures > Tappets
- remove eng.ign.plug_wire_{1..6} eng.ign.coil_wire eng.ign.cap | distributor cap and wires
- remove eng.ign.coil_connector eng.tfi.coil_plug eng.ign.coil_bracket.bolt eng.ign.coil eng.ign.coil_bracket eng.tfi.coil_bracket.bolt eng.tfi.coil eng.tfi.coil_bracket | ignition coil
- after rockers_pushrods | rocker arms and pushrods
- remove eng.top.pushrod_cover.screw eng.top.pushrod_cover eng.top.pushrod_cover_gasket | pushrod cover
- remove eng.top.tappet | lifters, kept in order
```

```job
id: side_cover_gasket
title: Pushrod (side) cover gasket
search: side cover, pushrod cover, tappet cover gasket, oil leak side of engine
src: S201 S203
basis: Engine long block > Procedures > Tappets
- remove eng.ign.plug_wire_{1..6} eng.ign.coil_wire eng.ign.cap | distributor cap and wires
- remove eng.ign.coil_connector eng.tfi.coil_plug eng.ign.coil_bracket.bolt eng.ign.coil eng.ign.coil_bracket eng.tfi.coil_bracket.bolt eng.tfi.coil eng.tfi.coil_bracket | ignition coil
- remove eng.top.pushrod_cover.screw eng.top.pushrod_cover | pushrod cover
- remove eng.top.pushrod_cover_gasket | gasket
```

```job
id: head_gasket
title: Cylinder head and head gasket
search: head gasket, head gasket replacement, cylinder head, pull the head, remove cylinder head, blown head gasket
src: S206 S201 S205
basis: Engine long block > Procedures > Cylinder head
- note | Drain the coolant. | Refill with 13 qt of coolant.
- remove eng.top.pcv_valve eng.top.pcv_hose | PCV valve and hose
- after radiator | radiator
- remove eng.air_cleaner.cover.nut eng.air_cleaner | air cleaner
- note | Disconnect the fuel line and accelerator cable at the carburetor. | Reconnect the fuel line and accelerator cable.
- remove eng.ign.vacuum_hose cooling.heater_hose_outlet brakes.vacuum_hose elec.harness.chg_w4 | vacuum hoses, heater hose and choke wire
- remove exhaust.inlet_pipe.flange_nut exhaust.flange_gasket | exhaust pipe nuts and gasket
- note | Move the coil aside. | Refit the coil.
- remove eng.top.valve_cover.bolt eng.top.valve_cover | valve cover
- remove eng.top.rocker_{1..12}.bolt eng.top.rocker_{1..12} | rocker arms, kept in order
- remove eng.top.pushrod | pushrods, kept in order
- remove eng.ign.plug_wire_{1..6} | spark plug wires
- remove eng.head.casting.bolt | head bolts | Oil the threads.
- remove eng.head.casting | cylinder head, with manifolds
- remove eng.head.gasket | head gasket
```

```job
id: timing_cover
title: Timing cover and front seal
search: timing cover, front cover, front main seal, crankshaft seal, timing cover gasket, harmonic balancer, damper
src: S201 S206
basis: Engine long block > Procedures > Timing cover
- note | Drain the coolant. | Refill with 13 qt of coolant.
- after radiator | radiator
- remove eng.smog.belt eng.ps.belt eng.alt.belt | belts
- remove eng.cool.pulley.bolt eng.cool.fan eng.cool.fan_clutch eng.cool.pulley | fan and pulley
- remove eng.front.pulley.bolt eng.front.pulley | crankshaft pulley
- remove eng.front.damper.bolt eng.front.damper | damper
- remove eng.front.cover.bolt eng.front.cover | timing cover | Centre it. Tighten the front oil pan screws before the cover bolts.
- remove eng.front.cover_gasket | gasket
```

```job
id: timing_gears
title: Timing gears
search: timing gears, cam gear, fiber gear, timing gear replacement
src: S201
basis: Engine long block > Procedures > Timing gears
- after timing_cover | timing cover
- note | Line up the timing marks. Keep the engine still with the gear off.
- remove eng.front.cam_gear | camshaft gear | Line up the timing marks.
```

```job
id: camshaft
title: Camshaft
search: camshaft, cam, cam swap, flat cam
src: S206 S201
basis: Engine long block > Procedures > Camshaft
- after lifters | lifters
- after timing_cover | timing cover
- remove fuel.pump_hose eng.fuel_pump.screw eng.fuel_pump eng.fuel_pump_gasket | fuel pump
- remove eng.ign.vacuum_hose eng.tfi.module_plug eng.ign.dist_clamp.bolt eng.ign.dist_clamp eng.ign.distributor eng.tfi.distributor | distributor
- note | Turn the engine until the timing marks line up.
- remove eng.front.thrust_plate.bolt | thrust plate bolts
- remove eng.cam.camshaft | camshaft and gear | Line up the timing marks.
```

```job
id: oil_pan
title: Oil pan, engine in the truck
search: oil pan, oil pan gasket, oil leak pan, pan gasket
src: S206 S201
basis: Engine long block > Procedures > Oil pan, engine in the truck
- note | Drain the coolant. | Refill with 13 qt of coolant.
- note | Drain the oil. | Refill the oil.
- after radiator | radiator
- remove elec.harness.start_cable_starter eng.starter.bolt eng.starter | starter
- remove eng.mount_lh.stud_nut eng.mount_rh.stud_nut | engine mount nuts
- note | Raise the engine and set it on 1 in wood blocks. | Take out the blocks and lower the engine.
- remove eng.oil.pan.screw | oil pan screws
- remove eng.oil.pickup.screw eng.oil.pickup.nut | pickup tube fasteners
- remove eng.oil.pan | oil pan
- remove eng.oil.pan_gasket_lh eng.oil.pan_gasket_rh eng.oil.pan_seal_front eng.oil.pan_seal_rear | gaskets and end seals
```

```job
id: oil_pump
title: Oil pump
search: oil pump, low oil pressure, oil pump replacement
src: S206
basis: Engine long block > Procedures > Oil pump
- after oil_pan | oil pan
- remove eng.oil.pump.bolt eng.oil.pump eng.oil.pump_gasket | oil pump | Fill it with oil first.
- remove eng.oil.pump_shaft | pump shaft
```

```job
id: rear_main_seal
title: Rear main seal
search: rear main seal, rear main leak, oil leak bellhousing
src: S503 S201
basis: Engine long block > Procedures > Crankshaft (no printed procedure for the seal alone)
- after flywheel | flywheel
- remove eng.rot.rear_plate.bolt eng.rot.rear_plate | rear plate
- remove eng.rot.rear_seal | rear main seal
```

```job
id: flywheel
title: Flywheel
search: flywheel, flywheel resurface, ring gear teeth, pilot bearing
src: S503 S201
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > Clutch
- after clutch | clutch
- remove elec.harness.start_cable_starter eng.starter.bolt eng.starter | starter
- remove trans.clutch.housing.engine_bolt trans.clutch.pivot_stud trans.clutch.housing | clutch housing
- remove eng.rot.flywheel.bolt eng.rot.flywheel | flywheel
```

```job
id: engine_mount_@
title: Engine mount
search: engine mount, motor mount, broken motor mount
src: S201
basis: Engine accessories and mounts > Fasteners (no printed procedure)
- note | Take the engine's weight on a jack. | Remove the jack.
- remove eng.mount_@.stud_nut eng.mount_@.block_bolt eng.mount_@ | engine mount
```

```job
id: engine_removal
title: Pull the engine
search: pull engine, engine removal, remove engine, pull the motor, engine swap, engine out, remove motor
src: S201 S203
basis: Engine accessories and mounts > Procedures > Engine removal, engine only
- note | Drain the coolant. | Refill with 13 qt of coolant.
- note | Drain the oil. | Refill the oil.
- remove body.hood.link_bolt body.hood.hinge_bolt body.hood | hood
- remove eng.air_cleaner.cover.nut eng.air_cleaner | air cleaner
- remove elec.harness.start_cable_ground | battery ground cable
- remove cooling.heater_hose_pump cooling.heater_hose_outlet fuel.pump_hose | heater hoses and fuel hose
- after radiator | radiator
- remove eng.alt.belt eng.cool.pulley.bolt eng.cool.fan eng.cool.fan_clutch eng.cool.pulley | fan, pulley and belt
- note | Disconnect the accelerator cable. | Reconnect the accelerator cable.
- remove brakes.vacuum_hose | booster vacuum hose
- remove exhaust.inlet_pipe.flange_nut exhaust.flange_gasket elec.harness.gnd_engine_body | exhaust pipe nuts and ground strap
- remove elec.harness.ign_w16_coil elec.harness.ign_w11 elec.harness.chg_w4 elec.harness.ign_w144 elec.harness.ign_w147 elec.harness.ign_w60 | engine wiring
- remove eng.alt eng.ps | alternator and power steering pump
- remove elec.harness.start_cable_starter eng.starter.bolt eng.starter eng.rot.rear_plate.bolt trans.clutch.housing.engine_bolt | starter and clutch housing bolts
- remove eng.mount_lh.stud_nut eng.mount_rh.stud_nut | engine mount nuts
- note | Support the transmission and sling the engine. | Take the sling and support away.
- remove eng | engine | If the input shaft hangs up, turn the crankshaft slowly with the transmission in gear.
```

```job
id: pistons_rods
title: Pistons and rods, engine out
search: pistons, rods, rings, rod bearings, engine rebuild, piston rings
src: S201
basis: Engine long block > Procedures > Pistons and rods
bench: eng
- remove eng.air_cleaner.cover.nut eng.air_cleaner | air cleaner
- remove eng.top.pcv_valve eng.top.pcv_hose eng.ign.vacuum_hose eng.ign.plug_wire_{1..6} | hoses and plug wires
- remove eng.top.valve_cover.bolt eng.top.valve_cover | valve cover
- remove eng.top.rocker_{1..12}.bolt eng.top.rocker_{1..12} eng.top.pushrod | rocker arms and pushrods, kept in order
- remove eng.head.casting.bolt | head bolts | Oil the threads.
- remove eng.head.casting eng.head.gasket | cylinder head and gasket
- remove eng.oil.pan.screw | oil pan screws
- remove eng.oil.pickup.screw eng.oil.pickup.nut eng.oil.pan | oil pan
- remove eng.rot.cyl_{1..6}.rod_cap.nut eng.rot.cyl_{1..6}.rod_cap | rod caps, kept with their rods
- remove eng.rot.cyl_{1..6} | pistons and rods | Notch in the piston to the front.
```

```job
id: crankshaft
title: Crankshaft, engine out
search: crankshaft, crank, main bearings, engine rebuild, short block
src: S201
basis: Engine long block > Procedures > Crankshaft
bench: eng
- remove eng.smog.belt eng.ps.belt eng.alt.belt | belts
- remove eng.front.pulley.bolt eng.front.pulley eng.front.damper.bolt eng.front.damper | pulley and damper
- remove eng.front.cover.bolt eng.front.cover eng.front.cover_gasket | timing cover
- remove eng.front.slinger eng.front.crank_gear | crankshaft gear | Line up the timing marks.
- remove eng.rot.flywheel.bolt eng.rot.flywheel | flywheel
- remove eng.rot.rear_plate.bolt eng.rot.rear_plate | rear plate
- remove eng.oil.pan.screw | oil pan screws
- remove eng.oil.pickup.screw eng.oil.pickup.nut eng.oil.pan | oil pan
- remove eng.oil.pump.bolt eng.oil.pump | oil pump
- remove eng.rot.cyl_{1..6}.rod_cap.nut eng.rot.cyl_{1..6}.rod_cap | rod caps, kept with their rods
- remove eng.rot.main_cap_{1..7}.bolt eng.rot.main_cap_{1..7} | main caps, kept in order
- remove eng.rot.rear_seal eng.rot.pilot_bearing eng.rot.crankshaft | crankshaft
```

### Jobs: cooling and belts

```job
id: radiator
title: Radiator
search: radiator, radiator replacement, remove radiator, radiator leak, fan shroud, fan guard
src: S204 S828 S829
basis: Cooling system > Procedure
- note | Drain the coolant. | Refill with 13 qt of coolant.
- remove cooling.upper_hose.clamp cooling.upper_hose cooling.lower_hose.clamp cooling.lower_hose cooling.overflow_hose | radiator hoses
- remove cooling.fan_guard.screw cooling.fan_guard | fan guard
- remove cooling.radiator.bolt cooling.radiator | radiator
```

```job
id: thermostat
title: Thermostat
search: thermostat, overheating, water outlet, thermostat housing
src: S206
basis: Cooling system > Procedure (no printed procedure)
- note | Drain the coolant. | Refill the coolant.
- remove cooling.upper_hose.clamp cooling.upper_hose | upper radiator hose
- remove eng.cool.thermostat_housing.bolt eng.cool.thermostat_housing | thermostat housing
- remove eng.cool.thermostat_gasket eng.cool.thermostat | gasket and thermostat
```

```job
id: radiator_hoses
title: Radiator hoses
search: radiator hose, upper hose, lower hose, coolant hose, coolant leak
src: S204
basis: Cooling system > Procedure
- note | Drain the coolant. | Refill the coolant.
- remove cooling.upper_hose.clamp cooling.upper_hose | upper hose
- remove cooling.lower_hose.clamp cooling.lower_hose | lower hose
```

```job
id: heater_hoses
title: Heater hoses
search: heater hose, heater hoses, coolant leak
src: S201
basis: Cooling system > Procedure (no printed procedure)
- note | Drain the coolant. | Refill the coolant.
- remove cooling.heater_hose_outlet | hose at the water outlet
- remove cooling.heater_hose_pump | hose at the water pump
```

```job
id: water_pump
title: Water pump
search: water pump, coolant leak water pump, water pump replacement
src: S201 S206
basis: Engine accessories and mounts > Procedures > Water pump
- note | Drain the coolant. | Refill with 13 qt of coolant.
- remove eng.alt.belt | belt
- remove eng.cool.pulley.bolt eng.cool.fan eng.cool.fan_clutch eng.cool.pulley | fan and pulley
- remove cooling.heater_hose_pump cooling.lower_hose.clamp cooling.lower_hose | heater and lower hoses
- remove eng.cool.water_pump.bolt eng.cool.water_pump | water pump | Sealer on the bolt threads.
- remove eng.cool.water_pump_gasket | gasket | Sealer on both sides.
```

```job
id: fan_clutch
title: Fan and fan clutch
search: fan clutch, cooling fan, fan
src: S201 S228
basis: Engine accessories and mounts > Procedures > Water pump
- remove eng.cool.pulley.bolt eng.cool.fan.bolt eng.cool.fan | fan
- remove eng.cool.fan_clutch | fan clutch
```

```job
id: drive_belts
title: Drive belts
search: belts, fan belt, alternator belt, power steering belt, squealing belt, drive belt
src: S201 S206
basis: Engine long block > Procedures > Timing cover
- note | Loosen the alternator and power steering pump. | Tension both belts. Do not pry on the pump's reservoir.
- remove eng.smog.belt | air pump belt
- remove eng.ps.belt | power steering belt
- remove eng.alt.belt | alternator belt
```

```job
id: alternator
title: Alternator
search: alternator, not charging, charging problem, alternator replacement
src: S201
basis: Engine accessories and mounts > Fasteners (no printed procedure)
- remove elec.harness.start_cable_ground | battery ground cable
- note | Unplug the alternator. | Plug in the alternator.
- remove eng.alt.belt | belt
- remove eng.alt.alternator.pivot_bolt eng.alt.arm.alternator_bolt eng.alt.alternator | alternator
```

```job
id: coolant_bottle
title: Coolant and washer bottle
search: overflow bottle, coolant recovery, washer bottle, coolant reservoir
src: S828 S829
basis: Cooling system > Fasteners (no printed procedure)
- remove cooling.overflow_hose | overflow hose
- remove cooling.recovery_bracket.screw cooling.recovery_bottle cooling.recovery_bracket | bottle and bracket
```

### Jobs: fuel and exhaust

```job
id: carburetor
title: Carburetor removal
search: carburetor, carb, carter yfa, remove carb, carburetor removal, replace carburetor
src: S301
basis: Carter YFA carburetor > Procedures > Carburetor off the engine
- remove eng.air_cleaner.cover.nut eng.air_cleaner | air cleaner
- note | Disconnect the throttle cable, fuel filter and choke heat tube. | Reconnect the throttle cable, fuel filter and choke heat tube.
- remove eng.ign.vacuum_hose eng.top.pcv_hose elec.harness.chg_w4 | vacuum hoses and choke wire
- remove eng.carb.mount_nut eng.carb | carburetor | Tighten the nuts alternately.
- remove eng.carb_stack.upper_gasket eng.carb_stack.spacer eng.carb_stack.lower_gasket | spacer and gaskets
```

```job
id: carb_rebuild
title: Carter YFA teardown (rebuild)
search: carburetor rebuild, carb rebuild, yfa rebuild, carb kit, choke pulldown
src: S301
basis: Carter YFA carburetor > Procedures > Teardown order
bench: eng.carb
- remove eng.carb.choke_cap.screw eng.carb.choke_cap eng.carb.fast_idle_link | choke cap and link
- remove eng.carb.dashpot.nut eng.carb.dashpot eng.carb.feedback.solenoid.screw eng.carb.feedback.solenoid | dashpot
- remove eng.carb.pulldown.screw eng.carb.pulldown | choke pulldown
- remove eng.carb.air_horn.screw eng.carb.air_horn eng.carb.air_horn_gasket | air horn
- remove eng.carb.float_pin eng.carb.float eng.carb.needle_seat | float and needle
- remove eng.carb.air_cleaner_bracket eng.carb.choke_plate.screw eng.carb.choke_plate eng.carb.choke_shaft | choke plate and shaft
- remove eng.carb.pump_link | pump link
- remove eng.carb.fast_idle_cam.screw eng.carb.fast_idle_cam | fast idle cam
- remove eng.carb.pump_housing.screw eng.carb.pump_housing eng.carb.discharge_tube eng.carb.pump_diaphragm eng.carb.metering_rod | accelerator pump and metering rod
- remove eng.carb.main_jet eng.carb.low_speed_jet | jets
- remove eng.carb.throttle_body.screw eng.carb.throttle_body eng.carb.flange_gasket | throttle body
- remove eng.carb.throttle_plate.screw eng.carb.throttle_plate eng.carb.throttle_shaft | throttle plate and shaft
- note | Count the idle mixture screw's turns to a light seat. | Back the idle mixture screw out the turns you counted.
- remove eng.carb.mixture_screw | idle mixture screw
```

```job
id: carb_float
title: Carburetor float and needle
search: float, needle and seat, flooding, carb flooding, float level, stuck float
src: S301
basis: Carter YFA carburetor > Procedures > Teardown order
bench: eng.carb
- remove eng.carb.choke_cap.screw eng.carb.choke_cap eng.carb.fast_idle_link | choke cap and link
- remove eng.carb.dashpot.nut eng.carb.dashpot eng.carb.feedback.solenoid.screw eng.carb.feedback.solenoid | dashpot
- remove eng.carb.pulldown.screw eng.carb.pulldown | choke pulldown
- remove eng.carb.air_horn.screw eng.carb.air_horn eng.carb.air_horn_gasket | air horn
- remove eng.carb.float_pin eng.carb.float | float
- remove eng.carb.needle_seat | needle and seat
```

```job
id: accelerator_pump
title: Carburetor accelerator pump
search: accelerator pump, pump diaphragm, hesitation, bog, stumble
src: S301
basis: Carter YFA carburetor > Procedures > Teardown order
bench: eng.carb
- remove eng.carb.choke_cap.screw eng.carb.choke_cap eng.carb.fast_idle_link | choke cap and link
- remove eng.carb.dashpot.nut eng.carb.dashpot eng.carb.feedback.solenoid.screw eng.carb.feedback.solenoid | dashpot
- remove eng.carb.pulldown.screw eng.carb.pulldown | choke pulldown
- remove eng.carb.air_horn.screw eng.carb.air_horn eng.carb.air_horn_gasket | air horn
- remove eng.carb.pump_link | pump link
- remove eng.carb.fast_idle_cam.screw eng.carb.fast_idle_cam | fast idle cam
- remove eng.carb.pump_housing.screw eng.carb.pump_housing | pump housing
- remove eng.carb.pump_diaphragm | pump diaphragm
```

```job
id: choke_cap
title: Choke cap
search: choke, choke cap, electric choke, choke spring
src: S301
basis: Carter YFA carburetor > Procedures > Teardown order
- remove eng.air_cleaner.cover.nut eng.air_cleaner | air cleaner
- remove elec.harness.chg_w4 | choke wire
- remove eng.carb.choke_cap.screw eng.carb.choke_cap | choke cap
```

```job
id: fuel_pump
title: Fuel pump
search: fuel pump, mechanical fuel pump, fuel pump replacement
src: S201
basis: Engine accessories and mounts > Procedures > Fuel pump
- remove fuel.pump_hose | fuel hose
- remove eng.fuel_pump.screw eng.fuel_pump eng.fuel_pump_gasket | fuel pump | Set the eccentric on its low side. Tighten the screws alternately.
```

```job
id: midship_tank
title: Front (midship) fuel tank and sender
search: fuel tank, gas tank, midship tank, front tank, fuel sender, sending unit, fuel gauge sender
src: S314 S315 S316
basis: Fuel system > Procedures (what the factory drawings show has to come off; no printed sequence)
- remove fuel.mid_tank.filler.clamp fuel.mid_tank.filler.screw fuel.mid_tank.filler | filler pipe
- remove fuel.line_mid elec.harness.fuel_w673 elec.harness.fuel_w57_mid | fuel line and sender wires
- note | Disconnect the vapor hose. | Reconnect the vapor hose.
- remove fuel.mid_tank.skid_plate.bolt fuel.mid_tank.skid_plate fuel.mid_tank.shield.bolt fuel.mid_tank.shield | skid plate and shield
- remove fuel.mid_tank.strap_front.bolt fuel.mid_tank.strap_rear.bolt fuel.mid_tank.strap_front fuel.mid_tank.strap_rear | tank straps
- remove fuel.mid_tank.tank | fuel tank
- remove fuel.mid_tank.lock_ring fuel.mid_tank.sender fuel.mid_tank.sender_gasket | sender and gasket
```

```job
id: aft_tank
title: Rear (aft) fuel tank and sender
search: rear tank, aft tank, rear fuel tank, rear fuel sender
src: S314 S315 S316
basis: Fuel system > Procedures (what the factory drawings show has to come off; no printed sequence)
- remove fuel.aft_tank.filler.clamp fuel.aft_tank.filler.screw fuel.aft_tank.filler | filler pipe
- remove fuel.line_aft elec.harness.fuel_w675 elec.harness.fuel_w57_aft | fuel line and sender wires
- note | Disconnect the vapor hose. | Reconnect the vapor hose.
- remove fuel.aft_tank.strap_lh.bolt fuel.aft_tank.strap_rh.bolt fuel.aft_tank.strap_lh fuel.aft_tank.strap_rh | tank straps
- remove fuel.aft_tank.skid_plate_lh.bolt fuel.aft_tank.skid_plate_rh.bolt fuel.aft_tank.skid_plate_lh fuel.aft_tank.skid_plate_rh fuel.aft_tank.tank | fuel tank and skid plates
- remove fuel.aft_tank.lock_ring fuel.aft_tank.sender fuel.aft_tank.sender_gasket | sender and gasket
```

```job
id: selector_valve
title: Fuel tank selector valve
search: selector valve, tank selector valve, dual tank valve, fuel switching valve, tank switch not working
src: S314
basis: Fuel system > Procedures (what the factory drawings show has to come off; no printed sequence)
- remove elec.harness.fuel_w674 elec.harness.fuel_w57_valve | valve wires
- remove fuel.line_mid fuel.line_aft fuel.line_engine | fuel lines
- remove fuel.selector_valve.bolt fuel.selector_valve | selector valve
```

```job
id: exhaust_pipe
title: Exhaust pipe
search: exhaust pipe, down pipe, inlet pipe, exhaust donut, exhaust gasket, exhaust leak
src: S214 S201
basis: Exhaust system (no printed procedure)
- remove exhaust.clamp_muffler.nut exhaust.clamp_muffler | muffler clamp
- remove exhaust.inlet_pipe.flange_nut exhaust.inlet_pipe | exhaust pipe | Tighten the flange nuts first, evenly.
- remove exhaust.flange_gasket | gasket
```

```job
id: muffler
title: Muffler and tail pipe
search: muffler, tail pipe, tailpipe, exhaust, loud exhaust
src: S214 S201
basis: Exhaust system (no printed procedure)
- remove exhaust.clamp_muffler.nut exhaust.clamp_muffler | muffler clamp
- remove exhaust.hanger_muffler.screw exhaust.hanger_muffler exhaust.hanger_rear.screw exhaust.hanger_rear | hangers
- remove exhaust.muffler | muffler and tail pipe | Leave it loose, then tighten from the front back.
```

```job
id: manifolds
title: Intake and exhaust manifolds
search: intake manifold, exhaust manifold, manifold gasket, exhaust leak at manifold, manifolds
src: S206 S201
basis: Engine long block > Procedures > Manifolds
- remove eng.air_cleaner.cover.nut eng.air_cleaner | air cleaner
- note | Disconnect the fuel line and accelerator cable at the carburetor. | Reconnect the fuel line and accelerator cable.
- remove eng.ign.vacuum_hose eng.top.pcv_hose brakes.vacuum_hose elec.harness.chg_w4 | vacuum hoses and choke wire
- remove exhaust.inlet_pipe.flange_nut exhaust.flange_gasket | exhaust pipe nuts and gasket
- remove eng.manifold.exhaust.joint_nut eng.manifold.fastener | manifold fasteners | Joint nuts last.
- remove eng.manifold | manifolds | Graphite grease on the mating faces.
```

### Jobs: clutch and drivetrain

```job
id: clutch
title: Clutch
search: clutch, clutch replacement, pressure plate, clutch disc, throwout bearing, release bearing
src: S503
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > Clutch
- after transmission | transmission
- remove trans.clutch.dust_shield.bolt trans.clutch.dust_shield | dust shield
- remove trans.clutch.release_lever | release lever and bearing
- note | Mark the pressure plate and flywheel. | Line up the marks.
- remove trans.clutch.pressure_plate.bolt trans.clutch.pressure_plate | pressure plate and disc
```

```job
id: clutch_hydraulics
title: Clutch master and slave cylinders
search: clutch master cylinder, clutch slave cylinder, slave cylinder, hydraulic clutch, clutch pedal to floor
src: S504
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > Hydraulic clutch control
- note | Disconnect the pushrod from the clutch pedal. | Reconnect the pushrod and pump the pedal ten times.
- remove trans.clutch.slave | slave cylinder
- remove trans.clutch.master.nut trans.clutch.master trans.clutch.tube | master cylinder and tube
```

```job
id: transmission
title: Remove the NP435 transmission
search: remove transmission, np435, transmission removal, pull transmission, drop transmission, remove np435 transmission, 4 speed
src: S502 S504
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > Transmission, 4x4
- note | Disconnect the pushrod from the clutch pedal. | Reconnect the pushrod to the clutch pedal.
- remove trans.shifter.boot body.floor_mat tcase.shift_lever | boot, floor mat and transfer case lever
- remove trans.shifter.cap trans.shifter.spring trans.shifter.lever | shift lever
- note | Unplug the back-up lamp switch and speedometer cable. | Reconnect the back-up lamp switch and speedometer cable.
- after transfer_case | transfer case
- remove trans.clutch.slave | clutch slave cylinder
- note | Support the transmission on a jack. | Remove the transmission jack.
- remove trans.support.gusset_lh.nut trans.support.gusset_rh.nut trans.support.insulator.nut trans.support.crossmember.frame_bolt trans.support | rear support
- remove trans.case.housing.clutch_housing_bolt trans.case | transmission
```

```job
id: transfer_case
title: Remove the BW1345 transfer case
search: transfer case, remove transfer case, bw1345, transfer case removal, borg warner 1345
src: S501 S502
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > Transfer case
- note | Shift to neutral and 4H. Drain the case. | Refill with Dexron II.
- remove tcase.shift_link | shift link
- remove driveline.front_shaft.u_bolt_nut driveline.front_shaft | front driveshaft
- remove driveline.rear_shaft.u_bolt_nut driveline.rear_shaft | rear driveshaft
- remove tcase.skid_plate.bolt tcase.skid_plate | skid plate
- note | Support the transfer case on a jack. | Remove the transfer case jack.
- remove trans.support.bracket.bolt | support bracket bolts
- remove tcase.case.adapter_bolt tcase | transfer case | New gasket.
```

```job
id: shifter
title: Shift lever
search: shifter, shift lever, gear shift, shift boot, loose shifter
src: S502
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > Transmission, 4x4
- remove trans.shifter.boot | shift boot
- remove trans.shifter.cap trans.shifter.spring trans.shifter.lever | shift lever
```

```job
id: transfer_case_lever
title: Transfer case lever
search: transfer case shifter, 4wd lever, transfer case lever, floor mat
src: S502
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > Transmission, 4x4
- remove trans.shifter.boot | shift boot
- remove body.floor_mat | floor mat
- remove tcase.shift_lever | transfer case lever
```

```job
id: np435_top_cover
title: NP435 top cover
search: shift forks, top cover, shift rails, gearshift housing, popping out of gear, stuck in gear
src: S502
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > NP435 teardown order
- remove trans.shifter.boot body.floor_mat tcase.shift_lever | boot, floor mat and transfer case lever
- note | Remove the floor pan cover. | Refit the floor pan cover.
- remove trans.shifter.cap trans.shifter.spring trans.shifter.lever | shift lever
- remove trans.top.housing.bolt trans.top | top cover
```

```job
id: np435_teardown
title: NP435 teardown
search: np435 rebuild, transmission rebuild, np435 teardown, synchronizer, cluster gear, countershaft
src: S502
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > NP435 teardown order
bench: trans
- remove trans.clutch trans.support.bracket.bolt trans.support | clutch and rear support
- remove trans.shifter.boot trans.shifter.cap trans.shifter.spring trans.shifter.lever | shift lever
- remove trans.top.housing.bolt trans.top | top cover
- remove trans.case.adapter.bolt trans.case.adapter | adapter housing
- remove trans.case.front_retainer.bolt trans.case.front_retainer trans.case.front_retainer_gasket | front bearing retainer
- remove trans.case.input_shaft | input shaft, notch facing the countershaft
- remove trans.case.rear_bearing | output shaft rear bearing
- remove trans.case.output_thrust_bearing | output shaft thrust bearing
- remove trans.case.sync_34 trans.case.output_shaft | third and fourth synchronizer and output shaft
- remove trans.case.lock_plate.bolt trans.case.lock_plate trans.case.idler_shaft trans.case.idler_gear | reverse idler
- remove trans.case.counter_cap.bolt trans.case.counter_cap trans.case.counter_cap_gasket trans.case.countershaft | countershaft
```

```job
id: bw1345_teardown
title: BorgWarner 1345 teardown
search: transfer case rebuild, bw1345 rebuild, transfer case chain, transfer case teardown, stretched chain
src: S501
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > BorgWarner 1345 teardown order
bench: tcase
- remove tcase.rear_yoke.nut tcase.rear_yoke | rear yoke
- remove tcase.switch_4wd tcase.drain_plug tcase.level_plug tcase.speedo_gear | switch, plugs and speedometer gear
- remove tcase.cover.bolt tcase.cover | rear cover
- remove tcase.lockup_hub tcase.lockup_collar tcase.lockup_fork | lockup hub, collar and fork
- remove tcase.chain | chain and sprockets
- remove tcase.oil_pump.screw tcase.oil_pump | oil pump
- remove tcase.retainer_plate tcase.upper_output | retainer plate and upper output shaft
- remove tcase.shift_cam.setscrew tcase.shift_cam | shift cam, input shaft and planetary
- remove tcase.front_yoke.nut tcase.front_yoke tcase.lower_output | front yoke and lower output shaft
```

```job
id: front_driveshaft
title: Front driveshaft
search: driveshaft, drive shaft, u-joint, universal joint, front driveshaft
src: S508
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > Driveshafts
- remove driveline.front_shaft.u_bolt_nut driveline.front_shaft | front driveshaft | Grease the slip yoke splines.
```

```job
id: rear_driveshaft
title: Rear driveshaft
search: driveshaft, drive shaft, u-joint, universal joint, rear driveshaft
src: S508
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > Driveshafts
- remove driveline.rear_shaft.u_bolt_nut driveline.rear_shaft | rear driveshaft | Grease the slip yoke splines.
```

```job
id: transfer_case_yokes
title: Transfer case yokes
search: transfer case yoke, output seal, yoke seal, transfer case leak
src: S501 S508
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > BorgWarner 1345 teardown order
- after rear_driveshaft | rear driveshaft
- remove tcase.rear_yoke.nut tcase.rear_yoke | rear yoke
- after front_driveshaft | front driveshaft
- remove tcase.front_yoke.nut tcase.front_yoke | front yoke
```

```job
id: transmission_mount
title: Transmission mount
search: transmission mount, trans mount, rear support, crossmember
src: S502
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Procedures > Rear support
- note | Support the transmission on a jack. | Remove the transmission jack.
- remove trans.support.gusset_lh.nut trans.support.gusset_rh.nut trans.support.bracket.bolt trans.support.insulator.nut trans.support.crossmember.frame_bolt trans.support | rear support
```

```job
id: driveline_switches
title: Back-up lamp and 4WD switches
search: reverse light switch, backup light switch, 4wd light, 4x4 indicator switch
src: S502 S501
basis: Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts > Fasteners (no printed procedure)
- remove trans.top.backup_switch | back-up lamp switch
- remove tcase.switch_4wd | 4WD switch
```

### Jobs: front axle and suspension

```job
id: front_wheel_bearings_@
title: Front wheel bearings
search: front wheel bearings, wheel bearing, front hub, repack bearings, front bearings, hub and rotor, rotor, brake rotor
src: S602 S603
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Procedures > Locking hub; Hub and rotor; Wheel bearing adjustment
- remove faxle.@.wheel.lug_nut faxle.@.wheel | wheel
- remove faxle.@.caliper.pin faxle.@.caliper | brake caliper
- remove faxle.@.hub_cap.screw faxle.@.hub_cap | locking hub cap
- remove faxle.@.shaft_snap_ring faxle.@.lock_ring faxle.@.hub_body | snap ring, lock ring and hub body
- remove faxle.@.hub_rotor.bearing_nut faxle.@.hub_rotor | hub and rotor
- remove faxle.@.grease_seal faxle.@.inner_bearing | seal and inner bearing
```

```job
id: locking_hub_@
title: Locking hub
search: locking hub, locking hubs, manual hub, hub lock, 4wd hub
src: S602
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Procedures > Locking hub
- remove faxle.@.hub_cap.screw faxle.@.hub_cap | hub cap
- remove faxle.@.shaft_snap_ring | snap ring
- remove faxle.@.lock_ring | lock ring
- remove faxle.@.hub_body | hub body
```

```job
id: front_axle_shaft_lh
title: Front axle shaft, left
search: front axle shaft, front u-joint, axle u-joint, spindle, spindle bearing, front cv
src: S602 S603
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Procedures > Spindle and axle shafts
- after front_wheel_bearings_lh | hub and bearings
- remove faxle.lh.spindle.nut faxle.lh.spindle faxle.lh.splash_shield | spindle and splash shield
- remove faxle.lh.axle_shaft | axle shaft
```

```job
id: front_axle_shaft_rh
title: Front axle shaft, right
search: front axle shaft, front u-joint, axle u-joint, spindle, spindle bearing, front cv
src: S602 S603
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Procedures > Spindle and axle shafts
- after front_wheel_bearings_rh | hub and bearings
- remove faxle.rh.spindle.nut faxle.rh.spindle faxle.rh.splash_shield | spindle and splash shield
- remove faxle.diff.shaft_boot_clamp | boot clamps
- remove faxle.rh.axle_shaft | axle shaft | The splines only go together one way.
```

```job
id: ball_joints_lh
title: Ball joints, left
search: ball joints, ball joint, steering knuckle, king pin
src: S601 S602
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Procedures > Knuckle and ball joints
- after front_axle_shaft_lh | axle shaft
- remove faxle.steering.tie_rod.stud_nut | tie rod nuts
- remove faxle.lh.knuckle.upper_ball_joint_nut faxle.lh.knuckle.lower_ball_joint_nut faxle.lh.steering_stop faxle.lh.knuckle | steering knuckle | Lower nut first, then upper.
- remove faxle.lh.lower_ball_joint_snap_ring faxle.lh.lower_ball_joint faxle.lh.upper_ball_joint | ball joints, lower one first
```

```job
id: ball_joints_rh
title: Ball joints, right
search: ball joints, ball joint, steering knuckle, king pin
src: S601 S602
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Procedures > Knuckle and ball joints
- after front_axle_shaft_rh | axle shaft
- remove faxle.steering.drag_link.stud_nut | drag link nuts
- remove faxle.rh.knuckle.upper_ball_joint_nut faxle.rh.knuckle.lower_ball_joint_nut faxle.rh.steering_stop faxle.rh.knuckle | steering knuckle | Lower nut first, then upper.
- remove faxle.rh.lower_ball_joint_snap_ring faxle.rh.lower_ball_joint faxle.rh.upper_ball_joint | ball joints, lower one first
```

```job
id: front_coil_spring_@
title: Front coil spring
search: coil spring, front spring, sagging front end, front suspension spring, lift kit
src: S603 S602
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Procedures > Coil spring
- note | Support the frame on stands and the axle on a jack. | Remove the jack and stands.
- remove faxle.@.shock.lower_bolt | shock lower bolt
- remove faxle.@.spring_retainer_lower.nut faxle.@.spring_retainer_lower faxle.@.spring_retainer_upper.screw faxle.@.spring_retainer_upper | spring retainers
- note | Lower the axle until the spring is free. Do not hang it by the hose. | Raise the axle to seat the spring.
- remove faxle.@.coil_spring | coil spring
```

```job
id: front_shock_@
title: Front shock
search: front shock, shocks, shock absorber, front shocks
src: S602 S603
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Fasteners (no printed procedure)
- remove faxle.@.shock.upper_nut faxle.@.shock.lower_bolt faxle.@.shock | shock absorber
```

```job
id: radius_arm_@
title: Radius arm
search: radius arm, radius arm bushing, radius arm bushings, front end clunk
src: S602
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Procedures > Radius arm
- remove faxle.@.shock.lower_bolt | shock lower bolt
- remove faxle.@.spring_retainer_lower.nut faxle.@.spring_retainer_lower | spring lower retainer
- note | Loosen the axle pivot bolt. | Tighten the axle pivot bolt at ride height: 120–150 ft-lb.
- remove faxle.@.radius_arm.rear_nut faxle.@.radius_arm_insulators faxle.@.radius_arm_axle_bracket.screw faxle.@.radius_arm.upper_stud faxle.@.radius_arm.lower_bolt faxle.@.radius_arm | radius arm | Tighten the rear nut first, then the bracket screws, lower bolt and stud.
```

```job
id: tie_rod
title: Tie rod
search: tie rod, tie rod end, front end alignment, loose steering, toe
src: S601 S602
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Fasteners (no printed procedure)
- note | - | Set the toe.
- remove faxle.steering.tie_rod.stud_nut faxle.steering.sleeve_tie.clamp_nut faxle.steering.sleeve_tie faxle.steering.tie_rod | tie rod
```

```job
id: drag_link
title: Drag link
search: drag link, steering linkage, loose steering, wander
src: S601 S602
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Fasteners (no printed procedure)
- note | - | Set the toe.
- remove faxle.steering.tie_rod.stud_nut faxle.steering.sleeve_tie.clamp_nut faxle.steering.sleeve_tie faxle.steering.tie_rod | tie rod
- remove faxle.steering.drag_link.stud_nut faxle.steering.sleeve_drag.clamp_nut faxle.steering.sleeve_drag faxle.steering.drag_link | drag link
```

```job
id: front_differential
title: Front differential carrier
search: front differential, front diff, dana 44, front axle seal, front ring and pinion, front diff fluid
src: S602
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Procedures > Carrier and right stub shaft
- note | - | Refill with 3.9 US pt of gear oil.
- after front_driveshaft | front driveshaft
- after front_axle_shaft_lh | left axle shaft
- after front_axle_shaft_rh | right axle shaft
- note | Support the carrier on a jack. It drains as it comes off. | Remove the jack.
- remove faxle.diff.carrier.support_bolt faxle.diff.carrier.bolt faxle.diff.carrier | carrier | RTV sealant. Fit within five minutes.
```

### Jobs: rear axle and suspension

```job
id: rear_diff_service
title: Rear 8.8 differential service (cover and fluid)
search: rear diff service, differential fluid, diff cover, rear end fluid, gear oil change, 8.8 diff service, rear differential, diff fluid change
src: S701
basis: Rear axle, drum brakes and leaf springs (Ford 8.8) > Procedures > Cover and fluid
- note | - | Fill to the bottom of the filler hole: 5.5 US pt.
- remove raxle.fill_plug | filler plug
- remove raxle.cover.bolt raxle.cover | rear cover | Silicone bead inside the holes, fit within 15 minutes, tighten cross-wise.
```

```job
id: rear_axle_shaft_@
title: Rear axle shaft
search: rear axle shaft, c-clip, c-lock, axle shaft
src: S701
basis: Rear axle, drum brakes and leaf springs (Ford 8.8) > Procedures > Axle shaft
- remove raxle.@.wheel.lug_nut raxle.@.wheel | wheel
- remove raxle.@.drum.retainer raxle.@.drum | brake drum
- remove raxle.cover.bolt raxle.cover | rear cover, and drain | Fresh silicone; tighten cross-wise. Fill with 5.5 US pt.
- remove raxle.diff.pinion_shaft.lock_bolt raxle.diff.pinion_shaft | differential pinion shaft | Thread-locker on the lock bolt.
- remove raxle.@.c_lock | C-lock | Pull the shaft out to seat it.
- remove raxle.@.axle_shaft | axle shaft
```

```job
id: rear_wheel_bearing_@
title: Rear wheel bearing and seal
search: rear axle seal, rear wheel bearing, axle bearing, axle seal leak
src: S701
basis: Rear axle, drum brakes and leaf springs (Ford 8.8) > Procedures > Axle shaft (no printed procedure for the bearing)
- after rear_axle_shaft_@ | axle shaft
- remove raxle.@.axle_seal | axle seal
- remove raxle.@.wheel_bearing | wheel bearing
```

```job
id: rear_differential
title: Rear differential case
search: rear differential rebuild, ring gear, locker, limited slip, carrier bearings, differential case
src: S701
basis: Rear axle, drum brakes and leaf springs (Ford 8.8) > Procedures > Differential case
- after rear_axle_shaft_lh | left axle shaft
- after rear_axle_shaft_rh | right axle shaft
- note | Measure the backlash and mark one bearing cap.
- remove raxle.diff.bearing_cap_lh.bolt raxle.diff.bearing_cap_rh.bolt raxle.diff.bearing_cap_lh raxle.diff.bearing_cap_rh | bearing caps
- remove raxle.diff.case | differential case
```

```job
id: rear_pinion_seal
title: Rear pinion seal
search: pinion seal, rear pinion leak, pinion nut, pinion flange
src: S701 S508
basis: Rear axle, drum brakes and leaf springs (Ford 8.8) > Fasteners (no printed procedure)
- after rear_driveshaft | rear driveshaft
- remove raxle.pinion.flange.nut raxle.pinion.flange | pinion nut and flange
- remove raxle.pinion.seal | pinion seal
```

```job
id: rear_leaf_spring_@
title: Rear leaf spring
search: leaf spring, rear spring, overload spring, spring shackle, sagging rear, u-bolts
src: S603 S205
basis: Rear axle, drum brakes and leaf springs (Ford 8.8) > Procedures > Leaf spring
- note | Raise the frame until the spring is unloaded, tire still touching. | Lower the truck. Tighten U-bolts, then the front eye bolt, then shackles.
- remove raxle.@.spring_plate.nut raxle.@.u_bolt raxle.@.spring_plate | U-bolts and plate | Finger tight for now.
- remove raxle.@.aux_spring raxle.@.spacer_block | overload leaf and spacer block
- remove raxle.@.leaf_spring.front_bolt raxle.@.shackle.spring_bolt raxle.@.shackle.frame_bolt raxle.@.leaf_spring | leaf spring | Finger tight for now.
```

```job
id: rear_shock_@
title: Rear shock
search: rear shock, shocks, shock absorber, rear shocks
src: S603
basis: Rear axle, drum brakes and leaf springs (Ford 8.8) > Fasteners (no printed procedure)
- remove raxle.@.shock.upper_nut raxle.@.shock.lower_bolt raxle.@.shock | shock absorber
```

```job
id: wheels
title: Wheels and tires, all four
search: wheels, tires, tire rotation, lug nuts, flat tire, tire change
src: S602
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Fasteners
- remove faxle.lh.wheel.lug_nut faxle.lh.wheel | left front wheel
- remove faxle.rh.wheel.lug_nut faxle.rh.wheel | right front wheel
- remove raxle.rh.wheel.lug_nut raxle.rh.wheel | right rear wheel
- remove raxle.lh.wheel.lug_nut raxle.lh.wheel | left rear wheel
```

### Jobs: brakes

```job
id: front_brake_pads_@
title: Front brake pads
search: front brakes, brake pads, front pads, disc brakes
src: S602 S603
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Procedures > Caliper and pads
- remove faxle.@.wheel.lug_nut faxle.@.wheel | wheel
- note | Bottom the piston with a C-clamp. | Pump the brake pedal and top up the fluid.
- remove faxle.@.caliper.pin faxle.@.caliper | caliper
- remove faxle.@.pad_outer faxle.@.pad_inner | brake pads
```

```job
id: front_caliper_@
title: Front brake caliper
search: caliper, brake caliper, sticking caliper, seized caliper
src: S602 S603
basis: Front axle, suspension and steering linkage (Dana 44 TTB) > Procedures > Caliper and pads
- note | - | Bleed the brakes.
- remove faxle.@.wheel.lug_nut faxle.@.wheel | wheel
- remove faxle.@.brake_hose.bolt faxle.@.brake_hose | brake hose
- remove faxle.@.caliper.pin faxle.@.caliper | caliper
```

```job
id: rear_brake_shoes_@
title: Rear brake shoes
search: rear brakes, brake shoes, drum brakes, rear shoes, brake drum
src: S206
basis: Rear axle, drum brakes and leaf springs (Ford 8.8) > Procedures > Brake shoes
- note | - | Adjust the brakes.
- remove raxle.@.wheel.lug_nut raxle.@.wheel | wheel
- remove raxle.@.drum.retainer raxle.@.drum | brake drum
- remove raxle.@.adjuster_lever raxle.@.adjuster_spring | adjuster lever and spring
- remove raxle.@.spring_secondary raxle.@.spring_primary | return springs, secondary first
- remove raxle.@.anchor_plate | anchor pin plate
- remove raxle.@.hold_down | hold-down springs
- remove raxle.@.shoe_primary raxle.@.shoe_secondary | brake shoes and adjuster
- remove raxle.@.parking_strut | parking brake link
```

```job
id: wheel_cylinder_@
title: Rear wheel cylinder
search: wheel cylinder, leaking wheel cylinder, rear brake leak
src: S206
basis: Rear axle, drum brakes and leaf springs (Ford 8.8) > Procedures > Brake shoes (no printed procedure for the cylinder)
- note | - | Bleed the brakes.
- after rear_brake_shoes_@ | brake shoes
- remove raxle.@.brake_tube raxle.@.cylinder_link | brake tube and links
- remove raxle.@.wheel_cylinder.bolt raxle.@.wheel_cylinder | wheel cylinder
```

```job
id: master_cylinder
title: Brake master cylinder
search: master cylinder, brake master cylinder, soft brake pedal
src: S805
basis: Brake hydraulics > Master cylinder
- note | Pump the pedal, engine off, until it goes hard. | Bleed the brakes.
- remove brakes.line_mc_1 brakes.line_mc_2 | brake lines
- remove brakes.master_cylinder.nut brakes.master_cylinder | master cylinder | Booster push rod 0.980–0.995 in from the booster face.
```

```job
id: brake_booster
title: Brake booster
search: brake booster, power brake booster, vacuum booster, hard brake pedal
src: S806
basis: Brake hydraulics > Booster
- remove brakes.vacuum_hose brakes.check_valve | vacuum hose and check valve
- remove brakes.master_cylinder.nut brakes.master_cylinder | master cylinder, left on its lines
- note | In the cab, take the push rod and switch off the brake pedal pin. | Refit the push rod, switch and cotter pin on the pedal.
- remove brakes.booster.nut brakes.booster | booster
```

```job
id: combination_valve
title: Brake combination valve
search: combination valve, proportioning valve, brake warning switch, brake valve
src: S805
basis: Brake hydraulics > Combination valve
- note | Unplug the warning switch. | Plug in the switch and bleed the brakes.
- remove brakes.combination_valve.tube_nut brakes.line_mc_1 brakes.line_mc_2 brakes.line_front_lh brakes.line_front_rh brakes.line_rear | five brake lines
- remove brakes.combination_valve.screw brakes.combination_valve | combination valve
```

### Jobs: steering

```job
id: steering_gear
title: Steering gear
search: steering gear, steering box, gear box, loose steering, power steering gear
src: S807
basis: Steering gear and column > Steering gear
- remove steering.pressure_hose.gear_nut steering.pressure_hose.pump_nut steering.pressure_hose steering.return_hose.gear_nut steering.return_hose.clamp steering.return_hose | power steering hoses
- remove steering.flex_coupling.bolt | flex coupling bolt
- remove steering.pitman_arm.nut steering.pitman_arm | Pitman arm | Wheels straight ahead.
- remove steering.gear.bolt steering.gear | steering gear | Steering wheel centred.
```

```job
id: ps_pump
title: Power steering pump
search: power steering pump, ps pump, steering pump, power steering leak
src: S202
basis: Engine accessories and mounts > Procedures > Power steering pump
- remove steering.return_hose.clamp steering.return_hose.gear_nut steering.return_hose | return hose
- remove steering.pressure_hose.pump_nut steering.pressure_hose.gear_nut steering.pressure_hose | pressure hose
- remove eng.ps.adjust_bracket.bolt eng.ps.belt | belt | Do not pry on the reservoir.
- remove eng.ps.pump | power steering pump
```

```job
id: ps_hoses
title: Power steering hoses
search: power steering hose, power steering leak, pressure hose, return hose
src: S202 S807
basis: Engine accessories and mounts > Procedures > Power steering pump
- remove steering.return_hose.clamp steering.return_hose.gear_nut steering.return_hose | return hose
- remove steering.pressure_hose.pump_nut steering.pressure_hose.gear_nut steering.pressure_hose | pressure hose
```

```job
id: pitman_arm
title: Pitman arm
search: pitman arm, pitman
src: S807
basis: Steering gear and column > Steering gear
- remove faxle.steering.drag_link.stud_nut | drag link nuts
- remove steering.pitman_arm.nut steering.pitman_arm | Pitman arm | Wheels straight ahead.
```

```job
id: steering_wheel
title: Steering wheel
search: steering wheel, horn pad, horn
src: S808
basis: Steering gear and column > Fasteners (no printed procedure)
- remove steering.horn_pad.screw steering.horn_pad | horn pad
- remove steering.wheel.nut steering.wheel | steering wheel
```

```job
id: intermediate_shaft
title: Steering intermediate shaft
search: intermediate shaft, steering shaft, rag joint, flex coupling, steering play
src: S808
basis: Steering gear and column > Fasteners (no printed procedure)
- remove steering.intermediate_shaft.coupling_nut steering.intermediate_shaft.column_bolt steering.intermediate_shaft | intermediate shaft | Wheels and steering wheel straight ahead.
```

### Jobs: electrical

```job
id: battery
title: Battery
search: battery, dead battery, battery cable, battery replacement
src: S219 S415
basis: Electrical > Component locations (no printed procedure)
- remove elec.harness.start_cable_ground | ground cable
- remove elec.harness.start_cable_battery | positive cable
- remove elec.battery_clamp.nut elec.battery_clamp | hold-down clamp
- remove elec.battery | battery
```

```job
id: starter
title: Starter
search: starter, starter motor, no crank, starter replacement
src: S201
basis: Engine accessories and mounts > Procedures > Starter
- remove elec.harness.start_cable_ground | battery ground cable
- remove elec.harness.start_cable_starter | starter cable
- remove eng.starter.bolt eng.starter | starter
```

```job
id: starter_relay
title: Starter relay
search: starter relay, starter solenoid, solenoid, clicking no start
src: S415
basis: Electrical > Component locations (no printed procedure)
- remove elec.harness.start_cable_ground | battery ground cable
- remove elec.harness.start_cable_battery elec.harness.start_cable_starter elec.harness.start_w32_relay elec.fuse_links | cables, start wire and fuse links
- remove elec.starter_relay.screw elec.starter_relay | starter relay
```

```job
id: distributor
title: Distributor
build: duraspark2
search: distributor, distributor removal, ignition timing, vacuum advance, pickup
src: S201 S413
basis: Electrical > Ignition hardware on the engine (no printed procedure)
- remove eng.ign.plug_wire_{1..6} eng.ign.coil_wire eng.ign.cap | cap and wires
- note | Mark where the rotor points. | Check the rotor is on its mark, then set the timing.
- remove eng.ign.vacuum_hose | vacuum hose
- remove eng.ign.dist_clamp.bolt eng.ign.dist_clamp eng.ign.distributor | distributor
```

```job
id: ignition_coil
title: Ignition coil
search: coil, ignition coil, no spark, weak spark
src: S201 S413
basis: Electrical > Ignition hardware on the engine (no printed procedure)
- remove eng.ign.coil_wire eng.ign.coil_connector eng.tfi.coil_plug | coil wire and connector
- remove eng.ign.coil_bracket.bolt eng.ign.coil eng.ign.coil_bracket eng.tfi.coil_bracket.bolt eng.tfi.coil eng.tfi.coil_bracket | coil and bracket
```

```job
id: ignition_module
title: Ignition module
build: duraspark2
search: ignition module, duraspark module, blue grommet module, no spark
src: S401 S407
basis: Electrical > Component locations (no printed procedure)
- remove elec.ign_module.screw elec.ign_module | ignition module
```

```job
id: distributor_tfi
title: Distributor (TFI-IV)
build: -duraspark2
search: tfi distributor, distributor, hall effect stator, pip sensor, ignition timing
src: S206 S231
basis: Factory equipment the build replaces (no printed procedure)
- remove eng.ign.plug_wire_{1..6} eng.ign.coil_wire eng.ign.cap | cap and wires
- note | Mark where the rotor points. | Check the rotor is on its mark. Set 10 degrees BTDC with SPOUT unplugged.
- remove eng.tfi.module_plug | module connector
- remove eng.ign.dist_clamp.bolt eng.ign.dist_clamp eng.tfi.distributor | distributor
```

```job
id: tfi_module
title: TFI-IV ignition module
build: -duraspark2
search: tfi module, ignition module, no spark, hot stall
src: S206
basis: Factory equipment the build replaces
- remove eng.tfi.module_plug | module connector
- remove eng.tfi.module.screw eng.tfi.module | module | Silicone grease on the module's metal base.
```

```job
id: air_pump
title: Thermactor air pump
build: -air_delete
search: air pump, smog pump, thermactor, air pump belt
src: S206 S230
basis: Factory equipment the build replaces (no printed procedure)
- remove eng.smog.belt | belt
- remove eng.smog.hose_pump | hose
- remove eng.smog.arm.bolt eng.smog.arm | adjusting arm
- remove eng.smog.pump.pivot_bolt eng.smog.pump | air pump
- remove eng.smog.bracket.bolt eng.smog.bracket | bracket
```

```job
id: tank_switch
title: Fuel tank switch (dash)
search: tank switch, fuel tank switch, selector switch, dual tank switch
src: S403
basis: Electrical > How the tank selector works on the 4.9L (no printed procedure)
- remove elec.selector_switch.nut elec.selector_switch.screw elec.selector_switch | tank switch
```

### Jobs: body

```job
id: hood
title: Hood
search: hood, remove hood, hood hinge
src: S804
basis: Frame, cab, front sheet metal and box > Body procedures > Hood
- remove body.hood.link_bolt body.hood.hinge_bolt body.hood | hood
```

```job
id: hood_latch
title: Hood latch
search: hood latch, hood stuck, hood release
src: S803
basis: Frame, cab, front sheet metal and box > Fasteners (no printed procedure)
- remove body.hood_latch.screw body.hood_latch | hood latch
```

```job
id: grille
title: Grille
search: grille, front grille, grille insert
src: S803
basis: Frame, cab, front sheet metal and box > Body procedures > Grille
- remove body.grille.screw body.grille | grille
```

```job
id: headlamp_@
title: Headlamp
search: headlamp, headlight, headlight bulb, headlamp door
src: S803
basis: Frame, cab, front sheet metal and box > Body procedures > Front fender
- remove body.headlamp_door_@ | headlamp door
- remove body.headlamp_@ | headlamp
```

```job
id: front_bumper
title: Front bumper
search: front bumper, bumper
src: S803
basis: Frame, cab, front sheet metal and box > Fasteners (no printed procedure)
- remove body.bumper_front.bolt body.bumper_front | front bumper
```

```job
id: front_fender_lh
title: Front fender, left
search: fender, front fender, remove fender
src: S803
basis: Frame, cab, front sheet metal and box > Body procedures > Front fender
- remove body.headlamp_door_lh body.headlamp_lh | headlamp
- note | Free the hood latch cable and the hood prop spring screw. | Refit the hood prop spring screw and hood latch cable.
- remove body.fender_lh.support_bolt body.fender_lh.cab_bolt body.fender_lh.cowl_screw body.fender_lh.cowl_bolt body.fender_lh.apron_bolt body.fender_lh | fender
```

```job
id: front_fender_rh
title: Front fender, right
search: fender, front fender, remove fender
src: S803
basis: Frame, cab, front sheet metal and box > Body procedures > Front fender
- after battery | battery
- remove elec.battery_tray.screw elec.battery_tray | battery tray
- remove body.headlamp_door_rh body.headlamp_rh | headlamp
- note | Free the main harness and the hood prop spring screw. | Refit the hood prop spring screw and main harness.
- remove body.fender_rh.support_bolt body.fender_rh.cab_bolt body.fender_rh.cowl_screw body.fender_rh.cowl_bolt body.fender_rh.apron_bolt body.fender_rh | fender
```

```job
id: door_@
title: Door
search: door, remove door, door hinge, sagging door
src: S803
basis: Frame, cab, front sheet metal and box > Fasteners (no printed procedure)
- note | Support the door. | Check the door's gaps.
- remove body.door_@.hinge_screw body.door_@ | door
```

```job
id: seat
title: Bench seat
search: seat, bench seat, remove seat
src: S803
basis: Frame, cab, front sheet metal and box > Fasteners (no printed procedure)
- remove body.seat.track_bolt body.seat | seat
```

```job
id: tailgate
title: Tailgate, handle and latch bracket
search: tailgate, tailgate handle, tailgate latch, remove tailgate
src: S809
basis: Frame, cab, front sheet metal and box > Body procedures > Tailgate
- remove body.tailgate_handle.screw body.tailgate_handle | handle
- remove body.tailgate_latch_bracket.screw body.tailgate_latch_bracket | latch bracket
- note | Unhook the support straps. | Hook the support straps on.
- remove body.tailgate | tailgate
```

```job
id: tailgate_latch_@
title: Tailgate latch
search: tailgate latch, tailgate will not close, tailgate striker
src: S809
basis: Frame, cab, front sheet metal and box > Fasteners (no printed procedure)
- remove body.tailgate_latch_@.screw body.tailgate_latch_@ | tailgate latch
```

```job
id: pickup_box
title: Pickup box (bed)
search: bed, pickup bed, box, truck bed, remove bed
src: S316 S815
basis: Frame, cab, front sheet metal and box > Body procedures (no printed procedure)
- remove fuel.mid_tank.filler.clamp fuel.mid_tank.filler.screw fuel.mid_tank.filler | front tank filler
- remove fuel.aft_tank.filler.clamp fuel.aft_tank.filler.screw fuel.aft_tank.filler | rear tank filler
- note | Unplug the rear lamps. | Plug in the rear lamps.
- remove body.box.bolt body.box | pickup box
```

### Jobs: wiring tours

```job
id: duraspark_wiring
title: Duraspark II ignition wiring
build: duraspark2
search: duraspark ii wiring, duraspark wiring, ignition wiring, no spark, coil wiring, ignition harness
src: S401 S407
basis: Electrical > Duraspark II module pinout; Wire runs; Connectors
- show elec.ign_module elec.harness.ign_module_{white,red,orange,purple,black,green} | Module: six wires to connectors C321 and C323.
- show elec.c321 elec.harness.ign_module_white elec.harness.ign_module_red elec.harness.ign_w20 elec.harness.ign_w32 | C321: the colours cross. Module white to harness red / light blue (START); module red to harness white / light blue (RUN).
- show elec.c323 elec.harness.ign_w144 elec.harness.ign_w147 elec.harness.ign_w60 elec.harness.ign_w11 | C323: orange and purple are the pickup signal, black is ground, green switches the coil.
- show elec.c322 eng.ign.distributor eng.ign.stator eng.ign.w144 eng.ign.w147 eng.ign.w60 | C322: the distributor pickup.
- show eng.ign.coil eng.ign.coil_connector eng.ign.w11 eng.ign.w16 elec.harness.ign_w11 elec.harness.ign_w16_coil elec.harness.ign_w11_tach | Coil: BATT is red / light green (16); TACH is dark green / yellow (11).
- show elec.c325 elec.harness.ign_w16_resistor elec.harness.ign_w262 | Coil feed: RUN through the resistance wire (16); START straight through brown / pink (262).
- show eng.ign.coil_wire eng.ign.cap eng.ign.plug_wire_{1..6} | Firing order 1-5-3-6-2-4.
```

```job
id: charging_wiring
title: Charging system wiring
search: charging wiring, alternator wiring, not charging, ammeter, voltage regulator
src: S402
basis: Electrical > Wire runs
- show eng.alt.alternator elec.harness.chg_w38_output | Alternator output: black / orange (38).
- show elec.starter_relay elec.fuse_links elec.harness.chg_w38_shunt | To the battery through the ammeter shunt and the fuse links at the starter relay.
- show elec.c610 elec.harness.chg_w655 elec.harness.chg_w654 | Ammeter: red / orange (655) and yellow / light green (654), through C610.
- show eng.alt.alternator elec.harness.chg_w36 elec.harness.chg_w904 | Regulator: yellow / white (36) senses the battery; light green / red (904) turns it on.
- show elec.harness.chg_w4 | Choke heater: white / black (4) from the alternator.
```

```job
id: starting_wiring
title: Starting system wiring
search: starter wiring, no crank wiring, starting circuit, starter relay wiring, clutch switch
src: S401
basis: Electrical > Wire runs
- show elec.battery elec.harness.start_cable_battery elec.starter_relay | Battery to the starter relay.
- show elec.harness.start_w32_switch elec.clutch_switch | Key at START: red / light blue (32) to the clutch switch.
- show elec.harness.start_w32_relay elec.c121 | Clutch down: 32 goes on through C121 to the relay.
- show elec.harness.start_cable_starter eng.starter | The relay closes: battery to the starter.
- show elec.harness.start_cable_ground elec.harness.gnd_engine_body | Grounds: battery to engine, engine to body.
```

```job
id: tank_wiring
title: Fuel tank selector wiring
search: fuel tank wiring, tank selector wiring, fuel gauge wiring, dual tank wiring
src: S403
basis: Electrical > How the tank selector works on the 4.9L; Wire runs
- show elec.selector_switch elec.harness.fuel_w973 | Switch feed: red (973), hot in START and RUN.
- show fuel.selector_valve elec.harness.fuel_w674 elec.harness.fuel_w57_valve | Valve: brown / white (674) powers it for the front tank. With no power the engine draws from the rear.
- show fuel.mid_tank.sender elec.harness.fuel_w673 elec.harness.fuel_w57_mid | Front sender: dark blue / yellow (673).
- show fuel.aft_tank.sender elec.harness.fuel_w675 elec.harness.fuel_w57_aft | Rear sender: yellow / light blue (675).
- show elec.harness.fuel_w29 | Fuel gauge: yellow / white (29).
```

## Open items

### Where the sources disagree with the brief

| Topic | The brief | What the sources say | Effect on the model | Src |
| --- | --- | --- | --- | --- |
| Interior colour | Beige (`#C2B299`) | The 1986 choices were Canyon Red, Chestnut, Regatta Blue and Medium Grey. Chestnut is the nearest. | The brief's colour is used until the trim code on the door label is read | S802 S812 |
| Exterior colour | Dark Spruce Green (`#1B3B2B`) | Ford code 4J, "Dark Spruce Metallic". No published colour value was found. | The brief's colour is used, drawn as a metallic | S802 S811 |
| Transmission | NP435 | The 1986 dealer book makes the T-18 standard and the NP435 a fleet option; the parts catalog lists an NP435 for 1983–86 F-150 4x4 | NP435 modelled, as specified | S512 S516 |
| Transfer case | BorgWarner 1345 | The 1986 dealer book gives the F-150 an NP208; the parts catalog lists a Warner 1345 for 1986–87 F-150 | BorgWarner 1345 modelled, as specified. Read the tag. | S512 S513 |
| Rear axle | Ford 8.8 | 1983–86 F-150s were built with the 8.8 or the 9 in | 8.8 modelled, as specified | S703 |
| Alternator | "1G/2G per 1986 spec" | The sources do not settle it. The catalog lists an external regulator, an integral regulator from 1985 on, and an integral-regulator alternator with no year given; the 1986 wiring manual draws an integral regulator but its location figures still show one on the right fender apron | Modelled from outside only, as the brief asks. Which type it is decides its rear housing and wiring; both wiring versions are in the wire table | S210 S206 S402 S412 S414 |
| Smog equipment | Air pump deleted | A stock truck also had an EGR valve, charcoal canister, catalytic converter and heated-air cleaner | None is in the part tree. Each is added only if confirmed on the truck. | S206 S307 S308 |
| Skid plates | Not mentioned | A 4x4 option in 1986, not standard | The transfer case and midship tank plates are in the part tree labelled as optional equipment. The aft tank rests in its two plates in the catalog drawing, so those are kept without the label. Confirm all of them on the truck. | S802 S313 S314 |
| Rear bumper | Not mentioned | A Standard-trim Styleside had none | No rear bumper in the part tree | S802 |
| Fan shroud | "Radiator + shroud" | The catalog lists a full shroud for this engine only with super cooling or A/C | Modelled as a fan guard until checked | S217 |

### Values the sources dispute

54 rows are marked "Disputed". Each one says, where it stands, who prints what and which value the row uses. This list is written by `npm run spec:disputes`, and `npm run spec` fails if it and the rows differ.

| Row | Item | Section |
| --- | --- | --- |
| `eng.top.valve_cover.bolt` | Valve cover bolts and lock washers | Engine long block |
| `eng.top.pushrod_cover.screw` | Pushrod cover screws and grommets | Engine long block |
| `eng.manifold.exhaust.joint_nut` | Intake to exhaust manifold joint nuts and lock washers | Engine long block |
| `eng.front.damper.bolt` | Damper bolt and washer | Engine long block |
| `eng.front.thrust_plate.bolt` | Camshaft thrust plate bolts and lock washers | Engine long block |
| `eng.oil.pan.screw` | Oil pan screws | Engine long block |
| `eng.oil.pickup.screw` | Oil inlet tube to pump screws | Engine long block |
| `eng.oil.pump.bolt` | Oil pump to block bolts | Engine long block |
| `eng.oil.filter_insert` | Oil filter mounting insert | Engine long block |
| `eng.cool.thermostat_housing.bolt` | Water outlet housing bolts | Engine accessories and mounts |
| `eng.fuel_pump.screw` | Fuel pump screws | Engine accessories and mounts |
| `eng.mount_{lh,rh}.block_bolt` | {Left,Right} insulator to block bolts | Engine accessories and mounts |
| `eng.carb.mount_nut` | Carburetor-to-manifold nuts, on studs | Carter YFA carburetor, mounting stack and air cleaner |
| `eng.carb.choke_plate.screw` | Choke plate screws | Carter YFA carburetor, mounting stack and air cleaner |
| `trans.clutch.pressure_plate.bolt` | Pressure plate to flywheel bolts and lock washers | Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts |
| `trans.case.housing.clutch_housing_bolt` | Transmission to clutch housing bolts | Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts |
| `trans.support.insulator.nut` | Insulator stud nuts under the crossmember | Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts |
| `driveline.rear_shaft.u_bolt_nut` | Rear driveshaft U-bolt nuts | Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts |
| `trans.top.backup_switch` | Back-up lamp switch | Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts |
| `tcase.drain_plug` | Drain plug | Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts |
| `tcase.level_plug` | Fluid level plug | Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts |
| `tcase.switch_4wd` | Four-wheel-drive indicator switch | Clutch, NP435 transmission, BorgWarner 1345 transfer case and driveshafts |
| `faxle.{lh,rh}.hub_cap.screw` | {Left,Right} hub cap capscrews | Front axle, suspension and steering linkage |
| `faxle.{lh,rh}.hub_rotor.bearing_nut` | {Left,Right} wheel bearing adjusting nut | Front axle, suspension and steering linkage |
| `faxle.{lh,rh}.spindle.nut` | {Left,Right} spindle-to-knuckle nuts | Front axle, suspension and steering linkage |
| `faxle.{lh,rh}.knuckle.lower_ball_joint_nut` | {Left,Right} lower ball joint nut | Front axle, suspension and steering linkage |
| `faxle.{lh,rh}.spring_retainer_lower.nut` | {Left,Right} spring lower retainer nut, inside the coil | Front axle, suspension and steering linkage |
| `faxle.{lh,rh}.shock.upper_nut` | {Left,Right} shock upper stud nut | Front axle, suspension and steering linkage |
| `faxle.{lh,rh}.shock.lower_bolt` | {Left,Right} shock lower bolt and nut | Front axle, suspension and steering linkage |
| `faxle.{lh,rh}.jounce_bumper.screw` | {Left,Right} jounce bumper screw | Front axle, suspension and steering linkage |
| `faxle.{lh,rh}.radius_arm.rear_nut` | {Left,Right} radius arm rear nut | Front axle, suspension and steering linkage |
| `faxle.{lh,rh}.radius_arm.upper_stud` | {Left,Right} radius arm to axle arm stud | Front axle, suspension and steering linkage |
| `faxle.{lh,rh}.radius_arm.lower_bolt` | {Left,Right} radius arm to axle arm lower bolt | Front axle, suspension and steering linkage |
| `faxle.diff.ring_gear.bolt` | Ring gear bolts | Front axle, suspension and steering linkage |
| `faxle.steering.drag_link.stud_nut` | Drag link ball stud nuts, castellated, with cotter pins | Front axle, suspension and steering linkage |
| `raxle.diff.pinion_shaft.lock_bolt` | Differential pinion shaft lock bolt | Rear axle, drum brakes and leaf springs |
| `raxle.diff.bearing_cap_{lh,rh}.bolt` | {Left,Right} differential bearing cap bolts | Rear axle, drum brakes and leaf springs |
| `raxle.pinion.flange.nut` | Pinion nut | Rear axle, drum brakes and leaf springs |
| `raxle.{lh,rh}.spring_plate.nut` | {Left,Right} spring U-bolt nuts | Rear axle, drum brakes and leaf springs |
| `raxle.{lh,rh}.leaf_spring.front_bolt` | {Left,Right} spring front eye bolt and nut | Rear axle, drum brakes and leaf springs |
| `raxle.{lh,rh}.shock.upper_nut` | {Left,Right} rear shock upper stud nut | Rear axle, drum brakes and leaf springs |
| `raxle.{lh,rh}.shock.lower_bolt` | {Left,Right} rear shock lower bolt and nut | Rear axle, drum brakes and leaf springs |
| `raxle.fill_plug` | Filler plug, magnetic | Rear axle, drum brakes and leaf springs |
| `exhaust.clamp_muffler.nut` | U-bolt clamp nuts | Exhaust system |
| `exhaust.hanger_muffler.screw` | Muffler hanger nuts and screws | Exhaust system |
| `exhaust.hanger_rear.screw` | Rear hanger to frame screws | Exhaust system |
| `chassis.engine_bracket_{lh,rh}.bolt` | {Left,Right} engine support bracket to crossmember | Frame, cab, front sheet metal and box |
| `body.radiator_support.mount_bolt` | Radiator support mount bolt and nut | Frame, cab, front sheet metal and box |
| `steering.gear.bolt` | Steering gear to frame bolts | Steering gear and column |
| `steering.pitman_arm.nut` | Pitman arm nut and washer | Steering gear and column |
| `steering.flex_coupling.bolt` | Flex coupling to gear input shaft bolt | Steering gear and column |
| `steering.pressure_hose.gear_nut` | Pressure hose fitting at the gear | Steering gear and column |
| `steering.return_hose.gear_nut` | Return hose fitting at the gear | Steering gear and column |
| `eng.ign.plug_{1..6}` | No. {1..6} spark plug | Electrical |

### Other disagreements between sources

These are not on a fastener row. Each is described where it stands.

| Topic | What is printed | Src |
| --- | --- | --- |
| Rocker arm design for 1986 | Bolt-down in the 1985 manual and the 1986 dealer sheet; Chilton and one passage of the service data still describe the 1980–84 stud and nut | S228 S229 S206 S603 |
| Manifold studs | Three nuts on studs in the 1980 drawing; the 1985 manual's copy was read as marking two stud positions. The total of 13 fasteners is the same. | S201 S228 |
| Fan clutch mounting | One left-hand thread in the 1985 F-series drawing; a flange with four screws in the 1987 manual | S228 S203 |
| Oil pan shape | The 1980 exploded view draws the deep section toward the front; the oil pan drawing reads as deep from the middle back. The model uses the second. | S201 S206 |
| Crankshaft pulley | One piece with the damper in the 1985 key and on the 1986 dealer sheet; the torque chart still has a pulley-to-damper bolt row | S228 S229 S206 |
| Manifold tightening order | Chilton numbers the same drawing differently from Ford and Haynes | S201 S206 S205 S603 |
| PCV valve position | Front of the rocker cover in one source, rear in the other | S201 S206 |
| Alternator type | External regulator against integral regulator; see the table above | S210 S206 S402 S412 S414 |
| Regulator turn-on wire, circuit 904 | Terminal I on the 1986 factory page; terminal S in the 1985 diagram and in the site owner's correction | S402 S412 |
| Module ground wire at the module | Black with a light green stripe (1981, 1986) against plain black (1980, specialists) | S401 S407 S411 S420 |
| Start bypass | Ignition switch terminal I2 (F-series manuals) against the starter relay's I terminal (a general Duraspark II article) | S401 S407 S420 |
| Ballast resistance | 1.1 ohm (Ford) against 0.8–1.6 ohm (a general Duraspark II article) | S401 S420 |
| Engine-to-body ground, body end | G209 on the start and ignition page, G710 on the grounds page | S401 S404 |
| Tachometer lead | Marked 8-cylinder only on the factory page; the site owner's annotation says that is wrong | S401 |
| Ignition coil position | "At distributor" in the text; its own bracket forward of the distributor in the figures | S401 S407 S413 |
| Connector C610 position | Right front wheel well in the wiring manual; a connector drawing seems to read left-hand forward | S402 S417 |
| Front caliper retention | Driven pins in Chilton's procedure; a key retaining screw in its torque chart | S603 |
| Front pinion preload | Printed as "2.25–2.43 N·m (20–40 in-lb)", which do not convert to each other | S601 S602 |
| Spindle-to-knuckle nuts | Six a side in the parts catalog's 1986 axle lists; five in the 1987 exploded view; eight a side in the catalog's lists for earlier axles | S620 S602 |
| Front rotor, new thickness | 1.190 in in an earlier Ford printing; 1.185 and 1.195 in from two replacement makers | S615 S717 |
| Front hub and rotor | Two pieces bolted together on the 4x4 in the earlier Ford section and the 1985 figure; one assembly number in the parts catalog; the 1987 table lists both kinds | S615 S601 S620 S602 |
| Front wheel bearing nut change | Trucks built after June 30, 1985 in one text; "From 12/85" on a replacement nut's listing | S603 S717 |
| Front pinion yoke | Yokes for both the 1310 and the 1330 joint series are listed for this axle; every front driveshaft joint listed for the axle end has 1.125 in caps | S717 |
| Front outer axle shaft diameter | 1.21 in and 1.25 in on two specialist pages | S610 S611 |
| Rear pinion preload, new bearings | 16–29 in-lb against 17–27 | S701 S702 S206 S603 |
| Rear axle capacity | 5.5 pt against 6.5 pt in an older general table | S702 S704 |
| Rear axle fill level | Bottom of the filler hole (Ford) against 1/2 in below it (Chilton) | S701 S603 |
| Rear drum for 1986 | Two drums are catalogued, with a 2.87 in and a 3.45 in centre hole. The 1983–86 axle shaft's 2.774 in pilot fits the first; the model draws that one. | S717 |
| Rear pinion splines | 30 on three makers' pinion flanges and a specialist page; 28 on two gear-set listings | S717 S720 |
| Rear ring gear bolts | 10 in Ford's catalog and a specialist page; one gear-set listing prints 12 | S703 S720 S717 |
| Left rear axle shaft length | 33-7/32 in in Ford's catalog; 33.06 to 33.26 in from four replacement makers, who do not say where they measure from | S703 S717 |
| Rear shock upper mount | A stud in Ford's illustrations; an eye on two replacement shocks | S707 S723 S717 |
| Rear spring U-bolt nut torque | 75–115 ft-lb on the 1985 figure; 75–100 in a 1980–81 Ford bulletin | S723 S603 |
| Cab height and load height | 73.4 and 32.7 in (1986, "estimated empty") against 72.4 and 31.1 in (1982) | S802 S801 |

### Check on the truck

These cannot be settled from documents. Each one unblocks the rows named.

**Identity**

1. Transfer case tag on the rear cover: BorgWarner 1345 or NP208.
2. Transmission: NP435 (aluminium top cover, power take-off cover on the right) or T-18.
3. Rear axle: 10-bolt stamped cover (8.8) or no removable cover (9 in). Ratio tag under a cover bolt.
4. Front axle ratio tag, and the build date on the door label (it decides which front wheel bearing nut the truck has).
5. Door label trim code, paint code and gross vehicle weight rating.
6. Rear axle tag (it decides which axle shaft lengths apply).

**Engine**

7. Valve cover bolt count; pushrod cover screw count (the model draws six, read off the 1980 drawing); timing cover bolt count; crankshaft pulley bolt count; nuts at the intake-to-exhaust manifold joint; bolts in the engine rear cover plate.
8. Rocker arms: a bolt head (expected on a 1985–86 head) or a nut on a stud (an earlier head). Which manifold positions carry nuts on studs.
9. Intake manifold: does a magnet stick.
10. PCV valve at the front or the rear of the valve cover.
11. Air pump port plugs in the head: how many, and what thread.
12. Whether an EGR valve, charcoal canister, catalytic converter or heated-air tube is still fitted.
13. Carburetor tag; air horn screw count (6 or 7); choke cap held by screws or rivets; choke plate and throttle plate screw counts; choke pulldown type; whether there is a spacer under the carburetor; air cleaner shape; accelerator cable bracket screw count.
14. Alternator: is there a separate regulator on the right fender apron; does the adjusting arm anchor on the block or on the water pump; one belt or two.
15. Fan shroud or fan guard. Fan clutch: screwed onto the pump shaft with one large nut, or a flange with four screws. How many screws hold the fan to the clutch. Whether a second pulley is bolted to the crankshaft damper for the power steering belt.
16. Fuel pump, starter, alternator bracket, power steering bracket and coil bracket bolt counts; bolts from each front engine mount insulator into the block; whether the power steering bracket has the long bolt and spacer.
17. How the distributor cap is retained. Which cap tower is No. 1 (the model puts it at the rear).

**Drivetrain and chassis**

18. Where the clutch slave cylinder sits on the clutch housing (no six-cylinder view was found; the model's position is an estimate). Gearshift housing bolt count (8 or 10); bolt counts for clutch housing to engine, transmission to clutch housing, pressure plate and adapter housing. Where the clutch housing bolts sit on the engine's rear face: the engine model leaves that flange without holes until this is known.
19. Driveshaft ends: U-bolts or straps, and how many nuts.
20. Front suspension: stabilizer bar, steering damper, one or two shocks per side; radius arm brackets held by two rivets and one bolt, or by two bolts; bolts from each spring and shock bracket into the frame (the parts catalog draws three); nuts holding each shock lower bracket to its radius arm; a boot on the right axle shaft slip joint; snap rings on the lower ball joints. Front axle: nuts holding each spindle to its knuckle (six expected); the two support arm tab bolts at the carrier; whether hub and rotor are separate pieces.
21. Rear suspension: number of leaves and the spring code on the door label (it decides the spring's rear length and rating); overload leaf brackets per side and their bolts; shocks staggered or not, and whether the top of each shock is a stud or an eye; spring hangers riveted or bolted; axle vent fitting or plain bolt at the junction block. Rear brakes: how many push-on retainers hold each drum, and the diameter of the pilot on the axle shaft flange (2.774 in expected). Lug nut hex size.
22. Skid plates fitted: transfer case, midship tank, aft tank.
23. Tank strap, shield and skid plate fastener counts; selector valve bolt count (1 or 2); which side each filler door is on.
24. Pickup box bolt count (6 or 8); cab, bumper, fender, hood hinge and seat track bolt counts; one headlamp or two per side.
25. Brake booster nut count; steering gear bolt count.

**Wiring**

26. Coil BATT terminal voltage with the key in RUN, to show whether the conversion feeds the coil through the resistance wire.
27. Ignition module and starter relay screw counts; battery tray and hold-down fastener counts.
28. Where the coil is mounted; whether the module's ground wire is black or black with a light green stripe; where the engine ground wire ends on the body; whether the clutch pedal has a lockout switch.
29. Where the harness runs (the model's routes are estimates): where C610, C121 and C127 sit; whether the external regulator is fitted; the battery group size; the battery and starter cable routes.

**Dimensions no source prints**

30. Engine: the outside dimensions rated U in "Layout the model is built on". Frame: width between the rails, crossmember positions. Axles: housing width, tube diameter, track. These are needed to model to scale and are estimated until measured.

### What could not be read

- **The 1986 Ford Truck Shop Manual.** No complete digitized copy was found. The rear axle section read has a page footed "REV: AUG. 85"; every other "1986" torque here comes from the service database's copy of Ford's chart or from the 1985 and 1987 manuals.
- **A parts list for the front differential.** None was read, so its bearings, seal and gears are single nodes in the part tree and cannot be taken apart further yet.
- **Several factory sections on the Bullnose reference site** (front hubs, tie rods, stabilizer bar, rear suspension) are embedded documents that most of the research passes could not open. The 1985 engine section was read in the page's own viewer in a later pass (S228), so a second attempt at the others may succeed. The 1981 engine section on the same page was read only as far as page 21-11-16.
- **Wrench sizes.** Not printed in any source read.
- **Chilton and Haynes** were not consulted for the transmission and transfer case.
- Forum threads on ford-trucks.com returned errors; anything from them came from search excerpts and is rated C.

## Sources

"Bullnose reference site" is Gary's Garagemahal (garysgaragemahal.com), an enthusiast site that hosts scans of Ford publications for 1980–86 trucks. Where a row names a Ford document, the Ford document is the source and the site is only where it was read. Some of its scans carry the site owner's own annotations; none of those is used as a factory value.

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S106 | Ford Master Parts Catalog, 4.9L engine illustrations and lists, with the hosting site's notes | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/300-six1.html |
| S108 | 1983 Ford Light Truck Facts Book | Ford dealer book | 1983 | https://archive.org/details/1983-ford-light-truck-facts-book |
| S110 | ford-trucks.com thread on rocker arm type, with three related threads on the rockers and the pushrod cover (search excerpts only) | Forum | — | https://www.ford-trucks.com/forums/417904-stud-or-pedestal-mount.html |
| S111 | ARP head stud kit listing for the 240/300 six (count of head fasteners only) | Retailer | — | https://www.cjponyparts.com/arp-hex-head-stud-kit-6-cylinder-240-300/p/HBK1524001/ |
| S201 | 1980 Ford Truck Shop Manual, engine volume (groups 21 to 29) | Ford shop manual | 1980 | https://archive.org/details/1980-ford-truck-bce-shop-manual |
| S202 | 1980 Ford Truck Shop Manual, body, chassis and electrical volume | Ford shop manual | 1980 | https://archive.org/details/1980-ford-truck-bce-shop-manual |
| S203 | 1987 Ford Light Truck Shop Manual, engine volume | Ford shop manual | 1987 | https://archive.org/details/ford1987broncoeconolinelighttrucke150e250e350f150f250f350engineshopmanualbocr574pages |
| S204 | Chilton's Ford Pick-Ups and Bronco 1976–86 Repair Manual (text copy) | Aftermarket manual | 1976–86 | https://archive.org/details/chilton-book-company-chiltons-ford-pick-ups-and-bronco-1976-86-repair-manual.-26 |
| S205 | Haynes Ford Pick-ups and Bronco 1980 thru 1995 | Aftermarket manual | 1980–95 | https://archive.org/details/haynes-ford-pick-ups-bronco-1980-to-1995-automotive-repair-manual-mark-christman |
| S206 | Operation CHARM service data, 1986 Ford F 150 4WD Pickup L6-300 4.9L (reproduces Ford torque charts and figures) | Service database | 1986 | https://charm.li/Ford%20Truck/1986/F%20150%204WD%20Pickup%20L6-300%204.9L/Repair%20and%20Diagnosis/ |
| S207 | Ford Master Parts Catalog, water pumps | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/water-pump-s--illustrations.html |
| S208 | Ford Master Parts Catalog, cooling fan, clutch and related parts | Ford parts catalog | 1980–87 | https://www.garysgaragemahal.com/cooling-fan-s--illustrations.html |
| S209 | Bullnose reference site, thermostats (summary of the parts catalog) | Specialist site | 1980–86 | https://www.garysgaragemahal.com/thermostats.html |
| S210 | Ford Master Parts Catalog, alternator application chart and mounting parts | Ford parts catalog | 1980–87 | https://www.garysgaragemahal.com/alternators.html |
| S211 | Ford Master Parts Catalog, power steering pump lists and illustration | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/power-steering.html |
| S212 | Ford Master Parts Catalog, starter application chart | Ford parts catalog | 1980–87 | https://www.garysgaragemahal.com/starters.html |
| S213 | Ford Master Parts Catalog, engine front supports | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/engine-perches.html |
| S214 | Ford Master Parts Catalog, exhaust system, 300 six | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/exhaust-systems.html |
| S215 | Ford Master Parts Catalog, radiators | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/radiators.html |
| S216 | Ford Master Parts Catalog, radiator hose application chart | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/radiator-hoses.html |
| S217 | Ford Master Parts Catalog, fan shrouds | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/shroud-part-s.html |
| S218 | Ford Master Parts Catalog, drive belt chart | Ford parts catalog | 1986 | https://www.garysgaragemahal.com/drive-belts.html |
| S219 | Ford Master Parts Catalog, fenders, aprons and battery tray | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/battery-trays.html |
| S220 | Ford Master Parts Catalog, coolant recovery and washer reservoirs, with site notes | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/coolant-recovery--windshield-washer-reservoirs.html |
| S221 | ford-trucks.com threads on air injection port plugs and engine weight (search excerpts only; three threads, the first is linked) | Forum | — | https://www.ford-trucks.com/forums/1154350-air-injection-ports.html |
| S222 | Ford Racing Performance Parts, "Basic Engine Dimensions" chart (300 I-6, 1965–96) | Ford publication | 1965–96 | https://www-performanceparts.app.ford.com/download/pdfs/EngineDimensions.pdf |
| S223 | Phoenix Friction FW107 flywheel listing (replacement for Ford E0TZ-6375-A) | Parts maker catalog | — | https://www.phoenixfriction.com/p-30013-fw107-flywheel-ford-bronco-f150-f250-f350-l6-49l-300cid.aspx |
| S224 | RockAuto pages carrying the makers' data for the Fel-Pro 1024 head gasket and the Motorcraft SP420 spark plug | Retailer | — | https://www.rockauto.com/en/moreinfo.php?pk=119607 |
| S225 | EJC Performance Shops guidebook, Ford 4.9 OHV valve table | Specialist catalog | 1985–96 | https://s3-us-west-2.amazonaws.com/ejc-guidebook2/FORD/4_9_OHV.HTML |
| S226 | Retailer listings and ford-trucks.com threads on pushrod length, block length, timing gear teeth, flywheel bolts, spark plug and oil filter threads (search excerpts only; the pushrod listing is linked) | Forum | — | https://www.jegs.com/i/comp-cams-249-7866-12-high-energy-pushrod-set-ford-240-300ci-1965-84 |
| S227 | Bronco Graveyard listing of an aftermarket 240/300 valve cover | Retailer | 1965–87 | https://shop.broncograveyard.com/240_300-Chrome-Valve-Cover/productinfo/20780 |
| S228 | 1985 Ford Truck Shop Manual, section 21-11, 4.9L (300 CID) six-cylinder engine, 38 pages (read on the Bullnose reference site) | Ford shop manual | 1985 | https://www.garysgaragemahal.com/300-six1.html |
| S229 | 1986 Ford Light Truck Facts Book, gasoline engine specification sheets for the 4.9L six, 3 pages (read on the Bullnose reference site) | Ford dealer book | 1986 | https://www.garysgaragemahal.com/300-six1.html |
| S230 | Ford Master Parts Catalog illustration P-18483, Thermactor, 1984–86 4.9L under 8500 GVW | Ford parts catalog | 1984–86 | https://www.garysgaragemahal.com/thermactor-systems.html |
| S231 | Underhood emission decal of another 1986 4.9L truck (owner's photo, code E6AE-9C485-ABU) | Ford decal | 1986 | https://www.garysgaragemahal.com/300-six.html |
| S301 | Ford Truck Shop Manual, section 24-06, Model YFA 1-V carburetor | Ford shop manual | about 1985–86 | https://www.garysgaragemahal.com/carter-yfa-1bbl.html |
| S302 | Walker Products catalog, Carter YF and YFA exploded views | Parts maker catalog | 1967–86 | https://www.garysgaragemahal.com/carter-yfa-1bbl.html |
| S303 | Mike's Carburetor Parts instruction sheet 50-809, Carter YFA | Rebuild kit instructions | 1981–86 | https://www.garysgaragemahal.com/carter-yfa-1bbl.html |
| S304 | Rebuilder's notes on the YFA (Bill Vose) | Enthusiast notes, forum grade | — | https://www.garysgaragemahal.com/carter-yfa-1bbl.html |
| S305 | Bullnose reference site, chokes (quotes the 1981 Ford shop manual) | Specialist site | 1980–86 | https://www.garysgaragemahal.com/chokes.html |
| S306 | Ford Master Parts Catalog, section 93B calibration parts lists | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/calibration-info--part-s.html |
| S307 | Ford Master Parts Catalog, carburetor and EGR gaskets and spacer, 300 six | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/gasket-carbegr-to-intake-9447.html |
| S308 | Ford Master Parts Catalog, air cleaners, 300 six | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/air-cleaners.html |
| S309 | Ford Master Parts Catalog, fuel tanks | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/fuel-tanks.html |
| S310 | Ford Master Parts Catalog, fuel tank selector valves | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/fuel-tank-selector-valve.html |
| S311 | Ford Master Parts Catalog, fuel tank selector switch | Ford parts catalog | 1980 on | https://www.garysgaragemahal.com/fuel-tank-selector-switch.html |
| S312 | Ford Master Parts Catalog, fuel senders and pumps | Ford parts catalog | 1980–87 | https://www.garysgaragemahal.com/fuel-senders--pumps.html |
| S313 | Ford Master Parts Catalog, fuel tank shields and skid plates | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/fuel-tank-shields.html |
| S314 | Ford Master Parts Catalog, fuel system illustrations, 1985 on | Ford parts catalog | 1985 on | https://www.garysgaragemahal.com/1985-on-f-series.html |
| S315 | Ford Master Parts Catalog, fuel system illustrations, 1980–84 | Ford parts catalog | 1980–84 | https://www.garysgaragemahal.com/1980-84-f-series--bronco.html |
| S316 | Ford Master Parts Catalog, fuel filler pipes | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/fuel-filler-pipes1.html |
| S317 | Ford Master Parts Catalog, fuel filler doors | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/fuel-filler-doors.html |
| S318 | Bullnose reference site, fuel and air systems overview | Specialist site | 1980–86 | https://www.garysgaragemahal.com/fuel--air-systems.html |
| S319 | workshop-manuals.com service data, 1983 F 150 4WD L6-300 | Service database | 1983 | https://workshop-manuals.com/ford/f_150_4wd_pickup/l6-300_4.9l/ |
| S320 | fordsix.com thread on converting to a Carter YF | Forum | — | https://fordsix.com/threads/converting-to-a-carter-yf-and-throttle-cable.72607/latest |
| S321 | Ford Six Performance, 1-V carburetors | Specialist site | — | https://fordsixperformanceforum.github.io/Carbs1V.html |
| S322 | Bullnose reference site, fuel vapor valve | Specialist site | — | https://www.garysgaragemahal.com/fuel-vapor-valve.html |
| S323 | Bullnose reference site, fuel system wiring notes | Specialist site | — | https://www.garysgaragemahal.com/fuel-system-wiring.html |
| S324 | Forum and retailer pages on carburetor studs, selector valves and tanks (search excerpts only) | Forum | — | https://www.f150forum.com/f13/1983-f150-rear-fuel-tank-removal-321343/ |
| S401 | 1986 Ford Electrical and Vacuum Troubleshooting Manual, start and ignition | Ford wiring manual | 1986 | https://www.garysgaragemahal.com/start--ignition.html |
| S402 | 1986 Ford Electrical and Vacuum Troubleshooting Manual, charge and power distribution | Ford wiring manual | 1986 | https://www.garysgaragemahal.com/charge--power-distribution---gasoline-engines.html |
| S403 | 1986 Ford Electrical and Vacuum Troubleshooting Manual, fuel tank selector and gauges | Ford wiring manual | 1986 | https://www.garysgaragemahal.com/fuel-tank-selector--gauges1.html |
| S404 | 1986 Ford Electrical and Vacuum Troubleshooting Manual, grounds | Ford wiring manual | 1986 | https://www.garysgaragemahal.com/grounds1.html |
| S405 | 1986 Ford Electrical and Vacuum Troubleshooting Manual, fuse panel | Ford wiring manual | 1986 | https://www.garysgaragemahal.com/fuse-panel--circuit-protection.html |
| S406 | 1986 Ford Electrical and Vacuum Troubleshooting Manual, introduction (colour codes) | Ford wiring manual | 1986 | https://www.garysgaragemahal.com/introduction--general-information.html |
| S407 | 1981 Ford Electrical and Vacuum Troubleshooting Manual, start, ignition and carburetor circuits | Ford wiring manual | 1981 | https://www.garysgaragemahal.com/start-ignition--carb-circuits.html |
| S408 | 1981 Ford Electrical and Vacuum Troubleshooting Manual, how to use this manual | Ford wiring manual | 1981 | https://www.garysgaragemahal.com/how-to-use-this-manual.html |
| S409 | 1981 Ford Electrical and Vacuum Troubleshooting Manual, grounds | Ford wiring manual | 1981 | https://www.garysgaragemahal.com/grounds.html |
| S410 | 1981 Ford Electrical and Vacuum Troubleshooting Manual, charge and power distribution | Ford wiring manual | 1981 | https://www.garysgaragemahal.com/charge--power-distribution.html |
| S411 | 1980 Ford Electrical and Vacuum Troubleshooting Manual, starting and ignition | Ford wiring manual | 1980 | https://www.garysgaragemahal.com/startingignition-systems.html |
| S412 | 1985 Ford Electrical and Vacuum Troubleshooting Manual, charge and power distribution | Ford wiring manual | 1985 | https://www.garysgaragemahal.com/charge--power-distribution-gas.html |
| S413 | Ford Master Parts Catalog, ignition: module, coil, distributor, cap, rotor, wiring illustration | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/ignition.html |
| S414 | Ford Master Parts Catalog, alternators and regulators, with site notes; also the site's summary page for Ford bulletin 96-21-4 (the bulletin itself was not read) | Ford parts catalog | 1980–86 on | https://www.garysgaragemahal.com/alternators.html |
| S415 | Ford Master Parts Catalog, battery cables, battery-to-ground cables and routing illustration (two pages of the site) | Ford parts catalog | 1980–86 on | https://www.garysgaragemahal.com/battery-cables.html |
| S416 | Ford Master Parts Catalog, ground wires, with the site's summary of factory grounds and its engine-to-firewall ground page | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/ground-wires.html |
| S417 | Factory connector face views, with site notes (two pages of the site) | Ford wiring manual | Drawing year not stated | https://www.garysgaragemahal.com/electrical-connectors.html |
| S418 | Ford Master Parts Catalog, distributors | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/distributors.html |
| S419 | workshop-manuals.com service data, 1983 Bronco L6-300 | Service database | 1983 | https://workshop-manuals.com/ford/bronco/l6-300_4.9l_vin_y_1-bbl/ |
| S420 | The Ranger Station, "Wiring The Duraspark II" | Specialist article, cites no sources | — | https://www.therangerstation.com/tech/duraspark-ii-ignition-basics/ |
| S421 | Bob's Garage Library, Duraspark notes | Specialist site | — | http://bzerob.com/library/ford/ford-DS2morenotes.html |
| S422 | ford-trucks.com, "Duraspark II Conversion - How To" (1984 F-150 300 six) | Forum | 1984–86 | https://www.ford-trucks.com/forums/1012000-duraspark-ii-conversion-how-to.html |
| S423 | ford-trucks.com, "86 F150 and 3G alternator wiring" | Forum | 1986 | https://www.ford-trucks.com/forums/989548-86-f150-and-3g-alternator-wiring.html |
| S424 | ford-trucks.com, "Identify this plug", page 2 | Forum | 1980–86 | https://www.ford-trucks.com/forums/1321084-idendify-this-plug-actually-this-socket-2.html |
| S425 | f150hub.com, Ford 300 cid (4.9L) I-6 specifications | Specialist site | 1965–96 | https://www.f150hub.com/specs/ford-300.html |
| S426 | 1986 Ford Electrical and Vacuum Troubleshooting Manual, electronic engine control pages for the 4.9L (pages 43, 56, 57 and 63 to 65) | Ford wiring manual | 1986 | https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/1974700_orig.jpg |
| S501 | BorgWarner Automotive, 13-45 Transfer Case service manual, form 1337-3/89 | Maker manual | all 13-45 | https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/1345_transfer_case.pdf |
| S502 | Ford Truck Shop Manual, section 16-25, New Process 435 four-speed transmission | Ford shop manual | 1980–87, undated print | https://www.garysgaragemahal.com/np435.html |
| S503 | Ford Truck Shop Manual, section 16-02, clutch ("applies to all models") | Ford shop manual | Undated print, hydraulic clutch era | https://www.garysgaragemahal.com/clutches-and-linkage.html |
| S504 | Ford Truck Shop Manual, section 16-04, hydraulic clutch system | Ford shop manual | Undated print | https://www.garysgaragemahal.com/clutches-and-linkage.html |
| S505 | Ford Master Parts Catalog, clutch disc, pressure plate and housing illustration | Ford parts catalog | 1980–87 | https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/editor/300-six-windsor.jpg |
| S506 | Ford Master Parts Catalog, clutch and brake pedals, hydraulic | Ford parts catalog | 1983–86 | https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/hydraulic-linkage-a_1.jpg |
| S507 | Ford Master Parts Catalog, clutch disc, pressure plate and housing application tables | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/bell-housings.html |
| S508 | Ford Truck Shop Manual, part 15-60, driveshaft with single snap ring universal joints | Ford shop manual | undated print | https://www.garysgaragemahal.com/drive-shafts.html |
| S509 | Ford Truck Shop Manual, part 15-66, driveshaft with double Cardan joint (Bronco only; not used) | Ford shop manual | undated print | https://www.garysgaragemahal.com/drive-shafts.html |
| S510 | Ford Master Parts Catalog, driveshaft application chart and joint codes | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/drive-shafts.html |
| S511 | Ford 1984 Light Truck Data Book, clutch, driveline and transmission pages | Ford dealer book | 1984 | https://www.garysgaragemahal.com/clutch-driveline-transmission.html |
| S512 | Ford 1986 Light Truck Facts book, drivetrain pages | Ford dealer book | 1986 | https://www.garysgaragemahal.com/transmission--transfer-case-ratios.html |
| S513 | Ford Master Parts Catalog, transfer case application chart | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/transfer-cases.html |
| S514 | Ford Master Parts Catalog, engine rear supports, crossmember and gussets | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/crossmembers.html |
| S515 | Ford Master Parts Catalog, transfer case gearshift mechanism, supports and skid plate | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/skid-plates.html |
| S516 | Ford Master Parts Catalog, section 70.3, New Process 4-speed parts lists and application chart | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/manual-transmissions.html |
| S517 | Novak Conversions, NP435 knowledge page | Specialist site | — | https://www.novak-adapt.com/knowledge/transmissions/manual/np435/ |
| S518 | f150hub.com, NP435 specifications | Specialist site | — | https://www.f150hub.com/trans/np435.html |
| S519 | workshop-manuals.com service data, 1983 Bronco flywheel specification | Service database | 1983 | https://workshop-manuals.com/ford/bronco/l6-300_4.9l_vin_y_1-bbl/transmission_and_drivetrain/flywheel/component_information/specifications/ |
| S520 | Forum threads on 300 six torque values and the 1345 (search excerpts only) | Forum | — | https://www.ford-trucks.com/forums/148499-torque-specifications-for-a-300-ci-six.html |
| S521 | Ford Master Parts Catalog, midship fuel tank illustration | Ford parts catalog | 1985 on | https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/published/9b007-illustration.jpg |
| S522 | Advance Adapters tech vault, New Process 435 page (case length, clutch housing depth, front bolt pattern, retainer index diameter, input shaft) | Specialist site | — | https://advanceadapters.com/2-new-process-435 |
| S523 | Allstate Gear, NP435 reverse idler gear AWT291-10C | Parts seller | — | https://allstategear.com/NP435-Idler-Gear-p/awt291-10c.htm |
| S524 | Dana/Spicer data for 1330 joints and their U-bolt kits, as printed by RockAuto and Denny's Driveshaft | Parts maker data on seller pages | — | https://www.dennysdriveshaft.com/c132_1330_series_u_joint_3.625_x_3.625_1.062_1.125_outside_snap_r.html |
| S525 | Search summaries only, the pages themselves refused the connection: a Torque King listing for the 1-1/4 in transfer case chain, a Morse chain catalog line, and a listing for release bearing 614014 | Search excerpts | — | https://torqueking.com/product/50182/qu50182-np208f-bw1345-bw1356-1-1-4-transfer-case-drive-chain |
| S526 | Advance Adapters tech vault, Ford New Process 205/208 page (six-bolt transfer case mounting, 31-spline input) | Specialist site | — | https://advanceadapters.com/4-ford-new-process-205208- |
| S527 | f150hub.com, BorgWarner 1345 page | Specialist site | — | https://www.f150hub.com/drivetrain/bw1345.html |
| S528 | Blue Oval Trucks, transfer case identification | Specialist site | — | https://www.blueovaltrucks.com/?p=576 |
| S529 | Advance Adapters instruction sheet for kit 50-6102 (Ford NP435 front and rear bolt patterns, power take-off opening side) | Specialist instruction sheet | — | https://www.manualsdir.com/manuals/550724/advance-adapters-50-6102.html |
| S530 | Bronco Graveyard listing, LuK 07-016 10 in clutch kit for 1984–86 4.9L | Parts seller | 1984–86 | https://shop.broncograveyard.com/mobile/1984-86-49L-10-LUK-clutch-kit/productinfo/31224/ |
| S601 | Ford 1985 Truck Shop Manual, part 15-34, front drive axle | Ford shop manual | 1985 | https://www.garysgaragemahal.com/axles--differentials.html |
| S602 | 1987 Ford Bronco, Econoline, F-Series body, chassis and electrical shop manual | Ford shop manual | 1987 | https://archive.org/details/ford1987broncoeconolinelighttrucke150e250e350f150f250f350bodychassiselectricalsh |
| S603 | Chilton's Ford Pick-Ups and Bronco 1976–86 Repair Manual (page-image copy) | Aftermarket manual | 1976–86 | https://archive.org/details/chiltons-ford-pick-ups-and-bronco-1976-86-repair-manual-chilton-book-company |
| S605 | workshop-manuals.com service data, 1986 F 150 4WD V8-302 (chassis pages) | Service database | Filed as 1986; text spans 1980–87 and later | https://workshop-manuals.com/ford/f_150_4wd_pickup/v8-302_5.0l/ |
| S606 | workshop-manuals.com service data, 1983 Bronco wheel bearing adjustment | Service database | 1980–85 | https://workshop-manuals.com/ford/bronco/l6-300_4.9l_vin_y_1-bbl/maintenance/wheels_and_tires/wheel_bearing/component_information/adjustments/ |
| S607 | Ford Master Parts Catalog, front suspension and steering linkage, 4WD | Ford parts catalog | 1980 on | https://www.garysgaragemahal.com/front-suspension.html |
| S608 | Ford Master Parts Catalog, section 30, front driving axle cross-reference | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/axles--differentials.html |
| S609 | Bullnose reference site, axles and differentials notes | Specialist site | 1980–86 | https://www.garysgaragemahal.com/axles--differentials.html |
| S620 | Ford Master Parts Catalog, section 30.3, front driving axle, Dana model 44: parts lists 30.3BN–BZ and 30.3CA–CM (final issue, March 1994). The cross-reference guide puts every 1986 F-150 4x4 axle read in these lists, and every list prints the same quantities for the items used here. | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/axles--differentials.html |
| S610 | Blue Oval Trucks, "Dana 44 & Dana 44HD TTB Front Axles" (no sources cited) | Specialist site | 1980–96 | https://www.blueovaltrucks.com/?p=5966 |
| S611 | The Ranger Station, "Ford Dana 44 TTB" | Specialist site | 1980–96 | https://www.therangerstation.com/?p=1409 |
| S612 | Bronco Graveyard product pages carrying Spicer and Raybestos data: 5-760X universal joint, TTB spindle stud, 1980–86 hub and rotor, TTB open carrier | Parts retailer, makers' data | 1980–96 | https://shop.broncograveyard.com/D44-Spicer-Axle-Shaft-U-Joint-5-760X/productinfo/22056 |
| S613 | The Ranger Station, Dana 44 TTB conversion questions (axle width) | Specialist site | — | https://www.therangerstation.com/tech/ford-ranger-dana-44-ttb-conversion-faqs/ |
| S614 | Ford Truck Shop Manual, section 14-22, front suspension, 4-wheel drive, and section 14-01, general suspension service, read in the hosting site's viewer | Ford shop manual | year not printed, 1985–86 era | https://www.garysgaragemahal.com/front-suspension.html |
| S615 | Ford Truck Shop Manual, section 12-24, sliding caliper disc brakes, and part 11-12, front hubs and bearings, 4x4 (early printings, key-retained caliper) | Ford shop manual | year not printed, 1983 or earlier | https://www.garysgaragemahal.com/brakes1.html |
| S701 | Ford Truck Shop Manual, section 15-08, integral carrier axle, 8.8 inch ring gear (one page footed "REV: AUG. 85") | Ford shop manual | 1985–86 printing; the hosting collection covers 1980–86 | https://www.garysgaragemahal.com/rear-axles--differentials.html |
| S702 | Ford Truck Shop Manual, section 15-41, Traction-Lok differential, 8.8 inch (torque and capacity tables) | Ford shop manual | undated print | https://www.garysgaragemahal.com/rear-axles--differentials.html |
| S703 | Ford Master Parts Catalog, rear axle application chart, parts list 236 and axle shafts | Ford parts catalog | 1983–86 | https://www.garysgaragemahal.com/rear-axles--differentials.html |
| S704 | Ford Truck Shop Manual, section 15-01, general driving axle service | Ford shop manual | undated print | https://www.garysgaragemahal.com/rear-axles--differentials.html |
| S705 | 1985 Ford Light Truck Owner's Guide, lubrication specifications | Ford owner's guide | 1985 | https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/1985_lubrication_specifications.pdf |
| S706 | Ford Master Parts Catalog, rear brake application chart and 11 × 2-1/4 Bendix parts list | Ford parts catalog | 1980 on | https://www.garysgaragemahal.com/brakes1.html |
| S707 | Ford Master Parts Catalog, rear suspension, 4WD, and auxiliary springs | Ford parts catalog | 1980 on | https://www.garysgaragemahal.com/auxiliary-springs.html |
| S708 | Ford Master Parts Catalog, wheel application chart | Ford parts catalog | 1986 | https://www.garysgaragemahal.com/wheels--tires.html |
| S709 | Ford Master Parts Catalog, rear axle vent | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/rear-axle-vents.html |
| S710 | Ford axle ratio code chart, as reproduced on the hosting site | Ford parts catalog | 1980–87 | https://www.garysgaragemahal.com/axle-ratios.html |
| S714 | AA1Car, Kelsey-Hayes rear anti-lock brakes (introduction date only) | Specialist site | — | https://www.aa1car.com/library/abs_kelseyhayes_rwal.htm |
| S715 | Mavis tire fitment page, 1986 F-150 4x4 | Retailer | 1986 | https://www.mavis.com/vehicle/ford/f-150/1986/4x4/ |
| S717 | RockAuto catalogue, 1986 Ford F-150 4.9L: part makers' published data for the replacement parts listed for this truck (Dana/Spicer, Raybestos, Bendix, DuraGo, Monroe, KYB, Moog, Dorman, SKF, National, Schaeffler, Husky, Dayton, USA Standard Gear, Motive Gear, Cardone). The catalogue lists 4x2 and 4x4 together; each figure used here comes from a line marked for the 4WD, Dana 44 or 8.8 inch application. Read through a text extraction tool, not checked in a browser. | Parts catalogue, makers' data | 1986 application | https://www.rockauto.com/en/catalog/ford,1986,f-150,4.9l+300cid+l6,1121656 |
| S718 | Timken engineering catalogue, tapered roller bearings, single row, inch series: LM603049/LM603012, LM603049/LM603011, LM501349/LM501310, M88048/M88010, M802048/M802011, HM88649/HM88610. The bearing dimensions are the maker's; which bearing goes where comes from the source cited beside it. | Maker catalogue | current | https://cad.timken.com/ |
| S719 | General Spring and TruckSpring listings for 1980–96 F-150 4x4 rear leaf springs (43-689, 43-707, 43-713, 43-723, 43-965), with Husky's data for 43-689 | Parts maker listings | 1980–96 | https://www.generalspringkc.com/Leaf_Springs_Ford_F150_1980_1996_s/1865.htm |
| S720 | The Ranger Station, Ford 8.8 axle page (tables are for the Ranger and Explorer; F-150 and Bronco named in the text) | Specialist site | — | https://www.therangerstation.com/tech_library/Ford-8_8-axle.shtml |
| S721 | Ford Truck Shop Manual, part 12-02, drum brakes, single cylinder, dual piston (an earlier printing, headed for the F-100 to F-350 4x2 and F-150 to F-350 4x4) | Ford shop manual | undated; 1983 or earlier | https://www.garysgaragemahal.com/brakes1.html |
| S722 | Ford Master Parts Catalog, section 53, rear springs: application chart, spring code charts (1986 F150/350) and size chart (final issue, March 1994) | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/rear-springs.html |
| S723 | Ford Truck Shop Manual, section 14-31, rear suspension, leaf springs, Fig. 4 "Rear Spring Installation, F-150 to F-350 (4x4), Bronco" | Ford shop manual | 1985 per the hosting site | https://www.garysgaragemahal.com/rear-springs.html |
| S801 | Ford 1982 Light Truck Facts book, general specifications | Ford dealer book | 1982 | https://www.garysgaragemahal.com/dimensions-and-weights.html |
| S802 | 1986 Ford F-Series Pickup sales brochure | Ford brochure | 1986 | https://www.garysgaragemahal.com/1986-f-series-pickups.html |
| S803 | 1985 Ford Truck Shop Manual, section 47-30, body: grille, fenders, bumpers, body mounts | Ford shop manual | 1985 | https://www.garysgaragemahal.com/body-shell-exterior-trim-frame--underbody.html |
| S804 | 1985 Ford Truck Shop Manual, section 44-21, hood and hinges | Ford shop manual | 1985 | https://www.garysgaragemahal.com/hood--hinges.html |
| S805 | Ford Truck Shop Manual, section 12-30, brake pedal, master cylinder and valves | Ford shop manual | 1984–86, undated print | https://www.garysgaragemahal.com/brakes1.html |
| S806 | Ford Truck Shop Manual, section 12-50, Bendix single-diaphragm vacuum booster | Ford shop manual | 1984–86, undated print | https://www.garysgaragemahal.com/brakes1.html |
| S807 | 1985 Ford Truck Shop Manual, section 13-41, Ford integral power steering gear | Ford shop manual | 1985 | https://www.garysgaragemahal.com/power-steering.html |
| S808 | Ford Truck Shop Manual, section 13-06, steering column | Ford shop manual | undated print | https://www.garysgaragemahal.com/steering-columns--steering-wheels.html |
| S809 | 1985 Ford Truck Shop Manual, section 44-86, tailgate | Ford shop manual | 1985 | https://www.garysgaragemahal.com/tailgate.html |
| S810 | 1985 Ford Truck Shop Manual, section 44-06, doors and hinges | Ford shop manual | 1985 | https://www.garysgaragemahal.com/door-hinges-checks--weatherstrips.html |
| S811 | Ford Master Parts Catalog, exterior paint table | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/exterior-paint-codes.html |
| S812 | Ford Master Parts Catalog, 1986 soft trim codes, with site annotations | Ford parts catalog | 1986 | https://www.garysgaragemahal.com/interior-paint.html |
| S813 | Ford Master Parts Catalog, frame and crossmembers illustration | Ford parts catalog | 1980 on | https://www.garysgaragemahal.com/crossmembers.html |
| S814 | Ford Master Parts Catalog, skid plates: transfer case supports (1980–86) and midship tank (1985 on, long wheelbases) | Ford parts catalog | 1980 on | https://www.garysgaragemahal.com/skid-plates.html |
| S815 | Ford Master Parts Catalog, pickup box to frame installation, with retailer and site notes on body mounts | Ford parts catalog, mixed with retailer and site notes | 1980 on | https://www.garysgaragemahal.com/body-mounts.html |
| S816 | Ford Master Parts Catalog, bench seat track | Ford parts catalog | 1980 on | https://www.garysgaragemahal.com/seats--seat-tracks.html |
| S817 | Ford Master Parts Catalog, pickup box parts | Ford parts catalog | 1980 on | https://www.garysgaragemahal.com/beds-tailgates-and-components.html |
| S818 | Ford 1984 Light Truck Data Book, frames, suspension and steering | Ford dealer book | 1984 | https://www.garysgaragemahal.com/frames---suspension---steering.html |
| S819 | PaintScratch listing, Dark Spruce Green Metallic 4J/5731 | Retailer | 1986 | https://www.paintscratch.com/touch_up_paint/Ford/1986-Ford-Truck-Dark-Spruce-Green-Metallic-Clearcoat-4J-5731.html |
| S820 | ford-trucks.com threads on pickup box bolts (search excerpts only) | Forum | 1980–86 | https://www.ford-trucks.com/forums/1584536-bed-mounts-bolts.html |
| S821 | RockAuto catalogue for the 1986 F-150 4.9L, carrying the makers' data for replacement tanks, straps, radiator, fan clutch, booster, master cylinder, steering gear, Pitman arm, muffler, tail pipe and headlamp | Retailer | 1986 | https://www.rockauto.com/en/catalog/ford,1986,f-150,4.9l+300cid+l6,1121656 |
| S822 | etrailer.com staff answers on frame width for hitch fitting | Retailer | 1986 | https://www.etrailer.com/question-120124.html |
| S823 | Gas Tank Depot and AutoKrafters listings of the replacement midship tank | Retailer | 1985–86 | https://www.gastankdepot.com/if14b-gas-tank-ford-pickup-f-series-1985-1986-16-gallon.html |
| S824 | batteryskills.com table of BCI battery group sizes (not the Battery Council's own chart) | Reference site | — | https://batteryskills.com/bci-battery-group-sizes-for-passenger-and-light-commercial-vehicles-12-volts/ |
| S825 | Ford Master Parts Catalog illustration P-19097, engine rear support and crossmember, 4WD (on the Bullnose reference site's crossmembers page) | Ford parts catalog | 1985–86 | https://www.garysgaragemahal.com/crossmembers.html |
| S826 | Bullnose reference site, the site owner's measurements of the frame at the engine supports | Specialist site | — | https://www.garysgaragemahal.com/engine-perches.html |
| S827 | Search summaries for the H6054 sealed-beam lamp size (a lamp maker's sheet and retail listings; pages not opened) | Search summaries | — | https://www.grote.com/ |
| S828 | Ford Truck Shop Manual 1985, Section 27-04 Radiators, read in the viewer on the Bullnose reference site's radiators page | Ford service manual | 1985 | https://www.garysgaragemahal.com/radiators.html |
| S829 | Ford Master Parts Catalog illustration P-18793, cooling system and related parts, 1985/ F-U150/350 300 six | Ford parts catalog | 1985–86 | https://www.garysgaragemahal.com/cooling-system-illustrations.html |
| S830 | Ford Master Parts Catalog list 16138 (radiator supports) and a member's write-up with photos on the 1985-on radiator mounting | Ford parts catalog and specialist site | 1985–86 | https://www.garysgaragemahal.com/radiator-support.html |
| S831 | Ford Master Parts Catalog list 17618 and illustration P-15471, coolant recovery and washer reservoir | Ford parts catalog | 1980–86 | https://www.garysgaragemahal.com/coolant-recovery--windshield-washer-reservoirs.html |
| S832 | Ford Master Parts Catalog illustration P-15421 (heater hoses) and a Ford shop manual figure of the 300 six's heater hoses | Ford parts catalog and service manual | 1980–86 | https://www.garysgaragemahal.com/heater-hoses.html |
| S833 | Ford Master Parts Catalog Section 46.1 illustration P-15899 (driveshaft types and where length A is measured) and Section 46.2 application chart | Ford parts catalog | 1980–89 | https://www.garysgaragemahal.com/drive-shafts.html |
| S835 | ford-trucks.com threads 1415103 (an owner's 1986 4.9 manual idle) and 430700 (1985 specifications quoted from Chilton); search excerpts only, the pages refused the reader | Forum | 1985–86 | https://www.ford-trucks.com/forums/1415103-quick-idle-question.html |
| S836 | Ford Mustang workshop manual, section 03-06, starting system: normal cranking speed for the 4 in starter | Ford service manual | 1993 | https://www.fordservicecontent.dealerconnection.com/pubs/content/~WSPB/~MUS~LEN/19/SPB36013.HTM |
| S837 | Tire Size Calculator's pages for the Michelin LTX A/T2 (720 revolutions a mile) and Goodyear Wrangler TrailRunner AT (723) in P235/75R15, from the makers' data | Tire data site | — | https://tiresize.com/tires/Michelin/LTX-AT-235-75R15.htm |
| S901 | Fastenal, Torque-Tension Relationship for A307A, Grade 5, 8 and 9 Bolts (rev. 3-6-09) | Fastener maker chart | — | https://crafter.fastenal.com/static-assets/pdfs/Torque-Tension_Chart_for_A307_Gr5_Gr8_Gr9.pdf |
