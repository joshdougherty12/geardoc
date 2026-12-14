# R7 — Ford 8.8 rear axle, rear drum brakes, rear leaf suspension, wheels (1986 F-150 4x4)

Research file for the disassembly/service simulator. Target truck: 1986 Ford F-150 4x4, regular cab, 116.8 in wheelbase Styleside, 4.9L/300 six, NP435, BW1345, Ford 8.8 in semi-floating C-clip rear axle with stamped cover, rear leaf springs with factory auxiliary (overload) leaf, rear drums, 5-lug steel wheels.

Rules followed: every value below carries a source number (see section 6). Torque is given as printed. Nothing is filled in from memory; where no source was found the cell says NOT FOUND. Items marked "commonly quoted, unverified" are general-knowledge figures that no consulted source confirmed and must not be modelled without measuring the truck.

Confidence: **A** = Ford factory publication (shop manual, Master Parts Catalog, owner guide). **B** = Chilton / Haynes / specialist reference / repair database reproducing factory tables. **C** = retailer database, forum, or single weak source.

Read this first:

- The factory 8.8 section used here (source 1) is headed "APPLIES TO E-250 — E-350, F-150 — F-250 AND BRONCO (4x2)". Its axle content is the Ford 8.8 integral carrier axle, but its driveshaft steps refer to a transmission extension housing (4x2 layout). No factory text specific to the 4x4 rear driveshaft front joint (transfer case end) was found.
- The Ford Master Parts Catalog (source 3) shows that 1983-86 F-100/150 trucks were built with EITHER the Ford 9 in removable-carrier axle OR the Ford 8.8 in axle. Confirm the truck really has the 8.8 (10-bolt stamped rear cover, axle tag) before trusting anything here.
- Several factory documents that would close the gaps (Section 14-31 Rear Suspension, TSB 81-2-25, 1986 Owner Guide, 1984 Light Truck Data Book, rear spring application chart) are hosted as OneDrive embeds that could not be downloaded. They are listed in section 5.

---

## 1. Verified specs

### 1.1 Rear axle fasteners (Ford 8.8 in, conventional/open differential)

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Housing (rear) cover bolts | 10 | "Bolt (housing cover)—self-locking—5/16\"-18 x 5/8\"" (F4TZ 4346-A). Head / wrench size NOT FOUND | "34-47 N·m (25-35 ft-lbs)" | "Tighten the cover bolts in a cross-wise pattern to insure uniform draw on cover." No gasket: silicone bead. Install cover "within 15 minutes of application of the silicone". Axle ratio tag is held by a cover bolt (source 13: "ratio is stamped on metal tag attached to rear cover bolt") | 1 (step 41), 3 (Parts List 236); same torque in 2, 11, 13 | A |
| Oil filler plug | 1 | "Plug (housing)-1/2\"-14 – magnetic" (390943-S100 / PP-42-D; earlier 373098-S100 / PP-42-B "1/2\"-14"). Drive type / wrench size NOT FOUND | CONFLICT: "34-67 N·m (25-50 ft-lbs)" (source 1 step 42) vs "(15-30) 20-40" (source 2 table; also 11 and 13) | See section 4, conflict 1. No drain plug exists: "Drain rear axle lubricant by REMOVING THE HOUSING COVER" | 1, 2, 3, 11, 13 | A (both values are factory) |
| Ring gear attaching bolts | 10 | "Bolt (differential case)—self-locking—7/16\"-20 x 3/4\"" (D5AZ 4216-A). Head / wrench size NOT FOUND | "95-115 N·m (70-85 ft-lbs)" | Source 2 table footnote on this line: "Using Loctite (or equivalent)"; source 11: "Using Loctite E0AZ-19554-B (or equivalent)". Ring gear is pressed on / tapped off with a soft-faced hammer | 1 (step 17), 2, 3, 11 | A |
| Differential bearing cap bolts | 4 (2 per cap, counted from factory illustrations) | Standard part 46108-S (B-271-D) called out on MPC Illustration 9; the same standard part is described elsewhere in the same catalog (another axle's parts list) as "Bolt (bearing cap to carrier)—self-locking 1/2\"-13 x 2 1/8\"". Head / wrench size NOT FOUND | "95-115 N·m (70-85 ft-lbs)" | "Right and left bearing caps must not be interchanged." Mark one cap before removal. "TRIANGLES CAST INTO BEARING CAPS" must point outboard. Source 11 text version says "70---80 ft. lbs." (see conflict 6) | 1 (steps 12-13, 23, 29, 34), 2, 3 | A torque; B thread (cross-referenced, not printed in the 8.8 list) |
| Differential pinion shaft lock bolt | 1 | MPC lists it as "D8BZ 4241-B Pin (differential pinion shaft lock)". Thread and head NOT FOUND | "20-40 N·m (15-30 ft-lbs)" | "Apply Stud and Bearing Mount, E0AZ-19554-B (ESE-M4G167-A2) or equivalent to the lock bolt threads." Chilton prints "15-22 ft. lbs" (conflict 5) | 1 (step 37), 2, 3, 11, 13 | A |
| Pinion (companion flange) nut | 1 | "Locknut and washer assy. (flange to pinion)—3/4\"-20" (389546-S100 / MM-170-A). Wrench size NOT FOUND | "Tighten the pinion nut to a minimum torque of 217 N·m (160 ft-lbs)" then continue until bearing preload is met | Preload (rotating torque, with oil seal): original bearings ".9-1.5 N·m [8-14 in-lbs]"; new bearings "1.8-3.3 N·m [16-29 in-lbs]". "Under no circumstances should the pinion nut be backed off to reduce preload." New nut and new collapsible spacer if preload is exceeded. Hold flange with tool T57T-4851-B; flange puller T70P-4221-A. Source 2 prints different numbers (conflict 3) | 1 (steps 4, 13, spec table), 3, 12 | A |
| Driveshaft to axle companion flange (half-round flange, U-bolt type) | NOT FOUND (U-bolts and nuts; count not printed in any source read) | Thread NOT FOUND for this truck. Chilton's general list pairs "5/16 in.-18: 15 ft. lbs." (also "3/8 in.-18: 17-26 ft. lbs.", "7/16 in.-20: 30-40 ft. lbs.") without saying which the F-150 uses | "Tighten attaching bolts and nuts to 9-20 N·m (7-15 ft-lbs)" (source 1); "Half-Round Companion Flange-F-150 and Bronco 10-20 [N·m] / 8-15 [ft-lb]" (source 11); "Torque the U-bolt nuts to 15 ft. lbs." (source 12); "Driveshaft-to-front and rear axle U-bolts 96 to 180 in-lbs" (source 13) | Mark driveshaft and flange before separating. Flange is "E6TZ 4851-A Flange assy. (universal joint)—axle end, 1330 size". Do NOT use the "(70-95) 95-128" figure: source 11 assigns it to the "Circular Companion Flange — E-Series" (conflict 4) | 1 (step 38), 3, 11, 12, 13 | A / B |
| Brake backing plate to axle housing flange | 8 (4 per side) | "BOLT (CARRIER PLATE) – 3/8\"-20 x 1 3/16\" – r/b 387997-S" (D8AZ 2248-A, qty 8); the replacement 387997-S is described as "bolt (plate to axle)-3/8\"-24 x 1 11/32\"" with nut 385696-S100 "3/8\"-24" (see conflict 9). Wrench size NOT FOUND | "28-54 N·m (20-40 ft-lbs) for F-150" (source 1); "Brake Backing Plate Nuts F-150 (20-40) 28-54" (source 2) | "Remove the four retaining nuts from each backing plate". "(no gaskets required)" | 1 (steps 24, 46), 2, 6, 11 | A |
| Axle vent fitting (also clamps the brake junction block to the housing) | 1 | MPC 4022 list row as printed: "80/88 E-F100/350 — Sterling rear axle 'Before 1/88' — E7TZ 4022-A — 7/16\"-20 x 2 1/32\"". The row does not name the 8.8 explicitly | NOT FOUND ("Hand start the vent fitting and tighten.") | "Insert the vent fitting into the hydraulic junction block and position the assembly over the housing vent hole." | 1 (step 45), 9 | A for layout; thread row application unconfirmed |

### 1.2 Rear axle data (non-fastener)

| Item | Value (as printed) | Source # | Confidence |
|---|---|---|---|
| Axle type | "cast center section with two steel tube assemblies and a stamped rear cover"; semi-floating; hypoid; overhung pinion on two opposed tapered roller bearings with collapsible spacer; "Rear Axle ... Ford 3750 ... 8.8 in ... Semi-Floating ... Cast Center ... cover Bolted ... wheel bearings Straight Roller ... differential 2-Pinion" | 1, 11 | A / B |
| Catalog identity | "F100/150 – 83/ – Ford – WDR Non-Locking – 3.75M – 8.8\" R/G – Illus 9 – Parts List 236" (locking version WFL, list 238). Same chart also lists F100/150 80/86 with the Ford 9 in ring gear axle (WDM) | 3 | A |
| Cover seal | "The cover uses a silicone sealant as a gasket." MPC: "4036 Gasket (cover to housing)–use D6AZ 19562-BA". Bead: "1/8\" TO 3/16\" WIDE CONTINUOUS BEAD" of Silicone Rubber D6AZ-19562-B on "the carrier casting face inside the cover bolt holes" | 1, 3 | A |
| Lubricant | "Hypoid Gear Lubricant (SAE 90) E0AZ-19580-A (ESP-M2C154-A)"; owner-guide table: "Ford Conventional & Traction-Lok Rear Axles (F-150) – Hypoid Gear Lubricant – E0AZ-19580-A – ESP-M2C154-A" | 1, 5 | A |
| Capacity | "F-150-250, E-250 – All [engines] – 8.8 Inch Ring Gear – 5.5 [U.S. pints] – 6.8 [Imperial pints, as printed] – 2.6 [liters]". Corroborated: "Ford w/8.8\" ring gear 5.5 Pint (US)" (11); "Ford 8.8 and 9.0 ... 5.5" U.S. pints (13). An older general table prints "Ford, All 6.5 U.S. pts" (conflict 2) | 2, 11, 13, 4 | A |
| Fill level | "until the lubricant level reaches the bottom of the filler hole with the axle in the running position". Chilton prints 1/2 in below the hole (conflict 7) | 1, 12 | A |
| Friction modifier | Only for Traction-Lok: "Add 4 ounces of EST-M2C118-A (friction modifier Part No. C8AZ-19B546-A)". Not applicable to the open differential | 2, 5 | A |
| Ring gear / pinion backlash | "0.008 inch to 0.015 inch (0.012-0.015 inch preferred)"; max backlash variation between teeth 0.004 in | 1, 2, 11 | A |
| Ring gear backface runout | "should be under 0.004 inch" (source 1 text); differential case flange runout "Max. 0.003 inch" (source 1 steps 20, 23) | 1 | A |
| Differential bearing shims | Start with "a 0.265 inch shim on left side"; after backlash is set "Increase both left and right shim sizes by 0.006 inch" for bearing preload. Service shims D9AZ 4067 from .241 in to .307 in | 1 (steps 19, 32), 3 | A |
| Thrust washers | Side gear and pinion gear thrust washer thickness 0.030-0.032 in. Pinion washer "3/4\" I.D. x 1 1/2\" O.D."; side gear washer "1 25/32\" I.D. x 2 27/32\" O.D." | 2, 11, 3 | A |
| Companion flange radial runout | "0.010 T.I.R." (source 2) vs "0.012 TIR" (source 11) | 2, 11 | A / B (minor conflict) |
| Axle shaft spline count | 31 splines, 5 stud holes, Ford design, for both shafts of the standard 1983-86 8.8 (E3TZ 4234-D and -E). Every shaft named in Parts List 236 is printed as 31-spline in the chart. See conflict 8 | 3 (Size Identification Chart, group 4234) | A |
| Axle shaft part numbers and chart dimensions | R.H. E3TZ 4234-D: A 31 1/16 in, B 1 5/16 in, C 7 1/16 in, D 2 3/4 in. L.H. E3TZ 4234-E: A 33 7/32 in, B 1 5/16, C 7 1/16, D 2 3/4. Both "use with axle #WDR-A,B,C,C1,D,D1,F,G,800A,804P,806A,808A,810P". Tags WDR-J, 364A, 364B use different shafts (E4TZ 4234-B / -C). The chart is "Listed by Dimension 'A'"; the meaning of B, C, D is defined only by a drawing that was not legible enough to transcribe, so they are given as printed | 3 | A |
| Axle shaft retention | "Semi-Floating Axle Shafts are held in the Housing by C-washer locks positioned in a slot on the Axle Shaft Splined End ... fit into a machined recess in the differential side gears". MPC: qty 2 "'U' washer (axle shaft retaining)" C7AZ 4N237-A; qty 2 "'O' ring (axle shaft)" C7AZ 4A332-A. "A rubber O-ring is used to hold the C-lock in position on the axle shaft." | 1, 3 | A |
| Ratio identification tags (factory table, 1985-86 edition) | 364A 3.55:1; 800A 2.47:1; 806A 3.08:1; 808A 3.55:1; 804P 3.08:1; 810P 3.55:1. All 8.8 in, type C2 ("Conventional Differential with two pinion gears") | 1 (page 15-08-21), 11 | A |
| Ring and pinion sets catalogued for the 1983-86 8.8 | 2.47, 2.73, 3.08, 3.55, 3.73 ("3.73 ratio–r/b F37Z 4209-A") | 3 | A |
| Door-label axle codes (3.75M Ford, non-locking) | 17 = 81/86 2.47; 18 = 83/ 3.08; 19 = 83/ 3.55; 26 = 83/87 3.55; 15 = 83 2.73. Limited slip H8 = 83/86 3.08, H9 = 83/ 3.55. Codes 14 (3.00), 16 (3.50), 13 (4.11) are 9 in axle ratios | 10 | A |
| Ratios offered with 4.9L 4x4 in 1986 | NOT FOUND | — | — |

### 1.3 Open (conventional) differential and carrier parts list

Counts from MPC Parts List 236 (source 3) and the factory disassembled view (source 1). Basic part numbers in parentheses.

| Part | Qty | Notes | Source # | Confidence |
|---|---|---|---|---|
| Housing assembly (4010) | 1 | E3TZ 4010-W for the 800A/804P/806A/808A/810P and WDR tags "From 4/83 – 1983/86"; includes 1177 seals, 1225 bearings, 4033 cover, 4346 bolts. Note printed in the list: "When installing vent – install vent on L.H. tube of housing" | 3 | A |
| Stamped cover (4033) | 1 | E3AZ 4033-A | 3 | A |
| Cover bolts (4346) | 10 | see 1.1 | 3 | A |
| Filler plug | 1 | magnetic, 1/2"-14 | 3 | A |
| Differential case (4204) | 1 | one piece, two openings (source 1 description) | 1, 3 | A |
| Ring gear and pinion set (4209) | 1 set | | 3 | A |
| Ring gear bolts (4216) | 10 | see 1.1 | 3 | A |
| Differential pinion shaft (4211) | 1 | kit E9AZ 4211-A (1983/86) "Consists of 1-C9AW 4211-A Shaft, 1-D8BZ 4241-B Lock pin, 1-305105-S Roll pin" (roll pin "1/4\" x 1 3/8\"") | 3 | A |
| Pinion shaft lock bolt / pin (4241) | 1 | see 1.1 | 1, 3 | A |
| Differential pinion gears (4215) | 2 | kit E3TZ 4215-A = 2 pinions + 2 washers. Installed "180 degrees apart" | 1, 3 | A |
| Pinion gear thrust washers (4230) | 2 | D0AZ 4230-B | 3 | A |
| Side gears (4236) | 2 | kit E3TZ 4236-A = 2 gears + 2 washers | 3 | A |
| Side gear thrust washers (4228) | 2 | C9OZ 4228-B | 3 | A |
| Axle shaft C-locks ("U" washers, 4N237) | 2 | | 3 | A |
| Axle shaft O-rings (4A332) | 2 | under the C-lock in the shaft groove | 1, 3 | A |
| Differential bearing cone and roller (4221) | 2 | B7A 4221-B, "#LM603049" | 3 | A |
| Differential bearing cup (4222) | 2 | D9AZ 4222-A, "#LM603012" | 3 | A |
| Differential bearing shims (4067) | as required | one stack each side between cup and housing | 1, 3 | A |
| Bearing caps and bolts | 2 caps, 4 bolts | part of housing 4010 | 1, 3 | A |
| Pinion bearings | 1 front, 1 rear | front #M88048 / cup #M88010; rear #M802048 / cup #M802011 | 3 | A |
| Collapsible spacer (4662) | 1 | B7A 4662-A | 3 | A |
| Pinion locating shim | 1 | nominal 0.030 in; available 0.021-0.037 in steps of 0.001 in | 2, 11 | A |
| Oil slinger (4670), pinion seal (4676), companion flange (4851), pinion nut | 1 each | | 1, 3 | A |
| Axle shafts (4234) | 2 | see 1.2 | 3 | A |
| Wheel bearings (1225) and axle seals (1177) | 2 each | bearing and seal come out "as a unit" with slide hammer T50T-100-A and remover T83T-1225-A | 1, 3 | A |
| Anti-lock speed sensor ring (4B409) | 0 on 1986 | MPC lists "Ring (differential speed sensor) ... 108 teeth" only for 1987-on axle tags (804S, 806D, 808D, 810S, 812D, 814P, 836A, 838A, 844A) | 3 | A |

### 1.4 Rear drum brakes

| Item | Value (as printed) | Source # | Confidence |
|---|---|---|---|
| Brake size | "F150 – 80/ – 3.75M – 11 x 2 1/4 – H[ydraulic]"; "brake size shown is the inside diameter of the brake drum and the width of the related brake shoe lining". Parts list title: "11 x 2 1/4-BENDIX HYDRAULIC BRAKE" | 6 | A |
| Drum diameter and limit | 1986 "Bronco, F-150 (4 x 4)": Original Inside Diameter 11.03; Maximum Machine Diameter 11.09; Max. Wear Limit column blank. Source 11: "Inside Diameter 11.031 Inch" | 12, 11 | B |
| Drum width | NOT FOUND (only the 2 1/4 in lining width is printed) | — | — |
| Lining minimum | Chilton rear: "1/32 inch within rivet"; Haynes: "1/16 inch above rivet head or metal shoe" | 12, 13 | B (conflict, minor) |
| Wheel cylinder | R.H. D1AZ 2261-A "15/16\" dia.", L.H. D1AZ 2262-A (1 in only for 1984 trucks built before 10/83). Bleeder screw 8M 2208-A, 1 per cylinder | 6 | A |
| Drum retention | Drum slides over the axle flange studs and is held by push-on spring retainers: "Install the brake drums and attaching shake-proof retainers" (1); "Remove the spring retaining nuts and remove the brake drum" (11); exploded view labels "SPRING PUSH-ON NUT" (12). Number of retainers per drum NOT FOUND | 1, 11, 12 | A / B |
| Rear anti-lock (RABS) on 1986 | Not fitted. Evidence: MPC lists the differential speed sensor ring only for 1987-on axle tags (3); the 1985-86 factory disassembled view shows no sensor (1); "was first used by Ford in 1987 on F series trucks" (14) | 3, 1, 14 | A (indirect) / B |

Rear brake fasteners:

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Wheel cylinder to backing plate | 4 per vehicle (2 per side) | "42718-S7-8 (U-9)-bolt and lockwasher-5/16\"-18 x 1/2\"", listed directly under the 2261-2 cylinder assemblies. Wrench size NOT FOUND | "Wheel cylinder bolts to backing plate 10 to 20" ft-lbs (Haynes, 1980-95 general). Factory value NOT FOUND | Chilton says "Remove the wheel cylinder attaching bolt" (singular); MPC quantity is 4 per vehicle. Brake tube unscrews from the cylinder | 6, 13, 12 | A count and thread; B torque |
| Backing plate to axle flange | 8 (4 per side) | see table 1.1 | "20-40 ft-lbs" F-150 | removed only after the axle shaft is out | 1, 6 | A |
| Brake tube nut at wheel cylinder, bleeder screw | 1 each per side | NOT FOUND | NOT FOUND | | — | — |

One-side hardware list (MPC Parts List No. 2 prints quantities per vehicle; halved here, source 6, confidence A; illustration P-16378 shows the layout):

| Part (basic no.) | Per side | Notes as printed |
|---|---|---|
| Carrier (backing) plate (2211 R.H. / 2212 L.H.) | 1 | E5TZ 2211-B / 2212-B |
| Wheel cylinder (2261 R.H. / 2262 L.H.) | 1 | with 1 bleeder screw; 2 bolts and lockwashers |
| Primary and secondary shoe (2200 kit) | 1 each | kit E5TZ 2200-A (85/86 "From 11/84") |
| Anchor pin plate (2028) | 1 | D7TZ 2028-B |
| Retracting spring, primary shoe (2036) | 1 | "primary-red" C0MM 2036-A |
| Retracting spring, secondary shoe (2035) | 1 | "secondary-black" C0MM 2035-A |
| Link, brake cylinder to shoe (2042) | 2 | C6TZ 2042-G |
| Hold-down pin (2069) | 2 | E4TZ 2069-A |
| Hold-down spring (2068) | 2 | D9AZ 2068-A (84/) |
| Hold-down cup/washer (2066) | 4 | B7A 2066-A |
| Adjusting screw assembly (2041) | 1 | side-specific: C1AZ 2041-C R.H. / 2041-D L.H. Socket is stamped R or L; pivot nut has two lines for R.H., one for L.H. (source 11) |
| Adjusting screw spring (2049) | 1 | "blue" C1SS 2049-A |
| Adjusting lever kit (2A176) | 1 | C8TZ 2A176-F, "includes cable 2A178 and cable guide 2A179"; lever stamped R or L (source 11) |
| Parking brake operating lever (2A637 R.H. / 2A638 L.H.) | 1 | on the secondary shoe |
| Parking lever pin retainer (2106) | 1 | 91A 2106 |
| Spring washer 3/8 in (351467-S) | 1 | anti-rattle, at parking lever pin |
| Flat washers (371617-S and 372583-SMR) | 1 each | exact positions not transcribed |
| Parking brake link / strut (2A642) | 1 | "Link (parking lever to primary shoe)" D4VY 2A642-A/B |
| Parking brake link spring (2A601) | 1 | D1AZ 2A601-A |
| Retainer, parking brake link spring (2A787) | 1 | C4UZ 2A787-B |
| Adjusting hole cover (2092) | 1 | 8A 2092, in backing plate |

### 1.5 Rear suspension fasteners

Factory Section 14-31 (which source 1 points to for these torques) and TSB 81-2-25 were not accessible. All torques below are Chilton/Haynes/repair-database values, confidence B.

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Spring-to-axle U-bolt nuts | 8 (2 U-bolts and 4 nuts per side) | U-bolt 5705; nut N620484-S (AM-5-VP). Thread and wrench size NOT FOUND | "1984-86 Bronco/F-150, F-250 under 8500 GVW 75-115 ft. lbs. 102-156 Nm" (12); "75-115 ft. lbs. on 1984-87 models exc. F-250 4x2 chassis cab and E series" (11); Haynes prints "75 to 100" (conflict 10) | Snug first; final torque with the truck on the ground. Order: "tighten the U-bolt nuts, the front spring nut and bolt and the rear shackle bolts and nuts" (13) | 7, 11, 12, 13 | A count; B torque |
| Spring front eye to front hanger | 2 (1 bolt and nut per side) | Bolt N601526-S (AB-165-H), nut N800237-S (AM-5-VS) on the illustration; shackle-kit list gives N601526-S2 bolt with N620485-S2 nut. Thread NOT FOUND | "Spring-to-front hanger 1982-86: F-150 2wd 75-115 ft. lbs.; All others 150-200 ft. lbs. 204-272 Nm" (12) so 4x4 = 150-200; Haynes "F150, F250, F350 (4WDs) 150 to 210" (conflict 11) | bushing 5781 in spring eye | 7, 12, 13 | A count; B torque |
| Shackle to spring rear eye | 2 (1 per side) | Bolt N606109-S (AB-120-P), nut N620484-S. Thread NOT FOUND | "Spring-to-rear hanger 1984-86 All exc. 2wd F-250/350 Chassis Cab 75-115 ft. lbs. 102-156 Nm" (12); "Spring-to-rear shackle ... 75 to 115" (13) | "install the upper shackle-to-spring nut and bolt with the bolt head facing outward" (12, 13) | 7, 12, 13 | A count; B torque |
| Shackle to rear frame bracket | 2 (1 per side) | same bolt and nut numbers as above (kit: "2 N606109-S2 bolt, 2 N620484-S2 nut" per shackle) | "Rear spring shackle-to-frame All exc. 2wd F-250/350 Chassis Cab 75-115 ft. lbs. 102-156 Nm" (12); "Rear shackle-to-shackle bracket ... 75 to 115" (13) | | 7, 12, 13 | A count; B torque |
| Shock absorber lower (to axle bracket) | 2 (1 bolt and nut per side) | Bolt N605704-S (AB-156-E), nut N800077-S (AM-5-VJ). Thread NOT FOUND | "Shock absorber lower end 1976-86 40-60 ft. lbs. 54-82 Nm" (12); "40-64 ft. lbs. on all other models" (11); Haynes "Lower shock mount 52 to 74" (conflict 12) | | 7, 11, 12, 13 | B |
| Shock absorber upper (to frame bracket 18169) | 2 (1 nut per side) | Stud-type upper mount: washer 18040 and nut N620469-S (AM-12-M). Thread NOT FOUND | "Shock absorber upper end 1981-86 All 40-65 ft. lbs. 54-88 Nm" (12); Haynes "Upper shock mount 40 to 60" | "Remove the securing nut from the upper mounting stud" (13) | 7, 12, 13 | B |
| Auxiliary spring frame bracket (5700) bolts | NOT FOUND | Bolt N801176-S (AB-187-GG), nut N800077-S. The hosting site annotates the bolt as "M10 x 1.5 x 30 or 35 hex flange head"; that is the site owner's note, not Ford print | NOT FOUND | | 7 | A part numbers; C size |
| Axle bumper (4730) to frame | NOT FOUND | nut N800077-S | "Axle bumper-to-frame 20-30 ft. lbs. 27-41 Nm" | | 7, 12 | B |
| Front hanger bracket (5775) to frame | NOT FOUND | Illustration shows bolt 58654-S (B-104-A), nut 34988-S (M-89-EA), washer 380079-S. Whether the factory attachment on this truck is rivets or bolts NOT FOUND | NOT FOUND | | 7 | A part numbers only |

### 1.6 Wheels and tires

| Item | Qty | Thread/size & head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Wheel lug nuts | 5 per wheel | "5 LUG WHEEL 1/2-20". Hex size NOT FOUND | "135 Nm (100 lb ft)" (11); "Wheel lug nuts 1/2-inch nut 100" ft-lbs (13) | Star pattern per Chilton Fig. 1 "5 LUG WHEEL – TIGHTEN LUG NUTS IN THIS SEQUENCE": 1 top, 2 lower right, 3 upper left, 4 upper right, 5 lower left. "Make sure that the coned ends face inward." Threads clean and dry (11). Snug in criss-cross, final torque on the ground | 11, 12, 13 | B |

| Item | Value (as printed) | Source # | Confidence |
|---|---|---|---|
| 1986 F150 wheel (service catalog) | "15 x 6.0 – 5 [holes] – 5.50 [bolt circle, inches] – E7TZ 1015-C – [type] 1 – F150". Type 1 is drawn as a plain steel disc wheel with four slots. Other 1986 F150 wheels listed: 15 x 7.0 Type 5 "bright argent" (E7TZ 1015-B) and "spoke type-white" (E0TZ 1015-B). The chart does not split 4x2 / 4x4 | 8 | A |
| Bolt pattern | 5 holes on a 5.50 in bolt circle | 8 | A |
| Standard tire, 1986 F-150 4x4 | "The standard tire size for the 1986 Ford F-150 4x4 is 15\" P235/75R15." Retailer fitment database only; no factory document was reachable. Use the truck's door-jamb certification label as the authority | 15 | C |
| Wheel offset, centre bore, stud length | NOT FOUND | — | — |

---

## 2. Geometry & layout facts

Axle housing and differential (sources 1, 3; confidence A unless noted):

- Cast centre section (carrier) with two steel axle tubes pressed in, and a stamped steel rear cover held by 10 bolts. No drain plug.
- Filler plug is in the carrier casting, not the cover. Factory illustration E4721-1A labels "FILLER HOLE" on the front (pinion-side) face of the casting beside the pinion nose. Which side of the pinion (left/right) was not recorded: NOT FOUND.
- Differential case is one piece with two openings; the pinion shaft passes through the case and both pinion gears and is retained by one lock bolt threaded into the case.
- Bearing caps: two, each with two bolts, with a triangle cast in that points outboard. Shim packs sit between each differential bearing cup and the housing.
- Axle shafts: flanged outer end with 5 wheel studs; inner "button end" has the C-lock groove with an O-ring under the C-lock. C-locks seat in a counterbore in each side gear. L.H. shaft is the longer one (33 7/32 in vs 31 1/16 in for R.H., chart dimension A).
- Companion flange is the half-round (U-bolt) type, 1330 U-joint size, splined to the pinion and held by a 3/4"-20 locknut.
- Vent: a hollow vent fitting passes through the brake hydraulic junction block and threads into the housing vent hole, so the fitting holds the junction block to the axle. The parts list note says to install the vent "on L.H. tube of housing". The factory disassembled view labels a vent hose and "AXLE VENT ASSEMBLY (REMOTE)". The MPC vent illustration also shows a "W/O VENT VALVE" variant in which a plain bolt (43065-S) with washer 34793-S holds the junction block (source 9).
- Housing overall width, tube outside diameter, spring perch spacing: NOT FOUND.

Rear brake hydraulics (sources 1, 9; confidence A for layout):

- One flexible hose (2282) runs from the frame-side tube/bracket (clip 2814) down to a junction block on the axle housing. Two steel tubes (2269) run from the junction block along the axle tubes to the two wheel cylinders.
- Brake lines are held by retaining clips on the axle housing and carrier; on reassembly they are secured "with the retaining clips at the right hand axle tube and vent fitting through the junction block".
- For housing removal the factory procedure unbolts the junction block and backing plates and hangs them with the hydraulic lines still connected ("Do not open the hydraulic brake system lines").
- Hose and tube lengths, fitting sizes, exact routing and clip count: NOT FOUND.
- No RABS valve, sensor or wiring on a 1986 (see 1.4).

Rear suspension, from MPC illustration P-15560 "REAR SUSPENSION 1980/ F150/350, U150 – 4/W/D" (source 7; confidence A) unless noted:

- Spring-over-axle: the leaf spring (5560) sits on top of the axle tube. A spacer block ("5729 exc. F350") sits between spring and axle seat. Chilton: "A spacer is located between the spring and the axle on some applications to obtain a level ride position."
- Two U-bolts (5705) per side pass under the axle tube and up either side of the spring through the spring plate (5796) on top of the spring; four nuts per side on top.
- The spring centre (tie) bolt locates in a hole in the seat: "Position the spring on top of the axle with the spring center bolts centered in the hole provided in the seat" (source 12).
- Front of spring: fixed eye with bushing (5781) bolted into a frame hanger bracket (5775) with one bolt and nut.
- Rear of spring: shackle (5776) with bushing; one bolt through the spring eye and one through the rear frame bracket. Chilton and Haynes both call the spring-eye bolt the "upper shackle-to-spring" bolt.
- Auxiliary (overload) spring, "W/AUXILIARY SPRING" view: auxiliary spring (5588, "83/86 F150 – 4/W/D – E3TZ 5588-A – Qty 2") is stacked on top of the main spring pack with a spacer (5594) and is clamped by the same U-bolts under the plate (5796). Its ends are not attached; they sit under frame-mounted brackets (5700) that carry pads (5783). Bracket 4A171 is also called out. Interpretation (not printed): the ends contact the pads only when the main spring deflects under load.
- Removal note in both manuals: when the U-bolts come off, "Remove the auxiliary spring and spacer, if so equipped."
- Shock absorber (18125): lower end bolts to a bracket on the axle housing (bolt and nut); upper end is a stud through frame bracket 18169 with washer and nut.
- Rubber axle bumper (4730) on the frame above the axle.
- Spring width: every rear spring row in the MPC size-chart excerpt viewed prints dimension A (width) = 3 in. The excerpt is not tied to this truck's part number, so treat 3 in as likely but confirm. Leaf count for this truck: NOT FOUND (chart rows range from 4 to 10 leaves by part number; the rear spring application chart was not accessible).
- Whether the two rear shocks are staggered (one ahead of, one behind the axle): NOT FOUND.

Wheels (source 8, A): 15 x 6.0 steel disc, 5 holes on 5.50 in circle. The brake drum mounts on the axle shaft flange and the wheel mounts against the drum: "Remove the locks securing the brake drums to the axle shaft flanges and remove the drums" (source 12); "Install the wheel and tire on each brake drum" (source 1).

---

## 3. Procedures

Step text is condensed from the cited source; quoted fragments are verbatim. Source numbers in brackets.

### 3.1 Differential cover removal and fluid service

Factory, source 1 (steps 8 and 40-42), with notes from 11 and 13.

1. Raise the vehicle and support it on safety stands. [1]
2. "Clean all dirt from the area of carrier cover with a wire brush and/or cloth." [1]
3. Put a drain pan under the housing. There is no drain plug: "Drain rear axle lubricant by REMOVING THE HOUSING COVER." Loosen the 10 cover bolts, let the oil drain, then remove bolts and cover. The ratio tag comes off with its cover bolt. [1, 11, 13]
4. Inspect before going further: wipe lubricant from the gears, rotate them, check teeth for scoring, wear, nicks and chips. [1]
5. "Clean the gasket mating surface of the rear axle carrier casting and cover." Surfaces must be clean and free of oil; cover the inside of the axle while cleaning. [1]
6. "Apply a new continuous bead of Silicone Rubber, D6AZ-19562-B ... to the carrier casting face inside the cover bolt holes." Bead 1/8 to 3/16 in wide. [1]
7. Install the cover within 15 minutes. Tighten the 10 bolts to 25-35 ft-lbs in a cross-wise pattern. [1]
8. Remove the filler plug. Add Hypoid Gear Lubricant SAE 90 (E0AZ-19580-A) "until the lubricant level reaches the bottom of the filler hole with the axle in the running position". Capacity 5.5 U.S. pints. [1, 2]
9. Install the filler plug. Torque is in conflict: 25-50 ft-lbs [1] or 15-30 ft-lbs [2, 11, 13].
10. "Lower vehicle and road test." [1]

### 3.2 Axle shaft removal and installation (C-clip)

Factory, source 1 (steps 8-10, 35-42); same sequence in 11, 12 and 13.

Removal:

1. Raise and support the vehicle; remove the wheel. Remove the push-on retainers and the brake drum. [1, 11]
2. Clean the cover area and drain the axle by removing the housing cover (3.1 steps 2-3). [1]
3. "Remove differential pinion shaft lock bolt and differential pinion shaft." Haynes tip: hold the case from turning with a large screwdriver between the housing and a ring gear bolt. [1, 13]
4. "Push the flanged end of the axle shafts toward the center of the vehicle and remove the C-lock from the button end of each axle shaft." Do not lose or damage the rubber O-ring in the shaft groove under the C-lock. [1]
5. "Remove the axle shaft from the housing, being careful not to damage the oil seal." [1]
6. If the shaft will be out for a while, Chilton adds: "Temporarily replace the shaft and lockbolt to retain the differential gears in position." [12]
7. Wheel bearing and seal (only if required): pull bearing and seal together with slide hammer T50T-100-A and remover T83T-1225-A hooked behind the bearing outer race. [1]

Installation:

8. New bearing: lubricate with axle lubricant and drive in with the bearing replacer; pack the seal lips with Multi-Purpose Long-Life Lubricant and install the seal with the seal replacer. [1]
9. Slide the shaft in without letting the splines touch the seal. Push it inward far enough to fit the C-lock. Check the O-ring is in the groove, fit the C-lock on the button end, then pull the shaft outward so the C-lock seats in the side gear counterbore. [1]
10. Position the two pinion gears and thrust washers 180 degrees apart on the side gears and turn the assembly until the gear bores line up with the pinion shaft holes in the case. [1]
11. Insert the pinion shaft, aligning its hole with the lock bolt hole. Apply Stud and Bearing Mount E0AZ-19554-B to the lock bolt threads; tighten to 15-30 ft-lbs. [1]
12. Install the brake drum and its retainers, then the wheel; lug nuts 100 lb-ft. [1, 11]
13. Reseal the cover and refill (3.1 steps 5-10). [1]

### 3.3 Differential case (carrier assembly) removal and installation

Factory, source 1 (steps 12-15, 17-34). Requires both axle shafts out (3.2).

Removal:

1. With the cover off, check ring gear backlash and backface runout with a dial indicator before disturbing anything: backlash 0.008-0.015 in, runout under 0.004 in. [1]
2. "Mark one differential bearing cap to help position the caps properly during assembly." Caps must not be swapped side to side; note the cast triangles point outboard. [1]
3. "Loosen the differential bearing cap bolts and bearing caps." [1]
4. "Pry the differential case, bearing cups and shims out until they are loose in the bearing caps. Remove the bearing caps and remove the differential assembly from the carrier." Put a wood block between the pry bar and the housing to protect the casting face. [1]
5. Ring gear, only if required: remove the 10 bolts and press the ring gear off the case or tap it off with a soft-faced hammer. [1]
6. Differential bearings, only if required: remove from the case with remover T70P-4221-A. [1]

Installation (condensed; pinion depth already set):

7. Press the ring gear on and tighten its bolts to 70-85 ft-lbs. [1]
8. Place the case assembly with bearings and cups in the carrier. Install a 0.265 in shim on the left side; fit the left cap finger tight. [1]
9. Fit progressively larger shims on the right until the largest goes in with slight drag; fit the right cap and tighten cap bolts to 70-85 ft-lbs. Rotate to check free rotation. [1]
10. Check backlash (0.008-0.015 in, 0.012-0.015 preferred). Correct by moving shim thickness from one side to the other. [1]
11. When backlash is right, increase both shim packs by 0.006 in for bearing preload; confirm the shims are fully seated and the assembly turns freely. [1]
12. Check the tooth contact pattern with marking compound; install caps (triangles outboard) at 70-85 ft-lbs and recheck backlash. [1]
13. Install axle shafts, pinion shaft and lock bolt, drums, wheels, cover and lubricant (3.2 and 3.1). [1]

Drive pinion removal (factory steps 1-7 and 16) is a separate job: mark driveshaft and flange, record pinion rotating torque with an inch-pound wrench, hold the flange with T57T-4851-B and remove the nut, pull the flange with T70P-4221-A, pry out the seal, then drive the pinion out rearward with a soft-faced hammer once the differential case is out. [1]

### 3.4 Rear brake shoe replacement (11 x 2 1/4 Bendix, self-adjusting)

Source 11 (repair database text for this exact year/model); hardware names per source 6. Confidence B.

Removal:

1. Raise and support; remove wheel and brake drum ("Remove the spring retaining nuts and remove the brake drum"). If the drum is stuck on the shoes, back off the adjuster through the backing-plate slot. [11]
2. Install a clamp over the wheel cylinder ends so the pistons cannot come out. [11, 12]
3. Pull the adjusting lever away from the adjusting screw and back the screw off.
4. Unhook the adjusting lever pivot hook from the secondary shoe web.
5. Remove the adjusting screw spring and the adjusting lever.
6. Remove the secondary shoe-to-anchor (retracting) spring, then the primary shoe-to-anchor spring.
7. Unhook the adjuster cable anchor and remove the anchor pin plate.
8. Remove the cable guide from the secondary shoe.
9. Remove the hold-down springs, cups and pins; remove both shoes with the adjusting screw, pivot nut and socket.
10. Remove the parking brake link (strut) and its spring; disconnect the parking brake cable from the parking lever.
11. Remove the parking brake lever from the secondary shoe (retaining clip and spring washer).

Installation:

12. Fit the parking brake lever to the new secondary shoe with the spring washer and retaining clip.
13. Lightly lubricate the shoe contact ledges on the backing plate.
14. Position the shoes on the backing plate and install hold-down pins, springs and cups.
15. Install the parking brake link, spring and washer; connect the parking brake cable to the lever.
16. Install the anchor pin plate, then the adjuster cable anchor over the anchor pin with the crimped side toward the backing plate.
17. Install the primary shoe-to-anchor spring.
18. Install the cable guide on the secondary shoe and route the cable in its groove.
19. Install the secondary shoe-to-anchor spring. Remove the wheel cylinder clamp.
20. Install the adjusting screw assembly, backed off 1/2 turn from fully closed, with the star wheel nearer the secondary shoe. Sides are not interchangeable: socket stamped R or L; pivot nut marked with two lines for R.H., one line for L.H.
21. Hook the cable into the adjusting lever (lever stamped R or L), install the adjusting screw spring, and engage the lever pivot hook in the secondary shoe web.
22. Install the drum and retainers and adjust the brakes. The source's adjustment text specifies backing the adjusting screw off "10-12 notches"; the full adjustment wording was not transcribed.
23. Install the wheel; lug nuts 100 lb-ft.

Wheel cylinder (source 11, 12, 13): remove drum, shoes and links; disconnect the brake tube; "Remove the brake cylinder retaining bolts and lockwashers"; reverse and bleed. Backing plate (source 11): comes off only "after the axle shaft has been removed".

### 3.5 Rear leaf spring removal and installation

Sources 12 (Chilton 1980-86 procedure) and 13 (Haynes); the factory 1985 shop manual spring section was not accessible. Confidence B.

Removal:

1. Raise the vehicle by the frame "until the weight is off the rear spring" with the tire still touching the ground; support the frame on stands. [12, 13]
2. Remove the nuts from the spring U-bolts and drive the U-bolts from the U-bolt plate. Haynes photo caption: "Remove the four U-bolt nuts". [12, 13]
3. "Remove the auxiliary spring and spacer, if so equipped." On 4WD, also remove the ride-height spacer between spring and axle. [12, 13]
4. Remove the spring-to-bracket nut at the front of the spring and drive the bolt out of the eye bushing (soft brass drift if the bolt is to be reused). [12, 13]
5. Remove the upper and lower shackle nuts and bolts (Haynes: hold the nut with a back-up wrench); remove the spring and shackle from the rear bracket. [12, 13]
6. Lower the spring out. Replace worn eye bushings (press job). [12, 13]

Installation:

7. Position the rear of the spring in the shackle and install the upper shackle-to-spring bolt and nut with the bolt head facing outward; finger tight. [12, 13]
8. Position the front eye in the front bracket; install bolt and nut finger tight. [12, 13]
9. Position the shackle in the rear bracket; install bolt and nut. [12, 13]
10. On 4WD install the ride-height spacer; seat the spring on the axle "with the spring center bolts centered in the hole provided in the seat". [12, 13]
11. Install the auxiliary spring and spacer if equipped. [12, 13]
12. Install the U-bolts, U-bolt plate and nuts finger tight. [12, 13]
13. Lower the truck to the ground, then tighten in this order: U-bolt nuts, front spring bolt and nut, rear shackle bolts and nuts. Values in table 1.5. [13]

Rear shock (sources 11, 13): remove the lower nut and bolt and swing the shock free of the axle bracket; remove the upper nut from the mounting stud and withdraw the shock. Reverse to install.

### 3.6 Complete rear axle assembly removal

Two versions exist. The factory text (source 1, steps 24-29) removes the axle HOUSING after the shafts are out and leaves the brakes hanging on the truck with the hydraulics closed. Haynes (source 13) gives the same job as a single list.

Factory sequence [1], preceded by the prerequisite steps from the same section:

1. Raise the vehicle on safety stands; remove rear wheels and brake drums.
2. Mark the driveshaft and axle companion flange; disconnect the driveshaft at the flange and remove it. (For this 4x4 the front of the rear driveshaft is at the transfer case; that end is not covered by this source.)
3. Drain by removing the cover; remove the pinion shaft lock bolt and pinion shaft; remove C-locks; pull both axle shafts (3.2).
4. "Remove the four retaining nuts from each backing plate and wire the backing plate to the underbody."
5. "Disconnect the vent hose from the vent and the vent from the rear axle housing." The vent is what secures the brake junction block to the housing.
6. "Disengage the brake line from the clips that retain the line to the axle housing and carrier."
7. "Remove the hydraulic brake junction block from the axle housing. Do not open the hydraulic brake system lines."
8. "Support the rear axle housing on a jack, and then remove the U-bolt nuts. Remove the U-bolts and plates." (On this truck also the auxiliary spring and spacers, per 3.5.)
9. "Disconnect the shock absorber lower bolts from the mounting brackets on the axle housing. Remove the housing from the vehicle."

Installation [1]: raise the housing so the U-bolt plates can be installed; U-bolt and shock torques per table 1.5; insert the vent fitting through the junction block into the housing vent hole and tighten; clip the brake lines; install backing plates (no gaskets), 20-40 ft-lbs; then shafts, drums, driveshaft (7-15 ft-lbs at the flange), cover and lubricant.

Haynes version [13], "Rear axle assembly - removal and installation": chock front wheels and support the rear frame on stands; remove wheels, drums and axleshafts; remove the driveshaft; disconnect the lower shock ends (and stabilizer bar if fitted); remove the brake vent tube from the junction and clamp; unclip the brake lines without disconnecting fittings; remove shoes and backing plates and wire them up; support the axle on a floor jack and remove the U-bolt nuts and plates; lower the axle and withdraw it from the rear of the vehicle.

Removal as one unit with brakes attached (opening the hydraulic hose and parking brake cables) is not described in any source read: NOT FOUND.

---

## 4. Conflicts between sources

1. **Filler plug torque.** Factory 8.8 section text, step 42: "Install the filler plug and tighten to 34-67 N·m (25-50 ft-lbs)" (source 1, pages revised Aug. 85). Factory Traction-Lok section spec table: "Oil Filler Plug (15-30) 20-40" (source 2, edition year not printed). Source 11 table: "Oil Filler Plug 20-40 / 15-30". Haynes: "Differential fill plug, Conventional 15 to 30". Three sources say 15-30; the one closest in date to the truck says 25-50. The ranges overlap at 25-30 ft-lbs.
2. **Lubricant capacity.** 5.5 U.S. pints for the 8.8 (sources 2, 11, 13) vs "Ford, All 6.5 U.S. pts / 5.4 Imp / 3 L" in the older general section 15-01 table (source 4), which predates or does not distinguish the 8.8. Source 2 itself prints an Imperial figure of 6.8 next to 5.5 U.S. and 2.6 L, which is not arithmetically consistent; recorded as printed. Fill-to-level governs.
3. **Pinion nut minimum torque and new-bearing preload.** Source 1 (Aug. 85): 160 ft-lbs / 217 N·m minimum; new bearings 16-29 in-lbs (1.8-3.3 N·m). Source 2 (older tag codes WFL/WFS): "(140) 190" minimum; new bearings "(17-27) 2.0-3.0". Source 11: 160 ft-lbs with new bearings 17-27 in-lbs, used ".9-1.6 N·m / 8-14". Chilton: "at least 160 ft. lbs."; "8-14 inch lbs. for used bearings; 16-29 inch lbs. for new bearings". Used-bearing value 8-14 in-lbs is agreed by all.
4. **Driveshaft to companion flange.** Half-round flange: 7-15 ft-lbs (source 1), 8-15 ft-lbs (source 11), 15 ft-lbs (Chilton), 96-180 in-lbs (Haynes). Source 2's table prints only "Driveshaft to Axle Companion Flange (70-95) 95-128", which source 11 identifies as the E-Series circular flange. Haynes also lists "U-joint adapter-to-rear axle bolt and nut 60 to 70" and "Driveshaft U-joint-to-rear yoke bolt 90 to 110" for other joint types.
5. **Pinion shaft lock bolt.** 15-30 ft-lbs (sources 1, 2, 11, 13) vs Chilton "Tighten to 15-22 ft. lbs" (in a combined 8.8 / 10.25 procedure).
6. **Bearing cap bolts.** 70-85 ft-lbs (sources 1, 2, 11 table) vs source 11 overhaul text "70---80 ft. lbs."
7. **Fill level.** Bottom of filler hole (source 1) vs Chilton "1/2 in. (12.7mm) below the filler hole".
8. **Axle spline count.** The brief for this project assumed 28 splines for 1986. The Ford Master Parts Catalog size chart prints 31 splines for E3TZ 4234-D and -E (the R.H. and L.H. shafts for the 1983-86 8.8 with tags WDR-A through G, 800A, 804P, 806A, 808A, 810P), and 31 for the alternate E4TZ 4234-B/-C shafts. The 28-spline rows in the same chart are other part numbers not assigned to this axle list. No source read supports 28 splines for this truck.
9. **Backing plate bolt thread.** Parts List No. 2 prints D8AZ 2248-A as "3/8\"-20 x 1 3/16\"" and says it is replaced by 387997-S, which List No. 1 describes as "3/8\"-24 x 1 11/32\"" with a "3/8\"-24" nut. 3/8-20 is probably a catalog misprint; measure the truck.
10. **U-bolt nut torque.** Chilton 1984-86 row and source 11: 75-115 ft-lbs. Haynes (one row for all years 1980-95): 75-100, which matches Chilton's 1982-83 row ("75-100 ft. lbs. 102-136 Nm"). The 1986-specific value is 75-115.
11. **Spring front eye bolt, 4x4.** Chilton 1982-86 "All others 150-200 ft. lbs." vs Haynes "F150, F250, F350 (4WDs) 150 to 210".
12. **Shock lower mount.** Chilton 40-60 ft-lbs, source 11 40-64 ft-lbs, Haynes 52-74 ft-lbs. Upper: Chilton 40-65 (1981-86), Haynes 40-60.
13. **Wheel cylinder attachment count.** MPC quantity 4 per vehicle (2 per cylinder) vs Chilton's singular "attaching bolt".
14. **Companion flange runout.** 0.010 in T.I.R. (source 2) vs 0.012 in TIR (source 11).
15. **Vintage of source 11 tables.** Its 8.8 identification table lists 1987-on tags (720C, 724S, 730D, 804S, 806D ...) and its overhaul text mentions "Models w/anti-lock brakes", so some of its content comes from a later Ford manual than 1986. Chilton's 8.8 exploded views likewise carry anti-lock sensor labels from a later illustration. Neither means a 1986 truck has RABS.
16. **Tire size.** Retailer databases give P235/75R15 as "standard" for the 1986 F-150 4x4; these databases often list an optional size. Not confirmed by any Ford document.

---

## 5. NOT FOUND / unverified

Not found in any source read:

- Wrench / socket sizes for every fastener in this file (cover bolts, filler plug drive, ring gear bolts, bearing cap bolts, pinion shaft lock bolt, pinion nut, backing plate nuts, wheel cylinder bolts, U-bolt nuts, spring eye and shackle bolts, shock fasteners, lug nuts). None of the sources prints head sizes.
- Thread sizes for: pinion shaft lock bolt, driveshaft flange U-bolts (for this truck), spring U-bolts, spring eye and shackle bolts, shock fasteners, hanger-to-frame fasteners. Only Ford standard-part numbers were found (table 1.5).
- Count of driveshaft U-bolts/nuts at the axle flange, and anything about the transfer-case end of the rear driveshaft.
- Axle ratios offered with the 4.9L 4x4 in 1986, and this truck's ratio (read the axle tag or door-label axle code; decode with tables in 1.2).
- Axle housing width (flange to flange or wheel-mounting-surface to surface), axle tube outside diameter, spring perch centre distance, pinion offset.
- Left/right position of the filler plug on the carrier front face; exact vent location along the L.H. tube.
- Number of leaves and leaf thicknesses in this truck's main rear spring; this truck's spring code. Spring width is 3 in on all chart rows viewed but not tied to the truck.
- Whether rear shocks are staggered.
- Whether the spring hangers are riveted or bolted to the frame on this truck.
- Brake drum overall width, number of drum push-on retainers, brake tube and hose sizes and lengths, parking brake cable routing at the backing plate.
- Factory torque for wheel cylinder bolts and for the axle vent fitting.
- Factory (Ford-printed) rear suspension torques: Section 14-31 and TSB 81-2-25 exist but were not accessible; values in 1.5 are Chilton/Haynes/repair-database.
- Factory standard tire size, wheel offset, lug nut hex size.
- A one-piece "axle with brakes attached" removal procedure.

Documents known to exist but not accessible (OneDrive embeds on the hosting site; direct download was blocked, and no workaround was attempted):

- 1985 Ford shop manual rear spring section and Section 14-31 Rear Suspension — Leaf Springs (page: https://www.garysgaragemahal.com/rear-springs.html)
- Rear spring model application chart (same page)
- TSB 81-2-25 "Rear suspension torque specs" (https://www.garysgaragemahal.com/81-2-25-rear-suspension-torque-specs.html)
- TSB 83-23-17 "8.8 rear axle vent" and TSB 83-3-23 "Axle lubricant drain and refill"
- 1986 Owner Guide (https://www.garysgaragemahal.com/1986-owner-guide.html), 1986 Rapid-Spec price list, 1984 Light Truck Data Book, Dimensions and Weights
- Shop manual wheel and tire sections 11-01 / 11-02 and drum brake section

Commonly quoted, unverified (general knowledge; NO consulted source confirms these; do not model from them without measuring):

- Cover bolts take a 1/2 in wrench; filler plug has a 3/8 in square drive recess.
- F-150 8.8 housing is often quoted at about 65.25 in between wheel mounting surfaces with 3.25 in diameter axle tubes.
- Base F-150 4x4 tires of this era are often quoted as P215/75R15SL with P235/75R15XL optional (this disagrees with the retailer figure in 1.6).

---

## 6. Sources

1. **Ford Truck Shop Manual, Section 15-08 "Integral Carrier Axle — 8.8 Inch Ring Gear"**, pages 15-08-1 to 15-08-21. Factory service manual. Header: "APPLIES TO E-250 — E-350, F-150 — F-250 AND BRONCO (4x2)"; page 15-08-5 footer "REV: AUG. 85" (1986 model-year era). Scanned pages without text layer; read by rendering and OCR, key pages checked by eye. PDF pages 164-184 of https://bullnose-enthusiasts.s3-accelerate.amazonaws.com/Complete+Bullnose+Ford+Rear+Axles+-+Medium+Optimization.pdf (linked from https://www.garysgaragemahal.com/rear-axles--differentials.html). Collection covers 1980-86.
2. **Ford Truck Shop Manual, Section 15-41 "Traction-Lok Differential — Ford"**, pages 15-41-1 to 15-41-8, "APPLIES TO VEHICLES EQUIPPED WITH 8.8 INCH RING GEAR AXLE". Factory service manual; edition year not printed on the pages (identification tags WFL-B to WFS-B, which differ from source 1's 800-series tags, so probably an earlier edition). Contains the only full factory torque table and the capacity table found. Same PDF as source 1, pages 185-192.
3. **Ford Master Parts Catalog, 1980/89 Light Truck (Final Issue, March 1994)**: Section 40 rear axle application chart; Parts List No. 236 (Ford WDR non-locking 8.8); Illustration 9 (P-17840, "REAR AXLE — FORD WDR and WEC (NON-LOCKING) 1983/"); Section 41 Size Identification Chart, group 4234 axle shafts. Factory parts catalog; rows cited are marked 1983/86. Same PDF as source 1, pages 11-12, 87-89, 129-130, 140.
4. **Ford Truck Shop Manual, Section 15-01 general driving axle service** (older edition; capacity table page 15-01-19). Factory. Same PDF as source 1, pages 144-163. Not 8.8-specific.
5. **1985 Ford Light Truck Owner's Guide, lubrication specifications page.** Factory. https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/1985_lubrication_specifications.pdf. 1985 model year.
6. **Ford Master Parts Catalog 1980/89, Section 22.1 rear brake application chart and Parts List No. 2 "11 x 2 1/4-BENDIX HYDRAULIC BRAKE"**, plus illustration P-16378 "DRUM BRAKE ASSY. and WHEEL CYLINDER (SELF ADJUSTING) — REAR ONLY 1980/ E–F–U100/150". Factory parts catalog; F150 80/ rows. PDF: https://drive.google.com/uc?export=download&id=1-8Rtd0uPTS40aqjsLQfZ6e3t27cjJkWI (embedded at https://www.garysgaragemahal.com/brakes1.html); illustration: https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/published/brake-illustrations-page57_1.png
7. **Ford Master Parts Catalog 1980/89, rear suspension**: illustration P-15560 "REAR SUSPENSION 1980/ F150/350, U150 – 4/W/D" (https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/7173184.jpg), auxiliary spring 5588 listing (https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/8483637.jpg), page https://www.garysgaragemahal.com/auxiliary-springs.html; shackle kit 5630 listing and rear spring size chart images on https://www.garysgaragemahal.com/rear-springs.html. Factory parts catalog; 1980-on 4WD rows, 5588 row 83/86.
8. **Ford Master Parts Catalog 1980/89, Wheel Application Chart (1986 block) and wheel type drawings.** Factory parts catalog. https://www.garysgaragemahal.com/wheels--tires.html (images wheel-application-chart-11_orig.jpg, wheel-application-chart-12_orig.jpg, published/wheel-types-1.jpg under /uploads/6/5/8/7/65879365/).
9. **Ford Master Parts Catalog 1980/89, rear axle vent 4022 illustration and listing.** Factory parts catalog. https://www.garysgaragemahal.com/rear-axle-vents.html (rear-axle-vent-illustrations_1_orig.jpg, 4022-1_orig.jpg).
10. **Ford Master Parts Catalog axle ratio code chart**, as reproduced at https://www.garysgaragemahal.com/axle-ratios.html. Factory data on an enthusiast page; 1980-87 codes.
11. **Operation CHARM (charm.li) repair database, "1986 Ford Truck F 150 4WD Pickup L6-300 4.9L"**. Aftermarket repair database that reproduces Ford specification tables as images and MOTOR-style procedure text. Base: https://charm.li/Ford%20Truck/1986/F%20150%204WD%20Pickup%20L6-300%204.9L/ (Repair and Diagnosis: Specifications > Mechanical Specifications > Differential Assembly; Capacity Specifications > Fluid - Differential; Wheel Stud / Lug Nut; Brakes and Traction Control; Drive Axles; Suspension). Filed under 1986 but some tables carry 1987-on content (conflict 15).
12. **Chilton's Ford Pick-Ups and Bronco 1976-86 Repair Manual** (Chilton Book Company, part no. 26662). Aftermarket manual, 1976-86. https://archive.org/details/chiltons-ford-pick-ups-and-bronco-1976-86-repair-manual-chilton-book-company. Pages used: 8-2 (wheels), 8-34 (rear leaf suspension torque chart, read from the page image because the OCR is reversed), 9-23 (brake specifications), Section 7 driveline and 8.8 axle text.
13. **Haynes Ford Pick-ups & Bronco 1980 to 1995 Automotive Repair Manual** (Christman, Raffa, Haynes). Aftermarket manual, 1980-95; its tables are not split by year. https://archive.org/details/haynes-ford-pick-ups-bronco-1980-to-1995-automotive-repair-manual-mark-christman. Pages used: 1-2 / 1-3 (capacities, fill plug and lug nut torque), 8-2 / 8-3 (axle and driveshaft torque), about 8-18 to 8-22 (axleshaft and axle assembly removal), 9-1 (brake torque), 10-3 (rear suspension torque), 10-13 / 10-14 (rear spring and shock).
14. **AA1Car, "Kelsey-Hayes RWAL antilock brakes"**. Specialist technical article. https://www.aa1car.com/library/abs_kelseyhayes_rwal.htm. Used only for the 1987 introduction date of rear anti-lock on F-series.
15. **Mavis tire fitment page, 1986 Ford F-150 4x4**. Retailer database. https://www.mavis.com/vehicle/ford/f-150/1986/4x4/. Used only for the tire size, confidence C.
