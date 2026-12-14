# R6 - Dana 44 TTB (44-IFS) front end: hubs, knuckles, differential, suspension, steering, front brakes

Vehicle: 1986 Ford F-150 4x4, regular cab, 6.75-ft Styleside (116.8-in wheelbase), base trim. Front axle Dana 44-IFS (Twin Traction Beam) with coil springs, radius arms, manual locking hubs, front disc brakes, power steering, 5-lug wheels.

Compiled 2026-12-08. Research only; nothing here was measured on the truck.

## Read this first: what "verified" means in this file

- **No page of the 1986 Ford shop manual itself was obtained.** The factory text I could read is the 1985 Ford Truck Shop Manual Part 15-34 (front drive axle) [S1] and the 1987 Ford Bronco/Econoline/F-Series shop manual [S2]. 1986 sits between them. Chilton 1976-86 [S3] has explicit "1986" rows and is the only source here that prints 1986-specific values.
- Where the 1985 factory text, the 1987 factory text and Chilton's 1986 row all agree, the value is as solid as this research can make it. Where they disagree, both are recorded and the disagreement is listed in section 4. Nothing was picked silently.
- **Thread sizes and wrench sizes were almost never printed in the sources.** They are marked NOT FOUND. Ford part numbers are given instead so sizes can be looked up or measured.
- **Fastener counts** are only given where a source states or draws them. "Drawn" means counted from a factory illustration, which is weaker than a stated count.
- Two 1986-relevant design splits matter for the simulator:
  1. **Wheel-bearing nut**: one-piece self-locking adjusting nut on manual-hub Dana 44-IFS trucks "built after June 30, 1985" [S6]; earlier trucks (and automatic-hub trucks) use inner nut / lockwasher / outer locknut. The 1985 factory figure [S1] still draws the three-piece stack.
  2. **Front caliper retention**: two driven caliper pins on 1984-86 light-duty calipers [S3 text, S5, S2]; the earlier key + spring + retaining screw design ends with 1983 per Chilton's procedure headings.
- The Ford parts catalogue [S8] splits the 1986 F-150 4x4 front axle into three production periods (before 10/85, 10/85 to 12/85, from 12/85). The truck's build date decides which parts list applies.

Confidence key used in the tables:

- **A** = Ford factory shop manual or Ford parts catalogue. Suffix shows the model year of the page actually read: A-85, A-87, A-cat.
- **B** = Chilton, Haynes, or specialist reference / repair database.
- **C** = single weak source, illustration count, or low-resolution read.

---

## 1. Verified specs

### 1.1 Suspension fasteners (per side unless stated)

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Axle arm pivot bolt and nut (arm to crossmember / pivot bracket) | 1 per arm, 2 total (procedure text is singular: "Remove pivot bolt securing right hand axle arm to crossmember") | NOT FOUND. Ford callouts: BOLT-800775 + NUT-620484 [S1 fig]; BOLT-801079 + NUT-620604 [S2 fig]; N801079-S + N620604-S [S7] | "163-203 N·m (120-150 ft-lbs)" [S1 text and fig; S2 fig]; "120 to 150" [S4] | S2 14-22-7: "Tighten the axle pivot bolt to 162-203 N·m (120-150 ft-lbs) with the axle in a normally loaded position." | S1, S2, S4 | A (1985 and 1987 agree, Haynes agrees) |
| Right axle pivot bracket (3B178 [S7]; 3K090 in S2 fig) to crossmember | 4 per S2 text ("two forward fasteners" + "two rearward vertical nuts and bolts") | NOT FOUND. BOLT-802114, NUT-802073 [S2 fig] | "104-149 N·m (77-110 FT-LB)" [S2 fig]; text "149 N·m (110 ft lbs)"; Chilton "Axle pivot bracket-to-frame 1983: 120-150 ft. lbs.; 1984-86: 77-110 ft. lbs. (105-150 Nm)" | S2: "tighten the two forward fasteners to 149 N·m (110 ft lbs) first. Then tighten the two rearward vertical nuts and bolts in the top of the crossmember". "The two rearward vertical fasteners must be installed with bolt heads adjacent to the engine oil pan". One callout in the S2 figure prints "204-149 N·m", an obvious misprint for 104-149. | S2, S3 | A-87 / B (1986 row in Chilton) |
| Radius arm rear nut (arm through frame bracket) | 1 per arm | NOT FOUND. NUT-34992 [S1 fig], 34992-S (M-89-HF) [S7]; printed "NUT-34922" in S2 fig | S1: "109-162 N·m (80-120 FT-LBS)". S2 text: "109-163 N·m (80-120 ft-lbs)"; S2 fig: "108-163 N·m (80-100 FT-LB)"; S2 spec table: 80-120 / 109-163. S3: "Radius arm-to-bracket 1976-80: 80-120 ft. lbs.; 1981-86: 80-100 ft. lbs. (109-136 Nm)" | Stack front to rear per S2 fig: front retainer 3B186, front insulator 3B203, bracket, spacer 3B244, outer insulator 3A184, washer 379572, nut. **Conflict C3.** | S1, S2, S3 | A for 80 minimum; upper limit disputed (100 vs 120) |
| Radius arm bracket (3B183 LH / 3B095 RH) to frame | NOT FOUND (bolts and nuts; parts catalogue also lists rivets N647096-S "FROM 12-3-79 (F-150)") | NOT FOUND. BOLT-802210, NUT-800937 | "105-149 N·m (77-110 FT-LB)" [S2 fig]; "Radius arm bracket-to-frame 77-110 ft. lbs. (105-150 Nm)" [S3]; "Radius Arm Pivot Bracket to Frame, Bronco, F-150 (4x4) 77-110 / 104-149" [S2 table] | May be riveted on the truck: the parts catalogue lists rivets as well as bolts for the F-150 bracket, and the S1 figure (View Y) draws the bracket fixed to the frame without a torque callout. | S2, S3, S7 | A-87 / B |
| Radius arm to axle arm, upper stud (stud-type bolt; passes up through lower spring seat) | 1 | NOT FOUND. STUD-388764 [S1, S7]; STUD-390678 [S2] | S1: "245-325 N·m (180-240 FT-LBS)". S2 14-22: "POWER TIGHTEN TO 258-311 N·m (190-230 FT-LB) HAND TIGHTEN TO 326-352 N·m (240-260 FT-LB)"; S2 spec table "Radius Arm to Axle, Upper Stud ... 240-260 / 326-352 (Hand Tighten)". S2 15-34 text still prints "245-325 N·m (180-240 ft-lbs)" | S2: "New stud and bolt are required because of the adhesive coating on the original bolts. If new fasteners are not available, thoroughly clean the old fasteners and apply Loctite No. 242". **Conflict C1.** | S1, S2, S5 | Disputed; see C1 |
| Radius arm to axle arm, lower bolt | 1 | NOT FOUND. BOLT-304770 [S1]; N606084-S + nut N800077-S [S7]; BOLT-58740 [S2] | S1: "245-325 N·m (180-240 FT-LBS)" (the S1 figure also carries a "240-260 FT-LBS HAND TORQUE" note beside BOLT-304770-S100 at bracket 3B446). S2 14-22 fig: "POWER TIGHTEN TO 364-446 N·m (269-325 FT-LB) HAND TIGHTEN TO 434-461 N·m (320-340 FT-LB)"; S2 text "432-460 N·m (320-340 ft-lbs)" | S5 figure ("1981-87 shown") reads power 240-300 / hand 320-340 but that image is low resolution. "BOLT (MUST BE INSTALLED IN DIRECTION SHOWN)". **Conflict C1.** | S1, S2, S5 | Disputed; see C1 |
| Front axle radius arm bracket (3B446) to axle tube screws | 2 ("BOLTS (2) 40954") | NOT FOUND | "28-35 N·m (20-26 FT-LB)" [S2 fig]; "27-35 N·m (20-26 ft-lbs)" [S2 text] | S2: tighten after the radius arm rear nut and before the radius arm to axle stud and bolt. | S2, S5 | A-87 |
| Coil spring lower retainer nut (retainer 5A349 on the stud, inside the coil) | 1 drawn (text says "attaching nuts") | NOT FOUND. NUT-388833 | S1: "41-94 N·m (30-70 FT-LBS)". S2 14-22: "94-134 N·m (70-100 ft-lbs)". S3: "Spring lower seat-to-radius arm, F-100/150/Bronco, 1981-82: 30-70 ft. lbs.; 1983-86: 70-100 ft. lbs. (95-136 Nm)" | S2 15-34 text still prints 30-70. **Conflict C2.** | S1, S2, S3 | B for 70-100 on a 1986 (Chilton 1986 row + 1987 factory); 1985 factory axle section says 30-70 |
| Coil spring upper retainer screw (retainer 5A333 to spring-and-shock bracket) | 1 drawn (text says "screws") | NOT FOUND. SCREW-611194 [S1], N611194-S (AU-50-G) [S7], BOLT-40949 [S2] | "18-24 N·m (13-18 FT-LBS)" | Agrees across S1, S2 and S3 ("Spring retainer-to-upper seat 1980-86 Bronco/F-150: 13-18 ft. lbs.") | S1, S2, S3 | A |
| Shock absorber upper stud nut | 1 | NOT FOUND. NUT-384485 [S1]; NUT-620468 [S2] | S1 fig: "21-33 N·m (15-25 FT-LBS)". S2 fig: "39-47 N·m (25-35 FT-LB)"; S2 quad-shock text "34-47 N·m (25-35 ft-lbs)"; S2 table "25-35 / 34-37". S3: "Shock absorber upper end, 1978-82 All: 15-25; 1983-85 All: 25-35; 1986 Bronco/F-150/250: 25-35 ft. lbs. (34-48 Nm)" | Stack per S2 fig: nut, washer 802084, insulator 18198, bracket. **Conflict C4.** | S1, S2, S3 | B for 25-35 on a 1986; 1985 factory figure says 15-25 |
| Shock absorber lower bolt and nut (shock to bracket 18126) | 1 | NOT FOUND. BOLT-605801 + NUT-620483 [S1]; BOLT-605704 + NUT-620469 [S2] | S1: "66-88 N·m (48-65 FT-LBS)". S2 fig and table: "54-81 N·m (40-60 FT-LB)"; S2 spring-installation text: "66-88 N·m (48-65 ft-lbs)". S3: "Shock absorber lower end, F-100/150/Bronco: 40-60 ft. lbs. (54-82 Nm)" | S2: install "with the bolt head towards the tire". **Conflict C4.** | S1, S2, S3 | Disputed; see C4 |
| Shock lower bracket (18126) to radius arm | NOT FOUND | NOT FOUND. NUT-620482 [S1]; NUT-620468 [S2] | "37-50 N·m (27-37 FT-LBS)" | Agrees S1 and S2 | S1, S2 | A |
| Jounce bumper (3020) to upper spring seat | 1 drawn | NOT FOUND. SCREW-800777 [S1]; N803500-S [S7] | S1 fig: "25-29 N·m (18-22 FT-LBS)". S2 table: "Front Jounce Bumper to Upper Spring Seat, Bronco, F-150 (4x4): 13-18 / 18-24" | **Conflict C5.** | S1, S2 | Disputed |
| Spring-and-shock bracket / upper spring seat (5B315 LH, 5A318 RH; 5A306 in S7) to frame | NOT FOUND | NOT FOUND. N801176-S bolts + N800077-S nuts [S7] | NOT FOUND | | S7 | - |
| Stabilizer bar, only if fitted (see section 2) | Regular cab bracket to No. 1A crossmember: "six carriage bolt nuts" | NOT FOUND | S2 (1987): retainer nuts "37-50 N·m (27-37 ft-lbs)"; link nuts "71-100 N·m (52-74 ft-lb)"; crossmember bracket nuts "37-50 N·m (27-37 ft-lbs)" | 1987 text only. No 1986-specific 4x4 stabilizer torques found. | S2 | A-87 |

### 1.2 Steering knuckle, ball joints, spindle

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Upper ball joint nut (castellated, 3A049) + cotter pin 72035-S | 1 per side | NOT FOUND | "Tighten top nut to 136 N·m (100 ft-lbs), then advance nut until castellation aligns with cotter pin hole. Install cotter pin. NOTE: Do not loosen top nut to install cotter pin." Spec table: "Top Ball Joint Nut 135 (Minimum) / 100 (Minimum)" | Tightened after the lower nut. | S1, S2, S5 | A |
| Lower ball joint nut ("the bottom nut inside the knuckle") | 1 per side | NOT FOUND | "122-149 N·m (90-110 ft-lbs)" | "Remove and discard bottom nut. Use new nut upon assembly." Sequence differs by year: S1 (1985) both finger tight, bottom to 90-110, then top. S2 (1987) bottom to "109 N·m (80 ft-lbs)", top to 100 + advance, then "Retighten bottom nut to 123-150 N·m (90-110 ft-lbs)". **Conflict C8.** | S1, S2, S5 | A for the final value |
| Lower ball joint snap ring | 1 per side "if so equipped" | - | - | Removed before pressing the joint out. | S1, S2 | A |
| Camber adjuster 3B404 (on upper ball joint stud, in axle arm) | 1 per side | - | - | "arrow pointing outboard for 'positive' camber, pointed inboard for 'negative' camber". Note orientation on removal. | S1, S2 | A |
| Steering stop screw 373912-S + jam nut 33925-S (on knuckle) | 1 + 1 per side | NOT FOUND | NOT FOUND | | S1, S2 figs | A (existence only) |
| Spindle-to-knuckle nuts (Dana 35704), on studs in the knuckle | **5 drawn** in the 1987 factory exploded view [S2 Fig. 2, E-7130-2A]; not stated in any text | NOT FOUND | S1 (1985) 15-34: "68-81 N·m (50-60 ft-lbs)" (a second place prints "61-81 N·m (50-60 ft-lbs)"). S2 (1987) 15-34: "68-81 N·m (50-60 ft-lb)". S2 (1987) 11-12: "On F-350 ... 68-81 N·m (50-60 ft-lb). On F-150-F-250 and Bronco, adjust the retaining nuts to 27-41 N·m (20-30 ft-lb)." S3: "Tighten the spindle nuts to 60 ft. lbs." S4: "Spindle to knuckle (model 44) 35 to 40" | S1 says "using new nuts". Splash shield sits between spindle flange and knuckle on the same studs. **Conflict C6 (four different values).** | S1, S2, S3, S4 | Count C; torque disputed |
| Tie rod / drag link stud nuts at the knuckle | see 1.7 | | | | | |

Non-fastener items at the knuckle (names and Ford basic numbers as printed in S1 Fig. 1 / S2 Fig. 2): steering knuckle 3130 (RH) / 3131 (LH); upper ball joint assembly 3049; lower ball joint assembly 3050; splash shield 2K004 (RH) / 2K005 (LH); spindle 3105; spindle needle bearing 3123; spindle seal (1175 in S1); spindle nuts Dana 35704.

### 1.3 Hubs and wheel bearings (manual locking hubs)

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Manual hub cap capscrews (socket / Allen head), cap assembly 1K106 to body 1K105 | 6 per hub ("the six Allen-head capscrews") | NOT FOUND (hex key size not printed) | S2 (1987): "4.0-6.0 N·m (40-60 in-lbs)". S3: 1986 text "40-60 inch lbs."; chart "Manual locking hub retainer cap, 1976-82: 30-35 inch lbs.; 1983-85: 35-55 inch lbs.; 1986: 40-60 inch lbs. (4.5-6.5 Nm)". S4: "35 to 55 in-lb". S5: "4.0-6.0 Nm (35-53 lb in)" | "Do not pack the cap assembly with grease." The S2 metric and inch figures do not convert to each other (40-60 in-lb is 4.5-6.8 N·m). **Conflict C9.** | S2, S3, S4, S5 | B for 40-60 in-lb on a 1986 (Chilton 1986 row + 1987 factory inch figure) |
| Axle shaft snap ring (retains shaft in hub body) | 1 per hub | - | - | | S2, S3 | A-87 / B |
| Lock ring 1K104 (in groove of wheel hub, retains hub body) | 1 per hub | - | - | | S2, S3 | A-87 / B |
| Wheel bearing adjusting nut, one-piece self-locking (manual-hub Dana 44-IFS built after June 30, 1985) | 1 per hub | NOT FOUND. 4-slot spanner: Ford T86T-1197-A [S2]; "PN P84-171-2" [S6] | Multi-step, see table below | "the metal stamping on the adjusting nut must face inboard (towards the spindle). Make sure the inner diameter key on the nut enters the spindle keyway" [S2]. | S2, S3, S5, S6 | Steps disputed; see C7 |
| Earlier three-piece stack: inner adjusting nut 1195, lockwasher/retainer 1198, outer locknut 1197 | 1 set per hub | NOT FOUND. Spanner T59T-1197-B | S6 (1981-85): inner nut 50 ft-lb while rotating, back off 1/8 turn, outer locknut 150 ft-lb, end play .001-.006 in. S3 chart: outer locknut "1984-85 Dana 44IFS/IFS-HD: 150 ft. lbs. (204 Nm)"; "1986 Dana 44IFS: -" | Applies only if the truck was built on or before June 30, 1985, or has had earlier spindles/nuts fitted. "The one piece locknut can only be used with new spindles" (wider keyway) [S6]. | S1 fig, S3, S6 | B |
| Wheel studs (hub bolts) | 5 per hub (5-lug wheel) | 1/2-20 [S2 1987 table] | see 1.8 | | S2 | A-87 |

Wheel bearing adjustment, one-piece nut, as printed by each source:

| Source | Model years the text covers | Seat torque | Back-off | Final torque | End play |
|---|---|---|---|---|---|
| S6 Motor text | Bronco / F-150 / F-250 4x4 "built after June 30, 1985" | "torque nut to 50-60 ft. lbs. to seat wheel bearings" | "Back off nut approximately 180 degrees" | "then torque to 15 ft. lbs." | not restated |
| S2 Ford 1987 text, Section 11-12 | 1987 | "68-81 N·m (50-60 ft-lbs) while rotating the wheel back and forth"; "After 95 N·m (70 ft-lbs.) of torque, the adjusting nut will no longer tighten. The threaded nut portion will ratchet" | "approximately 90 degrees (Fig. 2)" | "20 N·m (15 ft-lbs.)" | "0.00-0.15mm (0.00-0.006 inch)" |
| S2 Ford 1987 Fig. 2 (F4653-2B), same page | 1987 | "TIGHTEN ADJUSTING NUT TO 68-81 N·m (50-60 FT-LB)" | "BACK OFF ADJUSTING NUT 180 DEGREES" | "TIGHTEN ADJUSTING NUT TO 20 N·m (15 FT-LB)" | - |
| S3 Chilton text p. 7-29 | 1976-86 book, step not year-labelled | "50 ft. lbs., while rotating the wheel back and forth" | "approximately 60°" | "15 ft. lbs." | "0.00-0.006 in." |
| S3 Chilton chart p. 8-30 | 1986 row, Dana 44IFS/IFS-HD | "70 ft. lbs. (95 Nm)"; note: "After 70 ft. lbs. (95 Nm), the nut will no longer tighten, it will ratchet" | "Back off the nut 45 deg." | "then tighten to 15 ft. lbs. (20 Nm)" | - |
| S5 repair database (later Ford text) | filed under 1986 F-150 4WD | "95 Nm (70 lb ft)" | "approximately 45 degrees" | "20 Nm (15 lb ft)" | "0.00-0.15mm (0.00-0.006 in)" |

All six agree on a final torque of 15 ft-lb (20 N·m) and (where stated) end play of 0.00 to 0.006 in. The seat torque and back-off angle are disputed (conflict C7).

### 1.4 Axle shafts

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Right stub shaft (slip yoke and stub shaft assembly) retention: snap ring / C-clip in a groove on the inner end of the shaft, inside the differential | 1 | - | - | S2 (1987): "Rotate the slip yoke and shaft assembly so the open side of the snap ring is exposed ... Remove the snap ring from the shaft." Requires removing the carrier from the axle arm. S9 dates the change to about 1983. | S2, S3, S9 | A-87 / B |
| Right stub shaft retainer plate bolts (earlier design, 1980-82 per S9) | 3 | NOT FOUND | "install three Retainer bolts. Tighten to 40-54 N·m (30-40 ft-lbs)" | Printed in the **1985** factory text [S1], which S9's parts-list analysis says no longer matched production by 1983. **Conflict C10.** Do not model on a 1986 unless the truck is found to have it. | S1, S9 | See C10 |
| Right axle shaft boot keystone clamps (802857), boot 3A429 | 2 | - | crimped with Keystone Clamp Pliers T63P-9171-A | "remove and discard the keystone clamp"; new clamps on assembly. S5: "On 1984-87 models, remove right axle shaft boot and discard boot clamps". | S2, S3, S5 | A-87 / B |
| Front driveshaft to axle yoke U-bolt nuts | NOT FOUND | NOT FOUND | "11-20 N·m (8-15 ft-lbs)" | 1987 text, as printed. The S1/S2 exploded views call the pinion end "FLANGE ASSEMBLY-4851". Belongs to the driveshaft researcher's area; listed for completeness. | S2 | A-87 |

### 1.5 Differential (Dana 44-IFS carrier)

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Carrier to left axle arm bolts ("Differential Retaining Bolts") | NOT FOUND | NOT FOUND | "41-54 N·m (30-40 ft. lb)"; S4 "Carrier-to-housing bolts 30 to 40" | "using 2 guide pins"; "Use new bolts with encapsulated adhesive or wire brush the old bolts and apply thread-locking compound"; S2: "Tighten the bolts in a clockwise or counter-clockwise pattern". The gear-ratio tag is held by one of these bolts. | S1, S2, S3, S4 | A (torque); count NOT FOUND |
| Support arm tab bolts to side of carrier | NOT FOUND | NOT FOUND | "115-136 N·m (85-100 ft-lbs)" | In S2 (1987) text and spec table and in S3. Not in the S1 (1985) spec table. | S2, S3 | A-87 / B |
| Differential bearing cap bolts | NOT FOUND (exploded view shows a cap with bolts each side) | NOT FOUND | "108-122 N·m (80-90 ft. lb)" | Caps are marked; letters/numbers must match the carrier. | S1, S2 | A (torque) |
| Ring gear bolts (350672-S) | NOT FOUND | NOT FOUND | S1 p. 15-34-14: "61-81 N·m (50-60 ft-lbs)"; S1 p. 15-34-18 and S1 spec table: "61-81 N·m (45-60)". S2 text: "68-81 N·m (50-60 ft-lbs)"; S2 table: "61-81 / 50-60" | "using new bolts. Tighten bolts alternately and evenly". **Conflict C11.** | S1, S2 | A for 50-60 overlap; lower limit disputed |
| Drive pinion (end yoke) nut 351126-S + washer 356504-S | 1 | NOT FOUND | "271-298 N·m (200-220 ft. lb)"; S4 "200 to 220" | "Install a new pinion nut" | S1, S2, S4 | A |
| Filler plug 87747-S2 (in the left axle arm / cover face) | 1 | NOT FOUND | Factory: NOT FOUND. S4: "Lubricant fill plug 20 to 30" (ft-lbs) | No drain plug is described anywhere; the factory drains by loosening or separating the carrier from the axle arm. | S1/S2 figs, S4 | B (single source) |
| Vent fitting on differential housing, vent tube with hose clamp | 1 | "1/8 inch pipe plug" replaces it during axle removal | - | "discard hose clamps"; new clamp on installation. | S1, S2 | A |

Differential settings and fluids:

| Spec | Value as printed | Source # | Confidence |
|---|---|---|---|
| Drive pinion preload | "2.25-2.43 N·m (20-40 in-lbs)" (the metric and inch figures do not convert to each other; both S1 and S2 print it this way). S4: "Drive pinion rotation preload (used bearings) 15 to 20 in-lbs" | S1, S2, S4 | A (as printed) |
| Ring gear backlash | "0.13-0.23mm (0.005-0.009 inch)"; "No more than 0.08mm (0.003 inch) variation" | S1, S2 | A |
| Carrier spread limit | "Do not spread the carrier over 0.38mm (0.015 inch)" | S1 | A-85 |
| Sealant, carrier to axle arm | RTV D6AZ-19562-A or -B. S1: bead "3.175-6.35mm (1/4-1/2 inch)" (sic), "Allow one hour curing time". S2: bead "6.35-9.53mm (1/4-3/8 inch) wide", "The carrier must be installed on the support arm within five minutes after applying the RTV sealant" | S1, S2 | A (two years differ) |
| Lubricant capacity | S2 (1987): "Dana 44-IFS 3.9 U.S. pints / 3.2 Imperial pints / 1.7 liters". S5: "Front: Dana 44 3.8 pt (US)" | S2, S5 | A-87 / B (0.1 pt apart) |
| Lubricant type | S2 (1987): "Hypoid Gear Lubricant, C6AZ-19580-E (ESW-M2C105-A) or equivalent". S5: SAE 90 hypoid, Ford E0AZ-19580-A | S2, S5 | A-87 / B; **Conflict C12** |
| Front axle ratios listed for 1986 F-150 4WD, Dana 44, manual locking hubs | 3.07, 3.50, 3.54 and 4.09 (parts catalogue; each also split by production date: "Before 10/85", "From 10/85" to "Before 12/85", "From 12/85") | S8 | A-cat |
| Which of those ratios came with the 4.9L six | NOT FOUND | - | - |
| Ratio identification | "A metal tag, stamped with the gear ratio and part number is secured to the housing by one of the carrier mounting bolts" | S1, S2 | A |
| Ratio / case note | "Ratios 2.72 to 1 up to 3.73 to 1 incorporate a thick differential case flange" (case may need changing with a ratio change) | S2 | A-87 |

### 1.6 Front disc brakes

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Caliper pins (upper and lower), driven into the slide grooves between caliper and knuckle | 2 per caliper | Not threaded. Driven out with "a punch (approximately 7/16 inch diameter)" | None (driven fit, retained by spring tabs) | "Do not use the bolt and nut with the new pin." Tap in from the outboard end "until the retention tabs on the sides of the pin contact the spindle face". Chilton heads this procedure "1984-86 with LD Sliding Caliper (Single Piston)". | S2, S3, S5 | B for 1986 (Chilton 1984-86 heading + 1986 database entry + 1987 factory) |
| Caliper key retaining screw (earlier key-and-spring design) | 1 per caliper | NOT FOUND | S3 chart: "LD sliding caliper, Key retaining screw, 1976-86: 14-22 ft. lbs. (19-29 Nm)"; S3 text (1976-83 procedure): "tighten to 20 ft. lbs." | Chilton's own procedure headings put the key design at 1976-83 and pins at 1984-86, so the chart's "1976-86" label conflicts with its text. **Conflict C13.** Model pins unless the truck shows a key and screw. | S3 | See C13 |
| Brake hose to caliper attaching bolt | 1 per caliper | NOT FOUND | S2 (1987): "24-33 N·m (17-25 ft-lbs)" (table prints the two columns in that order). S3: "Brake hose to caliper bolt: 17-25 ft. lbs. (23-34 Nm)" | "install a new copper washer" whenever the hose is disconnected (S2 text says washers, plural, in the caliper assembly step). | S2, S3 | A-87 / B |
| Bleeder screw | 1 per caliper | NOT FOUND | NOT FOUND | | - | - |
| Anchor plate | none on this design | - | S3 chart lists "Anchor plate to spindle: 74-102 ft. lbs." without model or year | S2: the light-duty caliper "is a single piece finished casting positioned on the spindle (knuckle on 4x4) assembly". No separate anchor plate is described for F-150 4x4. Do not apply the 74-102 figure. | S2, S3 | A-87 (design) |

Brake specs:

| Spec | Value as printed | Source # | Confidence |
|---|---|---|---|
| Caliper type | Light-duty sliding caliper, single piston; "used on the F-150, F-250 below 6900 GVWR and Bronco" | S3, S2 | B / A-87 |
| Rotor minimum (discard) thickness | S3, 1986 "Bronco, F-150 (4 x 4)": 1.120 in. S2 (1987): "F-150, Bronco (4x4) (Integral) 28.50 mm / 1.12 inch" and "(2-Piece) 28.50 / 1.12" | S3, S2 | B (1986 row) / A-87 |
| Rotor nominal thickness, new | NOT FOUND (Chilton prints "-" for 1981 on) | - | - |
| Rotor diameter | NOT FOUND | - | - |
| Rotor lateral runout, maximum | S3 1986 footnote: "Integral hub and disc: 0.003 inch; Separate hub and disc: 0.0010 inch". S2 (1987): 0.08 mm / 0.003 inch for the first rows of its table | S3, S2 | B / A-87 |
| Rotor construction | Called "hub and rotor assembly" / "hub and disc assembly" and removed with the bearings. The 1987 table lists both an integral and a 2-piece rotor for F-150/Bronco 4x4. Which one a 1986 has: NOT FOUND | S2, S3, S5 | - |
| Pad minimum lining | "1.5mm (1/16 inch) above the shoe plate" (S2); S3 "0.0625 inch ... for LD brakes" | S2, S3 | A-87 / B |
| Pad hardware | Anti-rattle clip on the lower end of the inner shoe; outer shoe tabs crimped to the caliper; inner and outer shoes not interchangeable | S2, S3, S5 | A-87 / B |
| Caliper slide lubricant | "Disc Brake Caliper Grease, D7AZ-19590-A (ESA-M1C72-A)" | S2 | A-87 |
| Splash shield | 2K004 (RH) / 2K005 (LH); clamped between spindle flange and knuckle by the spindle nuts | S1, S2 | A |

### 1.7 Steering linkage and gear

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Ball stud castellated nuts (N800895-S) + cotter pins: drag link at Pitman arm, drag link at right knuckle, tie rod at drag link, tie rod at left knuckle | 4 (from the S2 removal text, which names those four studs) | NOT FOUND | S2 fig: "70-100 N·m (51-73 FT-LB)"; S2 text: "70-100 N·m (52-74 ft-lbs)" and "68-101 N·m (50-75 ft-lbs)". S3: "Drag link/tie rod end studs 1980-86: 50-75 ft. lbs. (68-102 Nm)" | "Seat the studs into the tapered hole before tightening the nuts"; "Install new cotter pins." Install with wheels and Pitman arm straight ahead. | S2, S3, S7 | A-87 / B (1986 row) |
| Adjusting sleeve clamp nuts | 2 per sleeve; the F-150 4x4 figure shows a left-hand and a right-hand sleeve, so 4 | NOT FOUND | "40-57 N·m (29-42 FT-LB)" [S2 fig; text prints 30-42 and 29-41 in places]. S3: "Linkage adjusting sleeve clamp 1980-86: 30-42 ft. lbs. (41-57 Nm)" | "CLAMPS MUST BE INSTALLED IN POSITION SHOWN WITHIN ±45°". Threaded ends of the bolts on the left sleeve point forward, on the right sleeve rearward. | S2, S3 | A-87 / B |
| Pitman arm to sector shaft nut + washer | 1 | NOT FOUND | "230-310 N·m (170-230 ft-lbs)" [S2 text, two sections]; S3: "Pitman arm-to-steering gear 1978-86 All: 170-230 ft. lbs. (231-313 Nm)". S2 Section 13-41 spec table prints "190-230 / 230-310" | Puller T64P-3590-F. The 190 in the 13-41 table is out of line with every other print. | S2, S3 | A-87 / B |
| Steering gear to frame bolts | NOT FOUND | NOT FOUND | S2 (1987): "74-89 N·m (54-66 ft-lbs)". S3: "Steering gear-to-frame, 1981-86 All: 65-75 ft. lbs. (88-102 Nm)" | **Conflict C14.** | S2, S3 | Disputed |
| Flex coupling bolt at steering gear input shaft | 1 | NOT FOUND | S2 (1987): "34-46 N·m (25-34 ft-lbs) on F-150-F-350 and Bronco" | 1987 text only. | S2 | A-87 |
| Steering damper | NOT FOUND for a 1986 F-150 4x4 | - | - | Chilton's chart lists steering damper torques only for 1976-79. No source here shows or denies a damper on this truck. | - | - |

### 1.8 Wheels

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Wheel lug nuts | 5 per wheel | 1/2-20 [S2 1987 table: "E-150, F-150, Bronco, 5-Lug Wheel, 1/2-20"]. Hex size NOT FOUND | S3: "1986, All 5-lug wheels: 90-110 ft. lbs. (122-150 Nm)" (1984-85 row: 85-115). S2 (1987): "135 N·m / 100 ft-lbs" | S2: "Torque specifications are for clean, dirt-and-paint-free dry bolt and nut threads. Never use oil or grease on studs or nuts." Retighten at 500 miles. | S3, S2 | B (1986 row) / A-87; the 1987 single value sits inside the 1986 range |

---

## 2. Geometry & layout facts

Only what a source states or draws. No dimensions were found other than those listed.

**Overall arrangement**

- "The Dana 44-IFS (Independent Front Suspension) is available on Bronco and F-150 (4x4)"; "The 44-IFS ... is on vehicles equipped with front coil springs" [S1]. Chilton: "The 1980-86 suspension of an F-150 and Bronco consists of a Dana 44-IFS independent driving axle attached to the frame with two coil springs, two radius arms, and a stabilizer bar" [S3]. Ford 1987: "composed of a two-piece front driving axle assembly, two coil springs and two radius arms" [S2].
- "The front driving axle consists of two independent axle arm assemblies. One end of each axle arm assembly is anchored to the frame. The other end of each axle arm assembly is supported by the coil spring and radius arm." [S2]
- Axle arms: right-hand axle arm assembly (3B402 in S1) and left-hand axle arm assembly 3B403. Each has a pressed-in pivot bushing 3B177 at its inboard (frame) end and carries the ball joints and steering knuckle at its outboard end [S1 Fig. 1, S2 Fig. 2].
- Pivots: the right arm pivots in a separate bracket (3B178 in the parts catalogue, 3K090 in the 1987 figure) bolted to the crossmember, with two of its bolts vertical through the top of the crossmember next to the engine oil pan. The 1987 View W shows the left arm's pivot bolt passing through the crossmember with no separate bracket called out [S2 Fig. 1]. Pivot positions and the distance between them: NOT FOUND.

**Differential**

- "The differential carrier is mounted to the left hand axle arm." "The cover on the front of the carrier housing is integral with the left hand axle arm assembly." [S1, S2]. Left hand is the driver's side on this truck.
- "integral carrier-housing, hypoid-gear type, in which the centerline of the drive pinion is mounted above the centerline of the ring gear" [S1, S2].
- The carrier (housing 3010) is sealed to the axle arm with form-in-place RTV (gasket 4036 in the figure is form-in-place). There is also a "support arm" with tab bolts into the side of the carrier (1987 text).
- Filler plug 87747-S2 is drawn in the left axle arm cover face. Vent fitting and tube are on the differential housing.
- Differential side bearings are shimmed between bearing and case and preloaded by the housing: "A spreader must be used on the axle housing" to remove or install the differential [S1].

**Axle shafts**

- Left side: shaft and joint assembly 3220 (LH). One universal joint (kit 3249) at the knuckle end. Inner splines go straight into the differential side gear. It pulls out through the knuckle once the spindle is off. A plastic slinger is fitted "127mm (5.00 inch) from the inboard spline end" [S1].
- Right side: shaft and joint assembly 3219 (RH) with a universal joint at the knuckle end; its inboard end is a splined slip joint into the slip yoke and stub shaft assembly (slip shaft 3L387, stub shaft 3M387), which has its own universal joint (kit 3249) and runs in a caged needle bearing and oil seal in the right side of the carrier. Rubber boot 3A429 with two keystone clamps covers the slip joint on later trucks. As drawn that is three universal joints in total (count from the illustration).
- Slip-joint phasing: "the wide tooth space in the slip yoke spline is aligned with the wide tooth on the axle shaft spline" [S1]; 1987 wording: "Align the missing spline in the slip yoke barrel with the gapless male spline" [S2]. It only assembles one way.
- Universal joint series / size: NOT FOUND.

**Knuckle, spindle, hub (inboard to outboard, per S2 Fig. 2, 1987, manual hublocks)**

- Axle arm yoke, camber adjuster 3B404 on the upper ball joint stud, upper ball joint 3049 (castellated nut on top), lower ball joint 3050 (nut inside the knuckle, snap ring below), steering knuckle 3130/3131 with spindle studs and steering stop screw.
- Splash shield, then spindle (needle bearing and spindle seal pressed in its inboard bore), spindle nuts.
- On the axle shaft behind the spindle (1987 text): thrust washer, slinger, rubber V-seal with lip toward the spindle, plastic spacer with chamfer inboard.
- On the spindle: grease seal, inner wheel bearing cone and cup, hub with rotor ("ROTOR" drawn as one piece with the 5-stud hub), outer bearing cup and cone, adjusting nut.
- In the hub: manual locking hub body assembly 1K105 retained by lock ring 1K104 in the hub groove, snap ring on the end of the axle shaft, cap assembly 1K106 held by six socket-head capscrews. S2 titles the figure "Manual Locking Hubs (Warn)".
- "It is the internal locking type." "The manual locking hub is standard equipment ... The automatic locking hubs are optional" [S1].

**Suspension**

- Coil spring 5310 sits between a lower spring seat on top of the radius arm / axle arm joint and an upper seat that is part of the frame-mounted "spring and shock bracket" (5B315 LH, 5A318 RH). The upper radius-arm-to-axle stud passes through the lower seat and its top end takes the spring lower retainer and nut inside the coil. A screw-on upper retainer clips the top coil to the bracket.
- Lower spring seat has a locating tab: "locating tab positioned in the radius arm notch" [S2].
- Radius arm 3405 (3A360 in the parts catalogue): front end bolts to the axle arm with one upper stud and one lower bolt, plus a "front axle radius arm bracket" 3B446 held to the axle tube by two small screws. Rear end is a threaded stud through a frame bracket with rubber insulators either side.
- Shock absorber: stud mount at the top through the spring-and-shock bracket; eye mount at the bottom on bracket 18126 bolted to the radius arm, bolt head toward the tire.
- Quad (two per side) front shocks were an option on Bronco and F-150 4x4 (S2 Fig. 4, 1987). The parts catalogue page used here is the "SINGLE SHOCK" version [S7]. Which one this truck has must be checked on the truck.
- Stabilizer bar: Chilton lists one as part of the 1980-86 suspension; the Ford text says "(if so equipped)" [S2]. Fitment on a base 1986 F-150 4x4: NOT FOUND. Where fitted, the bar's axle-side bracket is cast together with the lower spring seat ("SPRING SEAT AND STABILIZER BAR BRACKET 5A307 (RH) 5B316 (LH)") and the coil spring has to come out to remove it [S2, S5].
- Jounce bumper 3020 bolts to the upper spring seat; "The forward set of holes are for F-150 (4x4) and Bronco only" [S2].

**Steering linkage (S2, 1987 figure "Steering Linkage F-150 (4x4) and Bronco")**

- "The steering linkage is composed of Pitman arm, drag link, steering connecting rod and tie rods."
- The drag link runs from the Pitman arm to the right-hand knuckle; the tie rod (steering connecting rod) runs from the drag link to the left-hand knuckle: "Remove the drag link ball studs from the right hand spindle and the Pitman arm. Remove the tie rod ball studs from the left hand spindle and the drag link."
- "The F-150-F-350 and Bronco steering linkage has adjustments in both the tie rod and the drag link." Each adjusting sleeve has two clamps.
- The 1987 text describes rubberized ball sockets (R.B.S.). Whether a 1986 has the same socket type: NOT FOUND.
- Steering gear: frame-side-rail mounted integral power gear (Ford), with flex coupling to the column shaft and Pitman arm on the sector shaft [S2, 1987].

**Wheels**: 5-lug, 1/2-20 studs [S2, 1987 table]. Bolt circle: NOT FOUND.

---

## 3. Procedures

Factory or manual wording, condensed. Torques are in section 1; where a step's torque is disputed the conflict number is given. Year of the text is shown in each heading.

### 3.1 Manual locking hub, removal and installation [S2 1987 Section 11-12; S3 "1986 Bronco and F-150-F-250" procedure is the same]

1. "Separate the cap assembly from the body assembly by removing the six Allen-head capscrews and remove the cap from the body."
2. "Remove the snap ring that retains the axle shaft in the hub body assembly."
3. "Remove the lockring seated in the groove of the wheel hub."
4. "Remove the body assembly from the hub. If the body is difficult to remove, install two capscrews and pull the body assembly out of the hub."

Installation: insert the body in the hub; install the lock ring in the groove; install the snap ring on the axle shaft; position the cap and install the six capscrews (C9). "Do not pack the cap assembly with grease."

### 3.2 Front wheel bearing adjustment, one-piece nut [S2 1987; see table in 1.3 for the other sources]

1. Raise the vehicle, install safety stands, remove the hub lock assembly.
2. With the 4-slot spanner and a torque wrench, "apply inward pressure to unlock the adjusting nut locking splines, and turn the nut clockwise" to the seat torque "while rotating the wheel back and forth to seat the bearing" (C7).
3. Push in on the spanner again and back the nut off (angle disputed, C7).
4. Retighten to 20 N·m (15 ft-lbs). Remove the tool.
5. "Final end play of the wheel on the spindle should be 0.00-0.15mm (0.00-0.006 inch)."
6. Install the hub lock assembly.

### 3.3 Front wheel bearing and grease seal removal, repack [S2 1987 Section 11-12]

1. Raise and support; remove the locking hub (3.1).
2. Remove the wheel lug nuts and the wheel.
3. Remove the adjusting nut with spanner T86T-1197-A: push in to disengage the locking splines and turn counter-clockwise.
4. Remove the brake caliper (3.4) "and wire it to the frame". Do not let it hang by the hose.
5. "Remove the hub and disc assembly. The outer wheel bearing cone and roller assembly will slide out as the hub is removed."
6. "Remove the spindle retaining nuts, then carefully remove the spindle from the knuckle studs and axle shaft." Clean and regrease the spindle needle bearing and the spindle face that meets the spindle bore seal.
7. Refit the spindle over the axle shaft onto the knuckle studs (torque disputed, C6).
8. Remove the inner bearing cone, grease seal and (if needed) cups from the hub with a puller. Inspect cups; new cups get new cones.
9. Pack bearings with lithium-base grease, "Multi-Purpose Long-Life Lubricant C1AZ-19590-B (ESA-M1C75-B)". "Sodium-base grease is not compatible with lithium-base grease."
10. Reassembly order as printed in Chilton p. 7-29 [S3]: drive in new cups if needed; "Position the inner bearing cone and roller in the inner cup and install the grease retainer"; position the hub and disc assembly on the spindle; install the outer bearing cone and the adjusting nut. Ford 1987 adds that the nut goes on with "the metal stamping ... inboard" and its key in the spindle keyway [S2]. Adjust (3.2). Refit hub lock, caliper, wheel. The Ford brake section says to discard the old seal [S2 12-24].

### 3.4 Front caliper and pads, removal and installation [S2 1987 Section 12-24; S3 "1984-86 with LD Sliding Caliper" matches]

1. Siphon part of the fluid from the master cylinder. Raise, support, remove the wheel.
2. "Place an eight-inch C-clamp on the caliper and tighten the clamp to bottom the caliper piston". Remove the clamp. Do not pry the piston with a screwdriver.
3. Clean around the pin tabs. "Tap upper caliper pin towards inboard side until pin tabs touch the spindle face."
4. "Insert a screwdriver into the slot provided behind the pin tabs on the inboard side of the pin." "Use needle nose pliers to compress the outboard end of the pin while prying at the same time with the screwdriver, until the tabs slip into the spindle groove."
5. With a punch of about 7/16 inch diameter, "drive the caliper pin out of the caliper slide groove." Repeat for the lower pin.
6. Lift the caliper off the rotor. Support it; disconnect the hose only if the caliper is coming off for service.
7. Remove the outer shoe, the anti-rattle clip and the inner shoe.

Installation: new anti-rattle clip on the lower end of the inner shoe, loop spring away from the rotor; seat the inner shoe in the knuckle abutment; fit the outer shoe and crimp its tabs; grease the caliper grooves with caliper grease; place the caliper; start each new pin with its retention tabs next to the spindle groove and tap it in from the outboard end until the tabs contact the spindle face. "do not allow the tabs of the caliper pin to be tapped too far into the spindle groove." Check that the tabs at both ends are free to catch the spindle flanks. Refit hose with new copper washer if removed, bleed, refit wheel.

### 3.5 Hub and rotor removal [S2 1987 Section 12-24, which defers to 11-12 for 4x4]

Caliper off and wired up (3.4); hub lock and adjusting nut off (3.1, 3.3); slide the hub and rotor assembly off the spindle with the outer bearing; inner bearing cone and seal come out of the hub afterwards.

### 3.6 Spindle and axle shaft removal and installation [S2 1987 Section 15-34; S3 matches]

1. Raise and support; remove wheel, caliper (wired to the frame), hub lock, bearing nut, hub and rotor.
2. "Remove the nuts retaining the spindle to the steering knuckle. Tap the spindle with a plastic or rawhide hammer to jar the spindle from the knuckle. Remove the splash shield."
3. Left side: pull the shaft and joint assembly out of the carrier through the knuckle [S3 wording: "On the left side, pull the shaft from the carrier, through the knuckle"]. The 1987 Ford text prints "On the right side of the vehicle" for this step, then describes the right side again in the next step; Chilton's "left" fits the layout.
4. Right side: "remove and discard the keystone clamp from the shaft and joint assembly and the stub shaft. Slide the rubber boot onto the stub shaft and pull the shaft and joint assembly from the splines of the stub shaft."
5. Spindle in a soft-jawed vise "on the second step of the spindle". Pull the seal and needle bearing with a slide hammer and bearing cup puller.

Installation: new needle bearing "with writing facing outward" using replacer T80T-4000-S (F-150/F-250/Bronco) and handle T80T-4000-W; new seal "with the seal lip directed away from the spindle"; pack with grease. On the shaft: thrust washer, new slinger pressed on, V-seal with lip toward the spindle, plastic spacer chamfer inboard; grease the seal faces. Right side: boot and new keystone clamps, align the phased splines, crimp the clamps. Left side: slide the shaft through the knuckle into the carrier splines. Install splash shield and spindle; spindle nuts (C6). Install rotor and outer bearing; "Verify that the grease seal lip totally encircles the spindle." Install bearing nut, snap ring, hub lock, caliper.

### 3.7 Steering knuckle and ball joints [S1 1985; S2 1987 is the same except the lower nut sequence]

Removal: spindle and shaft out (3.6). Remove cotter pin and nut from the tie rod (or drag link) stud and tap the stud free of the steering arm. Remove the cotter pin from the upper ball joint stud; loosen the top nut and "the bottom nut inside the knuckle"; remove the top nut. "Sharply hit the top stud with a plastic or rawhide hammer to free the knuckle from the axle arm. Remove and discard bottom nut." Remove the camber adjuster (puller T64P-3590-F if tight) and "Note the orientation of the camber adjuster". In a vise, remove the lower ball joint snap ring if fitted and press the joints out with the C-frame tool. "Always remove bottom ball joint first."

Installation: "Lower ball joint must be installed first on F-150 and F-250 (Dana 44)" [S1]; fit its snap ring. Press in the upper joint. Fit knuckle to axle arm; camber adjuster with arrow as noted; new bottom nut and top nut finger tight; tighten per section 1.2 (sequence differs 1985 vs 1987, C8); new cotter pin without backing the top nut off. Refit spindle and shaft. Check camber and toe.

### 3.8 Coil spring removal and installation [S3 "1980-86 F-150/Bronco"; S2 1987 Section 14-22 matches]

1. Raise the front end. Remove the shock absorber lower attaching bolt and nut.
2. "Remove the spring lower retainer nuts from inside of the spring coil."
3. Remove the upper spring retainer by removing its attaching screw.
4. "Position safety stands under the frame side rails and lower the axle enough to relieve tension from the spring." "The axle must be supported on the jack throughout spring removal and installation, and must not be permitted to hang by the brake hose." If the hose is too short, remove the caliper and rest it on the frame.
5. Remove the spring lower retainer and lower the spring out.

Installation: place the spring and raise the axle slowly, spring seated in the upper seat; lower retainer and nut (C2); upper retainer and screw; shock lower bolt with head toward the tire (C4); remove stands.

### 3.9 Radius arm removal and installation [S2 1987 Section 14-22; S3 matches in outline]

1. Raise; safety stands under the frame side rails.
2. Remove the shock lower bolt and nut; pull the shock clear of the radius arm.
3. Remove the spring lower retainer nut from inside the coil.
4. "Loosen the axle pivot bolt."
5. Remove the radius arm rear nut, the rear spacer and insulator. "Lower the axle and allow axle to move forward." Keep the axle on a jack; do not hang it from the brake hose.
6. "Remove the two bolts attaching the front axle to radius arm bracket to axle tube."
7. "Remove the bolt and stud attaching radius arm to axle."
8. Move the axle forward, take the radius arm off the axle and out of the frame bracket.

Installation: clean the mating faces; front washer and insulator on the arm, arm into the frame bracket, rear insulator and washer, nut loose; position arm and bracket on the axle; new stud and bolt loose; tighten the rear nut (C3); bracket-to-axle screws; lower bolt and upper stud (C1); spring seat with tab in the arm notch, insulator, retainer and nut (C2), upper retainer; axle pivot bolt with the axle at normal load; shock lower bolt.

### 3.10 Complete front drive axle removal, F-150 4x4 and Bronco with coil springs [S1 1985; the 1987 text is unchanged apart from the boot]

1. Raise the vehicle; safety stands under the radius arm brackets.
2. Remove wheels and brake calipers (support the calipers).
3. Jack under the axle arm; remove the upper coil spring retainers; lower the jack and remove the coil spring, spring cushion and lower spring seat.
4. Disconnect the shock absorber at the radius arm and at the upper mounting bracket.
5. Remove the stud and spring seat at the radius arm and axle arm; remove the bolt at the lower radius arm to axle arm attachment.
6. Disconnect the vent tube at the differential housing, discard the clamps, remove the vent fitting and "install 1/8 inch pipe plug".
7. Remove the pivot bolt securing the right-hand axle arm to the crossmember; remove the right drive axle assembly and pull the axle shaft from the slip yoke (1984 on: boot and keystone clamps come off first [S5, S2]).
8. Jack under the differential housing; remove the bolt securing the left-hand axle assembly to the crossmember; remove the left drive axle assembly.

Gap in the printed procedure: it does not mention the front driveshaft or the steering linkage at all. The separate 1987 carrier procedure (3.11) starts by disconnecting the driveshaft from the yoke, and the knuckle procedure (3.7) covers freeing the tie rod stud. No steps have been added here beyond what is printed.

Installation [S1]: left assembly to the crossmember, pivot bolt; right assembly, "Align the axle shaft blind spline and install in slip yoke", pivot bolt; vent fitting and tube with new clamps; spring seat with new stud and new lower bolt (C1); insulator and spring, lower nut (C2), raise, upper retainer and screw; connect shocks; calipers and wheels; "check and adjust camber and toe-in".

### 3.11 Carrier removal and right stub shaft [S2 1987 Section 15-34; S3 matches]

1. Disconnect the front driveshaft from the yoke and wire it aside.
2. Remove both spindles and both shaft and joint assemblies (3.6).
3. "Support the carrier with a suitable jack and remove the bolts retaining the carrier to the support arm. Separate the carrier from the support arm and drain the lubricant from the carrier." Remove the carrier.
4. In a holding fixture, rotate the slip yoke and shaft until the open side of the snap ring shows; remove the snap ring; pull the slip yoke and stub shaft out.
5. Pull the oil seal and caged needle bearing together with a slide hammer and collet.

Installation: new needle bearing with maker's name outward, new seal greased; stub shaft in until its groove shows inside the differential case; force the snap ring into the groove ("Do not tap on the center of the snap ring"); clean both faces, RTV bead; fit the carrier on guide pins within five minutes; carrier bolts; support arm tab bolts; shafts and spindles; driveshaft. The printed procedure ends there; it gives no refill step or fill-level wording (capacity is in section 1.5).

---

## 4. Conflicts between sources

| # | Subject | What each source prints | Comment |
|---|---|---|---|
| C1 | Radius arm to axle arm, upper stud and lower bolt | 1985 factory axle section [S1]: both "245-325 N·m (180-240 ft-lbs)". 1987 factory suspension section [S2 14-22]: stud 240-260 hand / 190-230 power; lower bolt 320-340 hand / 269-325 power. 1987 factory axle section [S2 15-34] still prints 180-240. Database figure "1981-87" [S5]: stud 190-230 / 240-260, lower bolt 240-300 / 320-340 (low-resolution read) | The axle section appears to carry older text forward; the suspension section and its spec table are the ones Ford revised. Not resolved for 1986 because the 1986 suspension section was not obtained. |
| C2 | Coil spring lower retainer nut | 30-70 ft-lbs [S1 1985; S2 15-34 1987]. 70-100 ft-lbs [S2 14-22 1987; S3 "1983-86"] | Chilton dates the change to 1983. |
| C3 | Radius arm rear nut | 80-120 ft-lbs [S1; S2 text and table]. 80-100 ft-lbs [S2 figure; S3 "1981-86"] | The S2 figure prints "108-163 N·m (80-100 FT-LB)", which is internally inconsistent (163 N·m is 120 ft-lb). |
| C4 | Shock absorber | Upper: 15-25 [S1 1985 fig] vs 25-35 [S2; S3 1983-85 and 1986 rows]. Lower: 48-65 [S1; S2 spring text] vs 40-60 [S2 fig, table, radius-arm text; S3] | |
| C5 | Jounce bumper screw | 18-22 ft-lbs [S1 fig] vs 13-18 ft-lbs [S2 table] | |
| C6 | Spindle-to-knuckle nuts | 50-60 ft-lbs [S1 1985; S2 1987 Section 15-34]. 20-30 ft-lbs for F-150/F-250/Bronco [S2 1987 Section 11-12]. 60 ft-lbs [S3]. 35-40 ft-lbs "model 44" [S4]. 50-60 [S5] | The 1987 factory manual contradicts itself between two sections. Four different figures in print. Needs a human decision or the 1986 manual. |
| C7 | Wheel bearing adjusting nut, one-piece design | Seat torque: 50 [S3 text], 50-60 [S2, S6], 70 [S3 chart 1986 row, S5]. Back-off: about 60° [S3 text], 45° [S3 chart, S5], about 90° [S2 text], 180° [S2 figure, S6] | Final torque (15 ft-lb) and end play (0.00-0.006 in) are not disputed. The 1987 factory page contradicts itself (text 90°, figure 180°). The older two-nut procedure used 0.001-0.006 in end play [S6]. |
| C8 | Lower ball joint nut sequence, and joint installation order | 1985 [S1]: bottom nut straight to 90-110, then top. 1987 [S2]: bottom to 80, top to 100 + advance, bottom to 90-110. Separately, S1 and S2 say the lower joint is pressed in first; later database text [S5] says "The upper ball joint must be installed first" | S5 mixes later (1990s) Ford text into its 1986 entry; S1/S2 are the period text. |
| C9 | Manual hub cap capscrews | 40-60 in-lb [S2 inch figure; S3 1986]. 35-55 in-lb [S3 1983-85 row; S4]. 35-53 lb-in and 35-45 in-lb [S5, two pages]. Metric prints of 4.0-6.0 N·m [S2, S5] vs 4.5-6.5 Nm [S3] | Unit conversions in the factory print do not agree with each other. |
| C10 | Right stub shaft retention | 1985 factory text [S1]: three retainer-plate bolts, 30-40 ft-lbs. 1987 factory text [S2] and Chilton [S3]: internal snap ring, no plate. Specialist parts analysis [S9]: plate 1980-82, snap ring from about 1983 | The 1985 manual text appears to lag production. A 1986 is expected to have the snap ring, but it is not confirmed by a 1986 source. |
| C11 | Ring gear bolts | "61-81 N·m (50-60 ft-lbs)" and "61-81 N·m (45-60 ft. lb)" in the same 1985 manual [S1]; 1987 text "68-81 N·m (50-60 ft-lbs)" [S2] | 61 N·m is 45 ft-lb, 68 N·m is 50 ft-lb. |
| C12 | Front axle lubricant | 1987 factory: C6AZ-19580-E (ESW-M2C105-A), 3.9 pt [S2]. Database 1986 entry: SAE 90 hypoid E0AZ-19580-A, 3.8 pt [S5] | The lubricant researcher's file should take precedence if it has a 1986 owner's-manual or 1986 shop-manual line. |
| C13 | Caliper retention on a 1986 | Chilton torque chart labels the key retaining screw "1976-86". Chilton's own procedures, the 1986 database entry and the 1987 factory manual all show driven pins for 1984 on. The 1987 factory caliper overhaul text also still mentions "caliper support spring, key and the key retaining screw" in one assembly step | Treated here as pins for 1986, with the screw torque kept for reference. |
| C14 | Steering gear to frame bolts | 65-75 ft-lbs "1981-86 All" [S3] vs 54-66 ft-lbs [S2 1987] | |
| C15 | Pitman arm nut | 170-230 ft-lbs everywhere except the S2 Section 13-41 spec table, which prints 190-230 | Likely a misprint in that one table. |
| C16 | Rotor runout, separate hub and disc | "0.0010 inch" [S3 1981-86 footnote] vs 0.005 in [S3 1976-80 footnote; S2 1987 table 0.13 mm / 0.005 in] | Only matters if the truck has a two-piece rotor. |
| C17 | Part basic numbers | Several parts carry different basic numbers in the shop manual figures and the parts catalogue (radius arm 3405 vs 3A360; spring upper retainer 5A333 vs 5B300; lower seat 5A327 vs 5B316 vs 5415; shock 18045 vs 18124; right pivot bracket 3B178 vs 3K090) | Use the names, not the numbers, as identifiers in the simulator. |

---

## 5. NOT FOUND / unverified

**Sources that exist but could not be read**

- Any page of the 1986 Ford Truck Shop Manual for these sections. TSB text in S5 refers to "Section 11-12 of the 1985-86 Light Truck Shop Manual", so a combined or year-specific 1986 section exists.
- Gary's Garagemahal embeds further factory sections as OneDrive documents that could not be fetched by script: front suspension 4WD instructions, "General Suspension Service", 4WD front hubs and rotors instructions, tie rods and drag links, "Disc Brake R&R" and "General Brake Service". A person can read them in a browser on those pages (URLs under S9). They are the most likely place to settle C1, C2, C4, C6 and C7.
- The 1980 Ford Truck shop manual on the Internet Archive [S10] was located but not mined; it would give 1980 layout wording only.
- A Dana/Spicer service manual for the 44-IFS was not found.

**Values not found**

- Thread size, head type and wrench size for every fastener in section 1 except the wheel studs (1/2-20).
- Hex key size for the hub cap capscrews. Lug nut hex size.
- Fastener counts: carrier-to-axle-arm bolts; support arm tab bolts; differential bearing cap bolts; ring gear bolts; radius arm bracket-to-frame bolts/rivets; spring-and-shock bracket to frame; shock lower bracket to radius arm; steering gear to frame bolts; front driveshaft U-bolts.
- Spindle stud count is from an illustration only (5 drawn); not stated in text.
- Torques: steering stop screw jam nut; bleeder screw; filler plug (factory figure); spring-and-shock bracket to frame.
- Front axle fill-level wording and any drain provision (none is described; the factory drains by separating the carrier from the axle arm).
- Rotor outside diameter and new thickness. Whether a 1986 F-150 4x4 rotor is integral with the hub or two-piece.
- Wheel bolt circle.
- Universal joint series/size; axle shaft spline counts; shaft lengths.
- Any dimensional geometry: track, pivot locations, arm lengths, spring free length and rate, ride height, caster/camber/toe figures (alignment specs were out of scope and not collected).
- Which axle ratio was fitted with the 4.9L; this truck's ratio (read the tag on the carrier bolt or the door-label axle code together with the axle tag).
- Whether a base 1986 F-150 4x4 has a front stabilizer bar, single or quad front shocks, or a steering damper.
- Build date of this truck relative to June 30, 1985 (bearing nut design) and to 10/85 and 12/85 (parts catalogue axle splits).
- 1986-specific steering linkage text (the linkage description here is from the 1987 manual and Chilton's 1980-86 torque rows).

**Commonly quoted, unverified (from general knowledge, not from any source read for this file; do not display without checking)**

- Wheel bolt circle: 5 on 5.5 in.
- Ring gear bolts: 10.
- Axle shaft universal joints: Spicer 5-760X.

---

## 6. Sources

| # | Title and what it is | URL | Years covered | Used for |
|---|---|---|---|---|
| S1 | Ford 1985 Truck Shop Manual, Part 15-34 "Front Drive Axle" ("Applies to F-150-F-350 (4x4) and Bronco"). Ford factory shop manual section, scanned PDF hosted by Gary's Garagemahal. Read from page images. | Page: https://www.garysgaragemahal.com/axles--differentials.html ; PDF: https://drive.google.com/file/d/19Z-XcUw_DckbChy8bOEf_eXCd0c8J3bN/preview | 1985 model year | Axle description, exploded view, Fig. 5 suspension torques, axle removal, knuckle, stub shaft, carrier, spec table |
| S2 | Ford 1987 Bronco, Econoline, F-Series Body/Chassis/Electrical Shop Manual. Ford factory shop manual, Internet Archive scan. Sections 11-01 (wheel torque, p. 11-01-14), 11-12 (hubs and bearings, leaves n86-n91), 12-24 (disc brakes), 13-24 (steering linkage), 13-41 (power steering gear), 14-22 (4WD front suspension, Fig. 1 at leaf n341, spec table at leaf n351), 15-34 (front drive axle, Fig. 2 at leaf n505, specs at leaf n529). Figures read from page images; body text from the archive's OCR text. | https://archive.org/details/ford1987broncoeconolinelighttrucke150e250e350f150f250f350bodychassiselectricalsh | 1987 model year | One-piece nut procedure, hub removal, caliper pins, suspension torques and procedures, linkage layout, capacity |
| S3 | Chilton's Ford Pick-Ups and Bronco 1976-86 Repair Manual (Chilton no. 26662). Aftermarket manual, Internet Archive scan. Pages 7-24 to 7-30 (hubs, axle shafts, bearings, carrier), 8-30 to 8-33 (torque charts, leaves n307-n310), 9-23 and 9-24 (brake specs and torques, leaves n334-n335). Charts read from page images. | https://archive.org/details/chiltons-ford-pick-ups-and-bronco-1976-86-repair-manual-chilton-book-company | 1976-86, with explicit 1986 rows | 1986 rows for lug nuts, bearing nut, hub cap screws, shock, spring retainer, caliper design, rotor minimum thickness |
| S4 | Haynes Ford Pick-ups & Bronco 1980 thru 1995. Aftermarket manual, Internet Archive scan. Only p. 8-2 (leaf n255) torque list was used, read from the page image. | https://archive.org/details/haynes-ford-pick-ups-bronco-1980-to-1995-automotive-repair-manual-mark-christman | 1980-95, not split by year | Cross-check: pivot bolt, pinion nut, carrier bolts, fill plug, spindle nuts, hub capscrews |
| S5 | workshop-manuals.com entry "1986 Ford F 150 4WD Pickup V8-302 5.0L". Repair database reproducing Motor text (1980-87) and later Ford service text; tool numbers show some pages are 1990s text. Engine differs from the 4.9L; chassis pages apply to F-150 4WD. | https://workshop-manuals.com/ford/f_150_4wd_pickup/v8-302_5.0l/ (suspension figure: https://workshop-manuals.com/ford/f_150_4wd_pickup/v8-302_5.0l/Page-1452002.png) | Filed as 1986; text spans 1980-87 and later | Cross-checks, 1984-87 boot note, capacity, stabilizer note |
| S6 | workshop-manuals.com entry for 1983 Bronco L6-300, wheel bearing adjustments. Motor-style text covering 1980-85 Bronco and F-150/250 4x4 with the note on trucks built after June 30, 1985. | https://workshop-manuals.com/ford/bronco/l6-300_4.9l_vin_y_1-bbl/maintenance/wheels_and_tires/wheel_bearing/component_information/adjustments/ | 1980-85 plus late-1985 build note | Date of the one-piece nut change; two-nut procedure |
| S7 | Ford Master Parts Catalog illustrations "FRONT SUSPENSION and STEERING LINKAGE - SINGLE SHOCK, 1980/ F-U150 - 4/W/D" (P-15552, P-15553), hosted on Gary's Garagemahal front suspension page. Factory parts catalogue; part numbers, no torques. | https://www.garysgaragemahal.com/front-suspension.html (images: https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/published/f150-single-shock-4wd-a.jpeg and .../f150-single-shock-4wd-b.jpeg) | 1980 on | Fastener part numbers, rivet note |
| S8 | Ford Master Parts Catalog, 1980/89 Light Truck, Section 30 "How to find front axle numbers" and Front Driving Axle Cross-Reference Guide (March 1994, Final Issue), PDF hosted by Gary's Garagemahal. Factory parts catalogue. Pages 5, 6, 10, 11 read. | Page: https://www.garysgaragemahal.com/axles--differentials.html ; PDF: https://drive.google.com/file/d/1iBc8h027wO8__aBeyDNZOHEqAuIjZ_Db/preview | 1980-89 | 1986 F-150 4WD ratios and production-date splits |
| S9 | Gary's Garagemahal (Bullnose reference site), Axles & Differentials page narrative, plus the pages that embed the unreadable OneDrive factory sections. Specialist reference. | https://www.garysgaragemahal.com/axles--differentials.html ; https://www.garysgaragemahal.com/front-suspension.html ; https://www.garysgaragemahal.com/4wd-front-hubs--rotors.html ; https://www.garysgaragemahal.com/tie-rods-and-drag-links.html ; https://www.garysgaragemahal.com/sway-bar.html | 1980-86 | Stub shaft retention change (about 1983); location of unread factory sections |
| S10 | 1980 Ford Truck Body, Chassis, Electrical Shop Manual, Internet Archive scan. Located, not mined. | https://archive.org/details/1980-ford-truck-bce-shop-manual | 1980 | Not used |
| - | 2carpros question page reproducing later manual text. Consulted, not relied on for any value. | https://www.2carpros.com/questions/ford-bronco-1985-bronco-wheel-bearings | - | Not used |

Forum posts were not used for any value in this file.
