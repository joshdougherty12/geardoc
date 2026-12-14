# R5 - NP435 (Ford 4x4), hydraulic clutch, BorgWarner 1345, driveshafts, rear crossmember

Target truck: 1986 Ford F-150 4x4, regular cab, 116.8-in wheelbase, 4.9L/300 I6, Ford-version NP435 4-speed with hydraulic clutch, BorgWarner 1345 part-time transfer case, Dana 44 TTB front, Ford 8.8 rear.

Compiled 2026-12-08. Research only; nothing here was filled from memory.

## How to read this file

- Every value is transcribed as printed in the cited source (units and ranges exactly as printed, including obvious printing oddities, which are flagged "as printed").
- Source numbers (S1 to S21) refer to section 6.
- Confidence: A = Ford factory publication or maker (BorgWarner) manual; B = specialist reference site or repair database; C = forum or single weak source.
- Procedure text in section 3 is paraphrased, not verbatim. Only printed numbers, callout labels and part names are transcribed exactly.
- "NOT FOUND" means no source was found. No gap was filled by inference.
- Wrench (across-flats) sizes are almost never printed in these sources. Where the column says "wrench NOT FOUND", do not assume a size.

## Read first: three application warnings

1. **Is the transfer case really a BW1345?** Ford's own 1986 dealer facts book lists the NPG 208 for F-150/F-250 and the Warner 1345 only for F-250 HD/F-350 (S12). The Ford Master Parts Catalog disagrees: it lists a W1345 (tag 6JA, E6TA 7A195-JA) for "F150 - except 4.11 axle, 86/87" as well as NP208 units for F150 84/86 (S13). Either can be correct for a given truck. Check the tag on the rear of the case (S1 shows the tag location) before trusting any BW1345 number here.
2. **NP435 availability in 1986.** The 1986 facts book says the Warner T-18 is the standard 4-speed and the New Process 435 is a fleet option (S12). The parts catalog lists NP435 assembly E3TA 7003-VA for "F150/350, U150 - 4x4, 83/86, 6&8 cyl", parts list 3B (S16).
3. **Edition dates.** The Ford shop manual sections hosted by Gary's Garagemahal (S2, S3, S4, S8, S9) do not show a print year on the pages. S2 carries F-100 references, so it is an early-1980s printing that the host applies to 1980-87. S3 and S4 are hydraulic-clutch-era printings.

---

## 1. Verified specs

### 1.1 NP435 - general specifications

| Item | Value as printed | Applies to | Source | Conf. |
|---|---|---|---|---|
| Type | Four-speed, floor shift; 1st and reverse spur cut; 2nd, 3rd, 4th helical and synchronized | F-100 to F-350, Bronco, incl. 4x4 | S2 | A |
| Ratios (1984 book) | 1st 6.69, 2nd 3.34, 3rd 1.79, 4th 1.00, Rev 8.26 | 1984 F-150-350, Bronco | S11 | A |
| Ratios (1986 book) | 1st 6.68, 2nd 3.34, 3rd 1.79, 4th 1.00, Rev 8.26 | 1986 F-150/250/350 with 4.9L, 5.0L EFI, 5.8L HO | S12 | A |
| Ratios (specialist) | NP435E (Ford) 6.68 / 3.34 / 1.74 / 1.00 / R 8.26; NP435L 6.68 / 3.34 / 1.66 / 1.0 / 8.26 | General NP435 | S17 | B |
| Ratios (specialist) | 6.69 / 3.34 / 1.79 / 1.00 / R 8.26 | Ford NP435 | S18 | B |
| Synchronizers | 2nd, 3rd and 4th | 1984, 1986 | S11, S12 | A |
| Gear material | Carburized steel | 1984 | S11 | A |
| Lubricant | ESP-M2C83-C or equivalent | F-100 to F-350, Bronco | S2 | A |
| Capacity | With extension 7.0 US pt (5.5 Imp, 3.3 L); without extension 6.5 US pt (5.2 Imp, 3.0 L) | F-100 to F-350, Bronco | S2 | A |
| Capacity | 3.1 L (6.5 pt) in 1984 book; 6.5 pt in 1986 book | F-150-350 | S11, S12 | A |
| PTO opening | SAE 6-bolt, right side; driven from countershaft third-speed gear; 519 ft/min at 1000 engine rpm | 1984, 1986 | S11, S12 | A |
| PTO gear data | Pad to gear centre 3.636 in; pad to pitch line 1.124 in; pitch dia 5.024 in; normal pitch 8.116; diametral pitch 6.768; pressure angle 23 deg; helix RH 33 deg 30 min | 1984, 1986 | S11, S12 | A |
| PTO availability | Installation available only on models over 8500 lb GVWR | 1986 | S12 | A |
| Input shaft end play | 0.177-0.355 mm (0.007-0.014 in), set by retainer gasket pack (0.254-0.381 mm / 0.010-0.015 in) | Shop manual | S2 | A |
| Synchronizer clearance | 1.60-2.05 mm (0.063-0.081 in), shimmed; recheck value 1.77-2.41 mm (0.070-0.095 in) | Shop manual | S2 | A |
| Synchronizer shims | 0.010 in and 0.015 in thick | Parts lists 3A-3E | S16 | A |
| Case material | Cast iron | General NP435 | S17, S18 | B |
| Top cover material | Aluminum, eight bolts | General NP435 | S17, S18 | B |
| Length | 10.8 in (S17); case length 10-7/8 in (S18) | General NP435 | S17, S18 | B |
| Weight | About 120-135 lb | General NP435 | S18 | B (single source) |
| Input shaft | 1-1/16 in diameter, 10 spline; stick-out 6-1/2 in from front face; pilot tip about 17 mm | Ford NP435 | S17 | B |
| Input shaft (parts catalog) | 17 helical teeth, 21 clutch teeth, 10 splines, 9 in long (D7TZ 7017-C) | Lists 3A-3E | S16 | A |
| Output shaft, 4x4 | 19-5/32 in long, 10 splines, 31-35 serrations (D5TZ 7061-B) | Lists 3B and 3E (4x4) | S16 | A |
| Output spline (specialist) | 31 spline (4WD), 28 spline (2WD) | Ford NP435 | S18 | B |
| Front bolt pattern | Ford "butterfly" pattern, roughly 8-1/2 in wide by 6-5/16 in tall | Ford NP435 | S17 | B |
| Shift pattern | H pattern, reverse to the right (passenger side) and down | General NP435 | S17, S18 | B |
| Assembly number | E3TA 7003-VA (ident E3TA-VA), parts list 3B | F150/350, U150 4x4, 83/86, 6 and 8 cyl | S16 | A |

### 1.2 NP435 - tooth counts and internal parts (Ford Master Parts Catalog, Section 70.3; all rows below apply to list 3B = 4x4 unless noted)

| Part (Ford basic no.) | Printed description | Qty | Source | Conf. |
|---|---|---|---|---|
| Input shaft 7017 | 17 helical, 21 clutch teeth, 10 splines, 9 in long | 1 | S16 | A |
| Countershaft cluster gear 7113 | 11-5/16 in long; 43-34-25 helical teeth; 14 spur teeth | 1 | S16 | A |
| Third-speed gear 7196 | 3-7/8 in OD x 1-45/64 in thick; 24 helical teeth, 24 spur teeth (as printed) | 1 | S16 | A |
| Second-speed gear 7176 | 2-1/8 in ID x 5-7/64 in OD; 33 helical teeth, 27 clutch teeth | 1 | S16 | A |
| Low and reverse sliding gear 7100 | 6-13/32 in OD; 37 spur, 27 clutch teeth, 10 splines; includes 2 tension springs 7E082 | 1 | S16 | A |
| 3rd/4th synchronizer assy 7124 | Complete, incl. lock rings 7107 and hub 7183 | 1 | S16 | A |
| Synchronizer clutch hub 7183 | 24 external teeth, 35 internal splines, incl. one 7C096 bearing | 1 | S16 | A |
| Synchronizer sliding sleeve 7187 | 24 teeth, 5-3/8 in dia | 1 | S16 | A |
| Synchronizer outer stop ring 7107 | 24 teeth, 21/32 in wide | 2 | S16 | A |
| Synchronizer ring 7174 | Inner stop and clutch pin, 5-1/16 in OD | 1 | S16 | A |
| Synchronizer blocking spring 7B137 | 4 in ID x 4-7/8 in free length, 2-1/2 active coils | 1 | S16 | A |
| Input bearing 4630 / cup 4628 | Bearing HM88649; cup HM88610, 2-27/32 in OD x 25/32 in wide | 1 each | S16 | A |
| Input pilot rollers 7118 | 9/32 in OD x 11/16 in long, set of 14, with retainer ring 7117 | 1 set | S16, S2 | A |
| Mainshaft bearing 7065 | No. 308 MG | 1 | S16 | A |
| Synchronizer clutch gear thrust bearing 7C096 | 2-11/64 in OD x 5/32 in thick, 27 rollers | 1 | S16 | A |
| Countershaft front bearing 7118 | 1-1/2 in ID x 1-7/8 in OD x 1 in | 1 | S16 | A |
| Countershaft rear bearing 7127 | 2 in ID x 2-3/8 in major dia x 1 in wide | 1 | S16 | A |
| Countershaft rear thrust bearing 7C096 | 1-59/64 in OD x 5/64 in thick, 38 rollers | 1 | S16 | A |
| Countershaft thrust washers 7119 | Front: 1-29/32 in ID x 2-3/4 in OD, 4 oil grooves. Rear: 1-1/4 in ID x 1-7/8 in OD x 1/32 in | 1 each | S16 | A |
| Reverse idler shaft 7140 | 1 in dia x 5-11/32 in long | 1 | S16 | A |
| Reverse idler gear assy 7141 | "W/bearing" (D0TZ 7141-A); tooth count not printed | 1 | S16 | A |
| Reverse idler gear bushing 7143 | 31/32 in ID x 1-11/64 in OD x 2 in long (lists 3A, 3B; not replaced after 3/91) | 1 | S16 | A |
| Lock plate 7155 | Countershaft and reverse idler shaft lock, 1-1/8 x 7/8 x 1/8 in | 1 | S16 | A |
| Output shaft spacer 7072 | 2 in ID x 2-1/4 in OD x 11/32 in wide | 1 | S16 | A |
| Extension housing, list 3B | E4TZ 7A039-J (the only housing listed for 3B under the heading "Housing (Extension)") | 1 | S16 | A |
| Gasket 7086, list 3B | "Transfer case adapter" D5TZ 7086-A | 1 | S16 | A |
| Case chip magnet 7E290 | 1-3/4 in OD, 1/4 in thick, 3/4 in hole | 1 | S16 | A |
| Case dowel pins 7D362 | 1/2 in dia both ends x 1-1/4 in long (lists 3A, 3B, 3E) | qty shown as list letter (= 1 per catalog convention) | S16 | A |
| Gasket forming sealer | Silicone, 2.8 oz tube (E7TZ 19562-A) | as required | S16 | A |

Derived check (my arithmetic, not printed anywhere; gear pairing assumed as input 17 driving cluster 43, then 14/37, 25/33, 34/24): 1st = (43/17) x (37/14) = 6.685; 2nd = (43/17) x (33/25) = 3.339; 3rd = (43/17) x (24/34) = 1.785. This matches Ford's printed 6.68 or 6.69 / 3.34 / 1.79 and explains the 6.68 versus 6.69 rounding difference. It does not match the 1.74 third gear given by S17.

### 1.3 NP435 - shift mechanism parts (gearshift housing = top cover)

| Part (Ford basic no.) | Printed description | Qty | Source | Conf. |
|---|---|---|---|---|
| Gearshift housing 7222 | D3TZ 7222-A | 1 | S16 | A |
| Housing gasket 7223 | 10-11/16 in long x 8-5/16 in wide, (8) bolt holes | 1 | S16 | A |
| Shift rails (shifter shafts) | Three: 1st/2nd 7240 (5/8 in dia x 8-5/32 in), 3rd/4th 7241 (5/8 in dia x 8-11/16 in), reverse 7242 | 1 each | S2, S16 | A |
| Forks 7289 | 1st/2nd fork with nylon inserts; 3rd/direct fork with inserts | 1 each | S16 | A |
| Fork inserts (shoes) 7C430 | 1st/2nd: 3/4 x 5/16 x 1/4 in nylon; 3rd/4th: 3/4 in long x 1/2 in wide | 2 each | S16 | A |
| Reverse fork arm 7243; gates 7232 (reverse, front) and 7279 (1st/2nd) | - | 1 each | S16 | A |
| Detent (poppet) balls | 3/8 in | 3 | S16 | A |
| Detent (poppet) springs 7234 | 23/64 in OD x 1 in long, 7 active coils | 3 | S16 | A |
| Interlock plungers 7247 | 3/8 in dia x 37/64 in long, rounded ends | 2 | S2, S16 | A |
| Interlock pin 7235 (in 3rd/4th rail) | 3/16 in OD x 33/64 in long | 1 | S2, S16 | A |
| Pin 7235 "shifter interlock" | 3/16 in OD x 1 in long, chamfer one end (qty 5 as printed; role beyond the printed name not confirmed) | 5 | S16 | A |
| Reverse shift lug plunger 7247, spring 7219, C-washer | Spring 1/2 in OD x 1-13/16 in free length, 8-1/2 coils | 1 each | S2, S16 | A |
| Cover trunnions 7221 | 5/16 in dia one end, 1/4 in other end, 1-3/16 in long | 2 | S16 | A |
| Housing plugs | 25/64 in (qty 3); 3/8 in (1); interlock hole plug 3/8 in (1) | as shown | S16 | A |
| Shift lever parts | Lever 7202, retaining cap, spring seat 7228, spring 7227, cap retainer 7221 (callout numbers as read from Fig. 13; S16 catalogues 7221 as the cover trunnion) | - | S2 | A |
| Back-up lamp switch 15520 | In left side of gearshift housing cover | 1 | S2 | A |

### 1.4 NP435 - fasteners

| Item | Qty | Thread/size and head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Gearshift housing (top cover) to case | 8 holes in gasket. Catalog list 3B itemises 2 shoulder bolts + 6 bolts + 2 longer bolts (see note) | Shoulder "housing align" bolt 3/8-16 x 1-1/8 (370285-S); bolt 3/8-16 x 3/4 (20348-S8) with 3/8 lockwasher; bolt 3/8-16 x 1-1/8 (354135-S, lists 3A and 3B only). Wrench NOT FOUND | Case Cover, 3/8-16: 20-40 ft-lb (28-54 N·m) | Install the 2 shoulder aligning bolts with lockwashers finger tight first, then the remaining bolts, then tighten all. Catalog itemises 10 bolts against 8 gasket holes: see conflicts | S2, S16 (S17, S18 say eight bolts) | A (count unresolved) |
| PTO cover to case, right side | 6 | Screw 3/8-16 (383481-S2). Cover 6-1/4 x 4-7/8 in with 6 holes; gasket holes 13/32 in. Wrench NOT FOUND | P.T.O. Cover Bolt, 3/8-16: 12-18 ft-lb (17-24 N·m) | Gasket 7166 | S2, S16 | A |
| Input (front) bearing retainer to case | 4 printed for lists 3A, 3C, 3D, 3E. The 3B (4x4) column is blank in the scan | 5/16-18 x 3/4 hex head with oil seal (350673-S). Wrench NOT FOUND | Input Shaft Retainer to Case, 5/16-18: 25-35 ft-lb (34-47 N·m) | 2 gaskets listed; gasket thickness sets input shaft end play. Retainer 4-31/64 in long, 4-27/32 in dia | S2, S16 | A (count for 4x4 list not printed) |
| Countershaft rear bearing cap to case | 4 | 3/8-16 x 3/4 (20348-S8) with 4 lockwashers 3/8. Cap gasket has (4) 13/32 in holes. Wrench NOT FOUND | Countershaft Rear Retainer, 3/8-16: 20-40 ft-lb (28-54 N·m) | Cap, race, thrust bearing and gasket come off together | S2, S16 | A |
| Countershaft / reverse idler shaft lock plate bolt | 1 | 3/8-16 (383481-S2) with 3/8 lockwasher. Wrench NOT FOUND | Reverse Idler Shaft Locking Bolt, 3/8-16: 20-40 ft-lb (28-54 N·m) | Lock plate at rear of case | S2, S16 | A |
| Mainshaft rear retainer (output bearing retainer / extension or adapter housing to case) | NOT FOUND | 3/8-16 per torque table. Wrench NOT FOUND | Mainshaft Rear Retainer, 3/8-16: 35-45 ft-lb (48-61 N·m) | Manual says extension housing bolts "or nuts"; the 4x4 adapter fastener count is not printed | S2 | A (count missing) |
| Drain plug | 1 | 3/4-14 per torque table. Catalog also lists a 3/4-18 plug (358048-S) and a 3/4-14 plug (374506-S); which lists use which is only partly legible. Drive type NOT FOUND | 25-35 ft-lb (34-47 N·m) | Location on case: see figure in S2 (not legible enough to state) | S2, S16 | A (thread for list 3B not confirmed) |
| Filler plug | 1 | 3/4-14 per torque table (same caveat as drain plug) | 25-35 ft-lb (34-47 N·m) | - | S2, S16 | A (same caveat) |
| Back-up lamp switch | 1 | 9/16-18 | 20-30 ft-lb, 28-54 N·m (as printed; the two ranges do not convert) | In gearshift housing, left side | S2 | A |
| Output flange nut (4x2 lists only) | 1 | 3/4-20 lock nut, 1-1/16 in across flats (list 3A); 7/8-20 nut (list 3C). No nut is listed for 4x4 list 3B | Flange Nut, 3/4-20: 75-110 ft-lb (102-149 N·m) | Lock transmission in two gears to hold the shaft. On the 4x4 the splined output enters the transfer case; the manual's disassembly text is written for the flange version | S2, S16 | A (not applicable to 4x4 as far as the parts list shows) |
| Transmission to clutch housing | NOT FOUND (text mentions guide studs plus two lower attaching bolts) | Fig. 1 callout: WASHER AND SCREW 57661. Parts catalog illustration: N800474-S (AB-917-E). Spec table: 9/16-12. Wrench NOT FOUND | Fig. 1: 48-67 N·m (35-50 ft-lb). Spec table "Bell Housing Mounting Bolts", 9/16-12: 70-110 ft-lb (95-149 N·m) | CONFLICT inside the same Ford section: see section 4 | S2, S5 | A (two different printed values) |

### 1.5 Clutch - specifications

| Item | Value as printed | Applies to | Source | Conf. |
|---|---|---|---|---|
| Clutch diameter | 254 mm (10 in) | 1984 4.9L/5.0L/5.8L under 8500 lb GVWR | S11 | A |
| Clutch diameter | 10 (approx. in.) | 1986 4.9L I-6 under 8500 lb GVWR | S12 | A |
| Clutch diameter (parts catalog) | 10; disc E5TZ 7550-B; pressure plate E4TZ 7563-C | 84/86 F150/250, U150 under 8500 GVW, 300/302/351 | S7 | A |
| Larger option | 11 in; disc E6TZ 7550-B; pressure plate E6TZ 7563-C; plate load 2180 lb | 84/86 F250/350 over 8500 GVW with 300/351W | S7, S12 | A |
| Disc type | "Torsion Bend" with spring vibration damper; woven non-asbestos facing (1984) | 1984, 1986 | S11, S12 | A |
| Disc dimensions | OD 10.00 in (254 mm); ID 6.25 in (158 mm); facing area 95.7 sq in (617 sq cm); facing thickness 0.136 in (3.45 mm) | 1984, 1986 | S11, S12 | A |
| Pressure plate | Belleville spring; total plate pressure 1925 lb (873 kg) | 1984, 1986 | S11, S12 | A |
| Pilot bearing | Needle roller bearing and adaptor (iron collar) as one assembly, pressed into the crankshaft, seal end toward the transmission, pre-greased, not serviced separately | E-series, F-150 to F-350, Bronco | S3 | A |
| Release bearing | Lubed for life, self-centering, full angular contact; hub and bearing assy 7548 | 1984, 1986 | S11, S12, S3 | A |
| Release lever | Lever assy 7515 pivots on release stud 7B602 in the clutch housing | 4.9L / 5.0L / 5.8L | S3 | A |
| Release lever lube | Lithium-base grease C1AZ-19590-B (ESA-M1C75-B) on lever fingers and pivot ball; fill bearing hub groove | All | S3 | A |
| Clutch housing | E4TZ 7505-C (ID E4TA 7500-EA, E4TA 7505-DA) | 1984-on F100/350, U150 with 4.9/5.0/5.8, 4-speed | S7 | A |
| Clutch control | Hydraulic; self-adjusting, no linkage or pedal adjustment | 1984, 1986; all manual-trans models | S4, S11, S12 | A |
| Hydraulic assembly | 7A542 assy = master cylinder with reservoir 7A543 + tube 7A512 + slave cylinder 7A564; serviced as a pre-filled, pre-bled unit | 1983/86 F-U150/350 | S4, S6 | A |
| Slave pushrod travel | 13.5 mm (0.53 in) minimum at the release lever with pedal fully down | All | S4 | A |
| Fluid | Ford Heavy Duty Brake Fluid C6AZ-19542-A or -B (ESA-M6C25-A) | All | S4 | A |
| Clutch alignment tool | D79T-7550-A, printed as 1-1/2 inch outside diameter, 10 spline (-B is 1-3/4 inch, 10 spline) | Special tools page | S3 | A (see conflicts) |

### 1.6 Clutch - fasteners

| Item | Qty | Thread/size and head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Pressure plate and cover to flywheel | NOT FOUND | Fig. 4 callout: BOLT 389571 with LOCKWASHER 34791/2. Parts catalog: 389572-S for 10-1/2 in and 12 in clutch, or 389571-S for 11 in clutch; lockwasher 34791-S or 34807-S. Thread and wrench NOT FOUND | 27-39 N·m (20-29 ft-lb) | Mark cover to flywheel before removal; centre disc with alignment shaft D79T-7550-A. Neither source names the bolt for a 10 in clutch explicitly | S3, S5 | A (torque); bolt count missing |
| Clutch housing to engine | NOT FOUND | Fig. 4 callouts: BOLT AND WASHER 384739 (as read) and 57664. Parts catalog: 385739-S (BB-567-CE). Thread and wrench NOT FOUND | 54-68 N·m (40-50 ft-lb) | Housing mounts against the engine rear cover plate; check housing alignment per Section 16-01 | S3, S5 | A (torque); count missing; part number digit differs between sources |
| Engine rear cover plate | NOT FOUND | BOLT AND WASHER 57631 | 17-23 N·m (12-17 ft-lb) | Rear plate 6A373 (shop manual) / 7007 (parts catalog) | S3, S5 | A |
| Clutch housing dust shield (7513) | NOT FOUND | Parts catalog shows 57664-S (B-111-D) beside 7513. Whether the Fig. 4 torque for 57664 applies to the shield bolts is not clear | Not separately printed | On housings with a dust cover the clutch can be removed through the bottom opening without removing the housing | S3, S5 | A (layout); torque unclear |
| Flywheel to crankshaft | NOT FOUND | NOT FOUND | 75-85 ft-lb | Value is for a 1983 Bronco 4.9L from a repair database, corroborated only by forum posts citing Chilton. No factory page for the 1986 truck was found | S19, S20 | B/C |
| Slave cylinder to bell housing | 0 bolts | Retained by a bracket with two tabs that engage lugs on the bell housing | none | Lift the two tabs with a screwdriver, slide the cylinder outward; pushrod disengages from the release lever | S4 | A |
| Master cylinder/reservoir to firewall | 2 nuts | Fig. 1 (diesel/460 view) calls out NUT N620481. Thread and wrench NOT FOUND | NOT FOUND | Pushrod to pedal retained by a cotter pin (380699-S) and bushing | S4, S6 | A |

### 1.7 BorgWarner 13-45 - general specifications

| Item | Value as printed | Applies to | Source | Conf. |
|---|---|---|---|---|
| Type | Two-speed, part-time, single shift lever; planetary reduction; Morse Hy-Vo chain to front output; oil bath plus oil pump | 13-45 | S1 | A |
| Positions | 2H, 4H (1.00 to 1.00), N, 4L | 13-45 | S1 | A |
| Low ratio | 2.74 to 1.00 | 13-45 | S1, S11, S12 | A |
| Case material | Aluminum | Warner 13-45, 1984 and 1986 Ford books | S11, S12 | A |
| Fluid | Automatic transmission fluid, Dexron II, XT-2-QDX (Ford ESP-M2C138-CJ) or equivalent | 13-45 | S1 | A |
| Capacity | Approximately 6.0 US pints (maker) | 13-45 | S1 | A |
| Capacity | 3.1 L (6.5 pt) in 1984 book; 6.5 pt in 1986 book | Ford | S11, S12 | A |
| Service interval | Check level at each engine oil change; change yearly or every 30,000 miles | 13-45 | S1 | A |
| Chain and sprockets | Either 1-1/4 in or 1-1/2 in wide | 13-45 | S1 | A |
| Case mounting holes | Cases made before January 1987 have 3/8 in tapped mounting holes; replacement cases have 10 mm | 13-45 | S1 | A |
| Case sealant | Continuous 1/16 in (1.6 mm) bead of RTV (Silastic 732 or GE Silmate 1473); no gasket between case and cover | 13-45 | S1 | A |
| Case dowel pins (92) | 2; project 0.365-0.395 in | 13-45 | S1 | A |
| Identification | Tag held by a cover bolt on the rear of the case; example in the manual: model 1345-2, Ford number E0TA-RB | 13-45 | S1 | A |
| Ford application | W1345, tag 6JA, E6TA 7A195-JA for F150 except 4.11 axle, 86/87 | Parts catalog | S13 | A |
| Front yoke | Yoke assy 13-45-531-003 with yoke 13-45-031-002 for "F Series - long wheel base"; -531-002 / -031-003 for "Bronco - short wheel base" | 13-45 | S1 | A |
| Assembly tool / kit | Special tool T-13-45-001; service kit 13-45-410-004 | 13-45 | S1 | A |
| Weight | NOT FOUND | - | - | - |

### 1.8 BorgWarner 13-45 - fasteners

| Item | Qty | Thread/size and head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Case cover to case bolts (item 9) | 12 | BW part 13-00-183-018. Thread, length and wrench NOT FOUND | 40-45 lb-ft (54.2-61.0 Nm) | Also hold 2 wiring clips and the ID tag. RTV bead, no gasket. Separate the halves by prying only at the bosses | S1 | A |
| Rear output yoke nut (item 1) | 1 | Size NOT FOUND | 150-180 lb-ft (203-244 Nm) | Stack: nut, washer, oil seal, yoke, second oil seal in cover | S1 | A |
| Front output yoke nut (item 78) | 1 | Size NOT FOUND | 150-180 lb-ft (203-244 Nm) | Stack: nut, washer, oil seal, yoke with dust deflector | S1 | A |
| Drain plug and fluid level plug (item 7, pipe plug) | 2 | Pipe plug; size and drive NOT FOUND | Section 2: 14-22 lb-ft (19-30 Nm). Section 5 and Table 5-1: 10-20 lb-ft (13.6-27.1 Nm) | Both in the rear cover, drain low and level plug above it. Manual forbids impact tools on these plugs. Internal conflict: see section 4 | S1 | A (two values) |
| 4WD indicator switch (item 6) | 1 | NOT FOUND | 8.0-12.0 lb-ft (10.9-11.3 Nm) as printed; the metric range does not convert | Threads into the rear cover | S1 | A |
| Oil pump cap screws (item 30) | 4 | NOT FOUND | 36-49 lb-in (4.1-5.5 Nm); Table 5-1 prints 3.0-4.1 lb-ft | Loctite 222 | S1 | A |
| Shift lever setscrew (item 46) | 1 | NOT FOUND | 5.0-7.0 lb-ft (6.8-9.5 Nm) | Loctite 242 | S1 | A |
| Breather barb (item 85) | 1 | NOT FOUND | 6-14 lb-ft (8-19 Nm) | Breather hose pushes onto the barb | S1 | A |
| Transfer case to transmission adapter (item 101) | 6 | Pre-January-1987 case has 3/8 in tapped holes (pitch not printed). Ford catalog bolt 383890-S (BB-429-AB). Wrench NOT FOUND | 25-43 lb-ft (34-58 Nm) | New gasket (BW item 103, Ford 7086) between adapter and case; grease the transmission output spline; align on dowels | S1, S2, S15 | A |
| Support bracket to transfer case | 3 | NOT FOUND | NOT FOUND | Count from the Ford NP435 section removal steps. Bracket identity versus catalog part 7A033 not confirmed | S2, S14 | A (count only) |
| Transfer case skid plate 7E063 | NOT FOUND | Catalog callouts: bolt N605904-S (AB-119-CS), nut N620481-S (AM-18-M), N605787-S. Sizes and wrench NOT FOUND | NOT FOUND | Plate E5TZ 7E063-B, 80/86 F150/350 and U150 4x4; catalog notes an extra hole must be drilled on certain applications | S15 | A (parts only) |

General torque guide printed in the BW manual by thread size (lb-ft), for fasteners with no specific value: 5/16-18 UNC 15.0-25.0; 3/8-16 UNC 25.0-40.0; 3/8-24 UNF 25.0-40.0; 7/16-14 UNC 35.0-55.0; 1/2-13 UNC 45.0-70.0; 9/16-12 UNC 60.0-90.0; 1/8-27 NPTF 7.0-15.0; 1/4-18 NPTF 10.0-20.0; 3/8-18 NPTF 15.0-25.0; 1/2-14 NPTF 20.0-30.0; 3/4-14 NPTF 25.0-40.0 (S1, A).

### 1.9 BorgWarner 13-45 - parts list with quantities (BW Fig. P-1, assembly 13-45-033; item numbers are BW's)

Qty is 1 unless shown.

- Rear yoke group: 1 nut; 2 washer; 3 oil seal; 4 yoke; 5 oil seal.
- Cover group: 6 4WD switch; 7 pipe plug (2); 8 speedometer gear; 9 bolt (12); 10 wiring clip (2); 11 tag; 12 cover assembly = 13 needle bearing + 14 snap ring + 15 ball bearing + 16 case cover; 17 magnet.
- Lockup shift group: 18 shift hub; 19 spring retainer (2); 20 shift collar; 21 spring; 22 shift fork facing (2); 23 lockup fork.
- Chain drive: 24 snap ring; 25 washer; 26 drive chain; 27 drive sprocket; 28 driven sprocket; 29 thrust washer.
- Oil pump: 30 cap screw (4); 31 rear pump cover; 32 hose clamp; 33 pump housing; 34 hose coupling; 35 filter; 36 pump pin (2); 37 spring; 38 front pump cover.
- Retainer and upper output shaft: 39 snap ring; 40 retainer, plate and bearing assembly = 41 needle bearing + 42 retainer and plate assembly; 43 upper output shaft; 44 dowel pin (2).
- Reduction shift group: 45 klip ring; 46 setscrew; 47 shift lever assembly; 48 O-ring; 49 crescent ring (2); 50 cam roller; 51 shift cam; 52 cam roller; 53 pin; 54 lockup rail; 55 shift fork facing (2); 56 retaining clip; 57 pin; 58 cam roller; 59 reduction shift fork.
- Input and planetary: 60 input shaft assembly = 61 bushing + 62 cup plug + 63 input shaft; 64 reduction carrier assembly = 65 snap ring + 66 ring gear + 67 ring gear plate + 68 snap ring + 69 pinion cage key + 70 shift carrier hub + 71 thrust washer (2) + 72 sun gear + 73 planet and gear assembly; 74 thrust washer; 75 steel ball; 76 spring; 77 cup plug.
- Lower (front) output: 78 nut; 79 washer; 80 oil seal; 81 yoke assembly = 82 dust deflector + 83 yoke; 84 lower output shaft.
- Case: 85 breather hose barb; 86 transfer case assembly = 87 oil seal + 88 snap ring + 89 ball bearing + 90 oil seal + 91 input shaft bushing + 92 dowel pin (2) + 93 transfer case.

Source S1, confidence A. Tooth counts for the planetary set and sprockets are not printed in S1.

### 1.10 Driveshafts - specifications (Ford Master Parts Catalog, 1980/86 F150 4WD with NP435 / T-18 / Ford O/D, 6 and 8 cyl)

| Shaft | Row as printed | Part number | Slip yoke code | U-joint codes | Source | Conf. |
|---|---|---|---|---|---|---|
| Front (transfer case to front axle), 116 in WB, 86 on | Type 4; A = 32-1/2 in; B = 2-3/4 in; note 1 | E6TZ 4A376-A (replaced by E8TZ 4A376-B) | 136 | F 41, R 42 | S10 | A |
| Front, 116 in WB, 84/85 | Type not recorded; A = 31-17/32 in; B = 2-3/4 in; notes 1, 42 | E4TZ 4A376-E | 131 | 42, 42 | S10 | A |
| Rear (transfer case to rear axle), 116 in WB, 84 on, with 3.08 or 3.55 axle ratio | Type 5; A = 37-3/16 in; B = 3 in; notes 2, 46 (from 2/84) | E4TZ 4602-C | 129 | F 41, R 42 | S10 | A |
| Rear, 116 in WB, 84 on, with 3.50 axle ratio | Type 5; A = 38-3/8 in; B = 3 in; notes 2, 46 | E4TZ 4602-N | 129 | F 41, R 42 | S10 | A |
| Rear, 116 in WB, 86, from 8/86 production | Type 4; A = 40-5/16 in; B = 3 in; notes 2, 85 | E6TZ 4602-W | 136 | F 41, R 42 | S10 | A |

Notes on the table:
- A is the catalog length dimension and B the tube diameter, per the catalog's shaft-type illustration. Type 4 is drawn as a tube with a yoke at one end and a splined stub at the other; type 5 as a tube with a yoke at each end (S10). Confirm the exact measuring points on the illustration before modelling to length.
- The manual-transmission rows recorded above carry no transfer-case note. Automatic (C6) rows in the same chart are split by notes "use with Warner 1345" and "use with Warner 1356", so shaft length can depend on the transfer case. If the truck has an NP208 the rows may still apply, but the chart does not say so explicitly.
- A 1986 model-year truck built before 8/86 falls on the E4TZ 4602-C or -N rear row, chosen by axle ratio.

| Code | Meaning as printed | Source | Conf. |
|---|---|---|---|
| U-joint 41 | Industry designation 1330; A 3-5/8, B 3-13/16, C 3-13/16, D 1-1/16, E 11/16, F 11/16, G 19/32, H 19/32 in; C3AZ 4635-G (replaced by C3AZ 4635-L); Cleveland Steel design | S10 | A |
| U-joint 42 | Industry designation 1330; A 3-5/8, B 3-13/16, C 3-13/16, D 1-1/8, E 11/16, F 11/16, G 19/32, H 19/32 in; C3AZ 4635-M; Cleveland Steel design | S10 | A |
| Slip yoke 129 | E4TZ 4841-G | S10 | A |
| Slip yoke 131 | E4TZ 4841-E | S10 | A |
| Slip yoke 136 | E6TZ 4841-A (replaced by E8TZ 4841-D) | S10 | A |

Other driveshaft facts:
- U-joints are lubed-for-life needle-bearing type, retained by snap rings or U-bolts (S8, A).
- Driveline (engine/"ram") angle printed as 5.5 degrees for F-100 to F-350, 4x2 and 4x4 (S8, A).
- Double Cardan joints are standard at the rear of the transfer case only on Bronco, Bronco II and short-wheelbase Ranger 4x4 (S11, 1984 book; S9 applies to Bronco). The F-150 rows above are single-joint shafts.
- 4x4 slip-between-centre splines have a nylon coating (S11, 1984).

### 1.11 Driveshafts - fasteners

| Item | Qty | Thread/size and head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| U-joint U-bolt nuts at fixed yokes | NOT FOUND | 5/16-18. Wrench NOT FOUND | 8-15 ft-lb (11-20 N·m) | Manual figure note: fixed yoke at rear (and at front on 4x4) requires disconnecting the shaft U-bolts. Which thread size this truck uses is not stated; table also lists the two rows below | S8 | A |
| U-bolt nuts, next size | - | Printed as 3/8-18 (as printed) | 17-26 ft-lb (24-35 N·m) | Alternative size in the same table | S8 | A |
| U-bolt nuts, largest size | - | 7/16-20 | 30-40 ft-lb (41-54 N·m) | Alternative size in the same table | S8 | A |
| Bronco only: driveshaft to transfer case flange bolts | 4 | 5/16-24 | 20-28 ft-lb (28-33 N·m) as printed | Double Cardan shaft; NOT the F-150 arrangement. Listed so it is not used by mistake | S9 | A |
| Yoke nut at transfer case | 1 per yoke | NOT FOUND | 150-180 lb-ft (203-244 Nm) | BW value, see table 1.8 | S1 | A |

### 1.12 Rear crossmember and transmission/transfer case mount

| Item | Qty | Thread/size and head (wrench size) | Torque (as printed) | Sequence/notes | Source # | Confidence |
|---|---|---|---|---|---|---|
| Bolt 56771 (4x4 crossmember figure) | NOT FOUND | NOT FOUND | 48-61 N·m (35-45 ft-lb) | Shop manual Fig. 3, 4x4 and Bronco, all transmissions. Exact joint not legible in my read; see figure | S2 | A (torque); location unconfirmed |
| Bolt and washer 388824 | NOT FOUND | NOT FOUND | 82-108 N·m (60-80 ft-lb) | In Fig. 3 (4x4) and Fig. 4 (4x2). The 1985/86 4WD catalog illustration identifies 388824-S (BB-568-F) as the insulator 6068 bolts | S2, S14 | A |
| Nut 45350 | NOT FOUND | NOT FOUND | 68-94 N·m (50-70 ft-lb) | Printed on the 4x2 figure (Fig. 4). The 1985/86 4WD catalog illustration shows 45350-S (M-109-A) nuts on the insulator studs through the crossmember. Applying the 4x2 torque to the 4WD joint is an assumption: flagged | S2, S14 | A (application to 1986 4WD unconfirmed) |
| Crossmember (support) to frame | 2 bolts, 2 nuts as listed | Bolt N605815-S2 (AB-119-CR), hex flange head, M12 x 30; nut N620483-S2 (AM-5-VM), M12. The 1985/86 4WD illustration instead calls out N802114-S or N802115-S with nut N800937-S. Wrench NOT FOUND | NOT FOUND | Catalog rows are for F100/350 and U150, 1980 on. Whether "2" is per side or total is not stated | S14 | A (parts only) |
| Crossmember | 1 | E5TZ 6A023-F | - | 85/87 F150/350, U150 4WD | S14 | A |
| Gussets 6096 | RH and LH | - | - | Each ties the frame rail to the rear support. Shop manual removal: two nuts gusset to frame each side, one nut-and-bolt gusset to support | S2, S14 | A |
| Bracket 7A033, insulator 6068, damper 4A263 | 1 each | - | - | 1985/86 4WD arrangement, all engines except diesel | S14 | A |

---

## 2. Geometry and layout facts

### 2.1 NP435 (Ford 4x4)

- Layout front to back (S2 figures and description): clutch housing; input shaft bearing retainer bolted to the case front; main case; gearshift housing bolted on top; on 4x4 a short adapter housing with a round flange at the rear, with the splined output shaft protruding into the transfer case.
- The gearshift housing (top cover) carries everything for shifting: lever, three shifter shafts, forks, gates, three detent balls and springs, two interlock plungers and one interlock pin, reverse plunger, and the back-up lamp switch on its left side (S2, S16).
- Shift lever retention (S2): a rubber boot over a retaining cap on the housing tower. The cap is turned counterclockwise with a cap tool (T73T-7220-A, or Kent-Moore J-3108 named in the removal text) to release it; under it sit the spring seat and spring; the lever then lifts out of the housing.
- Input shaft runs in a tapered roller bearing at the case front; the output shaft front pilots in 14 loose rollers inside the input shaft and its rear runs in a ball bearing held by a snap ring and bearing retainer (S2).
- Order of parts on the output shaft, front to rear (S2): 3rd/4th synchronizer, third-speed gear, second-speed gear, second-speed synchronizer, first-speed sliding gear, spacer, rear bearing.
- Countershaft cluster gear sits on caged roller bearings at both ends, with a roller thrust bearing and race at the rear and a thrust washer at the front; a bolted cap closes the rear bearing bore (S2).
- Reverse idler gear rides on its own shaft, held by a retainer (lock plate) at the rear of the case (S2, S16).
- PTO opening with 6-bolt cover on the right (passenger) side of the case (S11, S12, S16, S17).
- Drain and filler plugs are in the main case (S2 exploded view). Exact positions were not legible enough to state.
- 3rd/4th synchronizer is a one-piece assembly: sliding clutch hub, three energizing pins, two energizing springs, three blocking ring pins, two aluminum inner stop rings, plus two outer stop rings (S2).
- On the 4x4 the speedometer cable connects at the transfer case, not the transmission (S1, S2).
- Specialist description of the married 4WD unit: trapezoidal output flange (S18, B). The Ford shop manual figure I read shows a round adapter flange (S2). Recorded in conflicts.

### 2.2 Clutch and hydraulics

- Stack from engine rearward (S3, S5): crankshaft with pilot bearing pressed in; flywheel; disc 7550; pressure plate and cover 7563 bolted to the flywheel; release bearing and hub 7548 carried on the release lever 7515; lever pivots on stud 7B602 inside the clutch housing 7505; housing bolts to the engine through the engine rear cover plate; dust shield 7513 closes the bottom of the housing; transmission bolts to the rear face of the housing.
- S3 describes a clutch sleeve mounted over the transmission input shaft that carries the release bearing. It does not name which part forms that sleeve.
- Hydraulic system (S4, S6): combined reservoir and master cylinder on the firewall, to the left of the brake vacuum booster, held by two nuts; its pushrod passes through the firewall to the clutch pedal lever and is held by a cotter pin and bushing; a tube runs down to the slave cylinder.
- The slave cylinder is external. It sits in a recess between lugs on the bell housing and is held by a bracket with two spring tabs. Its pushrod pushes the outer end of the release lever. There are no slave cylinder bolts (S4).
- A starter switch assembly (11A152) is shown at the clutch pedal on the pedal support (S6, page C).
- The parts catalog hydraulic illustration has separate bell housing views for the 351 V8 and for the 6.9 diesel/460 (page B). I did not find a view labelled for the 6-cylinder; treat the 4.9L slave location as "on the bell housing" only (S4, S6).

### 2.3 BorgWarner 13-45

- Two aluminum castings: the front half ("transfer case", item 93) and the rear half ("case cover", item 16), split on a vertical plane and held by 12 perimeter bolts, sealed with RTV (S1).
- Upper axis: input shaft at the front (from the transmission adapter) and the upper output shaft and rear yoke at the back, coaxial. Lower axis: the lower output shaft and front yoke, pointing forward, driven by the chain (S1).
- In the rear cover: drain plug (low), fluid level plug (above it), 4WD indicator switch, speedometer gear and cable connection, rear output seal and yoke. The magnet sits in a slot in the case (S1).
- On the front half: the shift lever shaft through the case side with an O-ring, the breather barb, the input seal and bushing, the front output yoke, two dowel pins and six tapped holes on the adapter face (S1).
- Inside, rear to front as it comes apart: lockup shift hub and collar, chain with both sprockets, oil pump, retainer plate, upper output shaft, shift cam and forks on the lockup rail, planetary reduction set and input shaft (S1).
- The oil pump (front and rear covers, housing, two pins and a spring, filter, hose and coupling) comes off after the chain and before the upper output shaft. How it is driven is not described in my notes from S1.
- Shift linkage (S15, as drawn): a floor lever 7210 with knob 7213 pivots on a bracket at the side of the transmission; a link 7B051 joins the lever to the shift lever on the transfer case; pivots use bushings 7335/7341 and retainers 379620-S; the link end is held by a cotter pin per S2. Applies to all transmissions except the SROD manual.
- Shield 7F168 (name not printed on the illustration) and skid plate 7E063 are shown beside and under the transfer case; the skid plate bolts up under the frame crossmember area (S15). The shop manual says to refit the skid plate and the heat shield over the catalytic converter (S2).
- A separate skid plate 9A147 protects the midship fuel tank on 116 in and 138 in wheelbase trucks from 1985 (S21). It is not the transfer case skid plate.

### 2.4 Driveshafts

- Rear shaft: transfer case rear yoke to rear axle. Front shaft: transfer case front (lower) yoke to front axle (S10 notes 1 and 2).
- Fixed yokes use U-bolts over the bearing cups (S8).
- Each shaft assembly includes the shaft, universal joints and slip yoke (S10, description of basic number 4602).

### 2.5 Rear support

- 1985/86 4WD arrangement (S14): bracket 7A033 bolts to the back of the powertrain; insulator 6068 bolts under it with 388824-S bolts; the insulator studs pass down through slotted holes in crossmember 6A023 and take 45350-S nuts, with damper 4A263; gussets 6096 tie each end of the crossmember up to the frame rail.
- The shop manual figure for 4x4 (S2 Fig. 3) shows an older-style stack: bracket 7108, upper absorber 6E039, lower absorber 6A061, support 5060, lower retainer 6054, gussets 7R314 (right) and 7F468 (left). It does not match the 1985/86 catalog illustration. See conflicts.

---

## 3. Procedures (paraphrased from the factory and maker text)

### 3.1 Transfer case removal - BorgWarner manual (S1, A)

1. Vehicle on a hoist; disconnect battery negative.
2. Transmission in neutral; transfer case lever in 4H.
3. Raise the vehicle. Remove drain and level plugs, drain, refit plugs.
4. Unplug the 4WD switch wiring at the rear cover.
5. Disconnect the shift linkage from the shift lever on the case.
6. Disconnect the speedometer cable from the rear cover.
7. Pull the breather hose off the barb.
8. Disconnect the front driveshaft from the front output yoke, then the rear driveshaft from the rear yoke.
9. Support the case with a jack.
10. Remove the six bolts holding the case to the transmission adapter.
11. Slide the case straight back off the transmission output spline, lower it, remove the gasket.

The BW manual refers to the vehicle manual for supports, skid plates, linkage and speedometer details.

Installation (S1): grease the transmission output spline, fit a new gasket, align on the dowel, fit the six bolts and torque (table 1.8), reconnect in reverse order, fill to the level plug, run the truck to operate the pump, recheck the level.

### 3.2 Transfer case removal as written inside Ford's NP435 section (S2, A)

Steps 6 to 11 of the transmission removal: drain the transfer case; disconnect the front driveshaft at the transfer case and wire it aside; remove the cotter pin and the shift link; disconnect the speedometer cable from the transfer case; remove the three bolts holding the support bracket to the transfer case; put a transmission jack under the transfer case, remove the six bolts to the transmission and take the case out.

Not found: a Ford shop manual section written specifically for BW1345 removal on F-series, and any step for the skid plate beyond "remove if equipped" in the crossmember procedure.

### 3.3 Transmission removal, 4x4 (S2, A)

1. In the cab: remove the shift lever boot and floor mat; on 4x4 also the transfer case lever and its boot.
2. Remove the floor pan transmission cover (weather pad first; the seat may need to come out).
3. Release the shift lever retaining cap with the cap tool, remove the spring seat and spring, lift the lever out.
4. Unplug the back-up lamp switch on the left of the gearshift housing.
5. Raise the truck; disconnect the speedometer cable; remove the rear driveshaft.
6. Remove the transfer case (3.2).
7. Support the transmission on a jack and remove the rear support (3.6).
8. Remove the transmission-to-clutch-housing bolts and draw the transmission back.

The hydraulic section adds a precondition: before any job that removes the slave cylinder (transmission or clutch housing removal), disconnect the master cylinder pushrod from the clutch pedal (S4).

Installation highlights (S2): make sure the release bearing and hub sit correctly in the release lever fork; use guide studs in the clutch housing, slide the transmission on, fit and tighten the bolts, then swap the guide studs for the two lower bolts; refit the transfer case with gasket and six bolts, the shift link and cotter pin, speedometer cable, support bracket (three bolts), both driveshafts and the rear support; reconnect the switch; refill both units.

### 3.4 Clutch removal (S3, A)

1. Remove the clutch slave cylinder (see 3.5 for the tab release).
2. Remove the transmission (3.3).
3. If the housing has no dust cover: remove the starter, then the housing bolts and the housing. If it has a dust cover: remove the cover and take the release lever out of the housing.
4. Mark the pressure plate cover and flywheel for reassembly.
5. Unbolt and remove the pressure plate with the disc. With a dust cover fitted they come out through the bottom opening of the housing.
6. Leave the pilot bearing in place unless it is being replaced.

Installation (S3): centre the disc with the alignment shaft, align the marks, tighten the cover bolts (table 1.6); fit release bearing and hub to the lever and the lever to its pivot, greased as in table 1.5; fit the housing and check alignment; starter; transmission; connect the release lever push rod (the text also mentions connecting a release lever retracting spring); dust cover last.

### 3.5 Hydraulic clutch system removal (S4, A)

1. In the cab, pull the cotter pin, slip the master cylinder pushrod off the pedal lever and remove the bushing.
2. Remove the two nuts holding the reservoir and master cylinder to the firewall and pull it into the engine bay, noting the tube routing.
3. At the bell housing, lift the two bracket tabs off the lugs with a screwdriver and slide the slave cylinder outward; the pushrod comes off the release lever.
4. Remove the system as one unit.

Installation: push the slave pushrod into the cylinder, engage it in the release lever, slide the cylinder into the lugs until it seats in the recess. New units have a shipping strap. Stroke the pedal at least ten times and check pushrod travel (table 1.5).

### 3.6 Rear crossmember removal (S2, A; written around the older figure)

1. Raise the truck; remove the skid plate if fitted (hot catalytic converter warning).
2. Remove the two nuts joining each upper gusset to the frame, both sides.
3. Remove the nut and bolt joining the gusset to the support; take off the left gusset.
4. Remove the bolts holding the transmission to the support plate on the crossmember.
5. Raise the transmission with a jack.
6. Remove the nuts and bolts joining the support plate to the crossmember; remove the plate and the right gusset.
7. Remove the nuts and bolts joining the crossmember to the frame; remove the crossmember.

### 3.7 NP435 teardown order (S2, A)

1. Neutral. Remove the gearshift housing bolts and lift the housing off.
2. Lock the transmission in two gears and remove the output flange nut (flange versions).
3. Remove the extension (adapter) housing fasteners and the housing.
4. Slide the speedometer drive gear off (where fitted).
5. Remove the front bearing retainer bolts, the retainer and gaskets.
6. Turn the input gear so the notch in its clutch teeth lines up with the countershaft drive gear, then withdraw the input gear with its tapered bearing.
7. Remove the output shaft rear bearing snap ring and bearing.
8. Remove the roller thrust bearing from the front of the output shaft.
9. Slide the 3rd/4th synchronizer off the output shaft and out of the case.
10. Lift the output shaft out (note the paint marks on the clutching gear and shaft).
11. Remove the reverse idler shaft retainer at the rear of the case and pull the idler shaft with the puller tools.
12. Stand the case on its front; unbolt the countershaft rear bearing cap; remove cap, race, thrust bearing and gasket; lift the cluster gear out.

Gearshift housing teardown (S2): boot off; release the cap and remove the lever; remove the back-up lamp switch; extract the spiral pins from the 1st/2nd fork and gate; push that shifter shaft out the rear, forcing the plug out, while covering the detent hole so the ball and spring are caught; repeat for the 3rd/4th shaft, then the reverse shaft; remove the reverse plunger, clip and spring from the gate. On assembly the two interlock plungers go into their bores and the interlock pin into the 3rd/4th shaft.

### 3.8 BorgWarner 13-45 teardown order (S1, A; item numbers as in 1.9)

1. Rear yoke: nut 1, washer 2, yoke 4, seals 3 and 5.
2. Cover: 4WD switch 6 and both plugs 7; speedometer gear 8; twelve bolts 9 (releasing clips 10 and tag 11); pry the cover off at the bosses; from the cover remove needle bearing 13, snap ring 14, ball bearing 15; take magnet 17 from the case.
3. Lockup parts: shift hub 18, spring retainers 19, then collar 20 with fork 23 off the output shaft and rail 54; spring 21; fork facings 22.
4. Chain drive: snap ring 24 and washer 25 from the lower shaft; lift chain 26 with both sprockets 27 and 28 together; thrust washer 29.
5. Oil pump: four cap screws 30, rear cover 31, clamp 32 and coupling 34, housing 33, filter 35, two pins 36 and spring 37, front cover 38.
6. Snap ring 39, retainer and plate assembly 42, upper output shaft 43, needle bearing 41, dowel pins 44.
7. Reduction shift parts: klip ring 45, setscrew 46, shift lever 47, O-ring 48; withdraw the cam, rail, fork, input shaft and carrier (items 49 to 73) as one group, then separate: fork 59 off rail 54, crescent rings 49, rollers 50/52/58, cam 51, pins 53/57, facings 55, clip 56; input shaft assembly 60 out of carrier 64; then snap ring 65, ring gear 66, plate 67, snap ring 68, key 69, hub 70, thrust washers 71, sun gear 72, planet assembly 73; then thrust washer 74, ball 75, spring 76, cup plug 77.
8. Lower output: nut 78, washer 79, seal 80, yoke assembly 81, lower output shaft 84.
9. Case: breather barb 85, seal 87, snap ring 88, ball bearing 89, seal 90, bushing 91, dowel pins 92.

### 3.9 Driveshaft removal and installation (S8, A)

Fixed-yoke ends are released by disconnecting the shaft U-bolts (figure note). On installation the U-bolts and nuts clamp the U-joint to the yoke or pinion flange; torque is in table 1.11. Slip yoke splines are lubricated with ESA-M1C75-B grease. The text is written for the generic one-piece shaft; a 4x4-specific sequence was not found beyond the figure note about U-bolts at fixed yokes.

---

## 4. Conflicts between sources

| # | Topic | Source A says | Source B says | Status |
|---|---|---|---|---|
| 1 | Which transfer case a 1986 F-150 has | 1986 facts book: NPG 208 for F-150/F-250; Warner 1345 only F-250 HD/F-350 (S12) | Parts catalog: W1345 tag 6JA for "F150 except 4.11 axle, 86/87"; NP208 tags for F150 84/86 (S13) | Unresolved. Check the truck's tag |
| 2 | BW1345 plug torque | 14-22 lb-ft (19-30 Nm), BW manual section 2 (S1) | 10-20 lb-ft (13.6-27.1 Nm), BW manual section 5 and Table 5-1 (S1). A forum snippet quotes 15-25 ft-lb from Chilton (S20, C, not opened) | Unresolved; both printed in the same manual |
| 3 | BW1345 capacity | About 6.0 US pt (S1) | 6.5 pt (S11, S12) | Both recorded. Fill to the level plug either way |
| 4 | NP435 first gear | 6.69 (S11 1984; S18) | 6.68 (S12 1986; S17) | Rounding of about 6.685 per tooth counts (S16, derived) |
| 5 | NP435 third gear | 1.79 (S11, S12, S18); tooth counts give 1.785 (S16, derived) | 1.74 for "NP435E (Ford)" with 24-tooth third; 1.66 for NP435L (S17) | Factory sources agree on 1.79; S17 disagrees |
| 6 | NP435 transmission-to-clutch-housing torque | Fig. 1 screw 57661: 48-67 N·m (35-50 ft-lb) (S2) | Spec table "Bell Housing Mounting Bolts", 9/16-12: 70-110 ft-lb (95-149 N·m) (S2) | Unresolved; both printed in the same Ford section |
| 7 | NP435 top cover bolt count | Gasket has 8 holes (S16); specialists say eight bolts (S17, S18) | Catalog list 3B itemises 2 shoulder + 6 + 2 bolts = 10 (S16) | Unresolved. The catalog does not say where the two extra 1-1/8 in bolts go. Count the bolts on the truck |
| 8 | NP435 reverse idler support | Roller-bearing-type gear on a sleeve (S2); gear assembly "W/bearing" (S16) | "Bronze Bushing" in the data-book bearing table (S11); a reverse idler bushing 7143 is also catalogued for lists 3A/3B (S16) | Unresolved; the catalog lists both |
| 9 | NP435 capacity | 6.5 pt without extension, 7.0 pt with extension (S2) | 6.5 pt (S11, S12) | Which figure applies to the 4x4 adapter is not stated |
| 10 | NP435 lubricant | ESP-M2C83-C (S2) | 80W-90 or GL-4, mineral or para-synthetic (S17); straight 50W or 80W-90, non-hypoid recommended (S18) | Factory spec number is authoritative; viscosity equivalence not verified here |
| 11 | NP435 4x4 rear flange shape | Round adapter flange in the Ford figure as I read it (S2) | "Trapezoidal output flange" (S18) | Unresolved; check the part |
| 12 | NP435 output flange nut on 4x4 | Shop manual teardown mentions removing an output flange nut (S2) | Parts list 3B (4x4) lists no flange nut (S16) | The teardown text is generic; 4x4 has a splined output |
| 13 | Clutch alignment tool vs input shaft | Tool D79T-7550-A printed as 1-1/2 in outside diameter, 10 spline (S3) | Input shaft 1-1/16 in, 10 spline (S17, S18) | Not reconciled |
| 14 | Pressure plate bolt part number | Fig. 4 for 4.9L/5.0L/5.8L shows bolt 389571 (S3) | Catalog: 389571-S is the 11 in clutch bolt; 389572-S for 10-1/2 in and 12 in; a 10 in clutch is not named (S5) | Torque 20-29 ft-lb printed against 389571 only. Bolt for the 10 in clutch not confirmed |
| 15 | Clutch housing bolt number | 384739 in shop manual Fig. 4 as I read it (S3) | 385739-S in the catalog (S5) | Possibly my misreading of one digit in the scan; not confirmed |
| 16 | Pilot bearing basic number | 7120 (S3) | 7600 (S5) | Naming difference between shop manual and catalog |
| 17 | Rear mount arrangement | Shop manual 4x4 figure: bracket 7108, absorbers 6E039/6A061, support 5060, gussets 7R314/7F468 (S2) | 1985/86 4WD catalog illustration: bracket 7A033, insulator 6068, crossmember 6A023, gussets 6096 (S14) | The catalog illustration is the one dated 1985/86; the shop manual figure is from an undated printing. Torques 60-80 (388824) and 50-70 (45350) are printed only on the shop manual figures |
| 18 | Crossmember-to-frame hardware | N605815-S2 bolt M12 x 30 with N620483-S2 nut (catalog table, S14) | N802114-S or N802115-S with N800937-S (catalog illustration P-19097, S14) | Both in the same catalog section; not reconciled |
| 19 | NP435 standard or optional | T-18 standard, NP435 fleet option in 1986 (S12) | Task premise: NP435 fitted | Not a conflict in the data, but confirm the unit on the truck |

---

## 5. NOT FOUND / unverified

NP435
- Wrench sizes for every fastener (only the 4x2 flange nut, 1-1/16 in across flats, is printed).
- Number of transmission-to-clutch-housing bolts, and which of the two printed torques applies.
- Number, size and torque sequence of adapter-housing-to-case fasteners on the 4x4.
- Front bearing retainer bolt count for the 4x4 list (column blank; other lists print 4).
- Drain and fill plug positions on the case, drive type, and the thread for list 3B.
- Reverse idler gear tooth count.
- Factory shift-pattern diagram; position of first gear.
- Factory weight, overall length, and length including the 4x4 adapter.
- Viscosity grade behind Ford spec ESP-M2C83-C.
- Any New Process or Chrysler NP435 maker manual.
- Bolt count between the 4x4 adapter and the shifter bracket for the transfer case lever.

Clutch
- Flywheel bolt count, thread, and a factory torque for the 1986 4.9L (only a 1983 Bronco database value was found).
- Flywheel ring gear tooth count and flywheel diameter.
- Pressure plate bolt count and pattern; clutch housing-to-engine bolt count and threads.
- Dust shield fastener count and torque.
- Master cylinder mounting nut torque and thread.
- Disc spline count and hub diameter from a factory source.
- A parts catalog view of the slave cylinder on the 4.9L bell housing.

BorgWarner 1345
- Weight and overall dimensions.
- Thread, length and head size of the 12 case bolts, the plugs, the yoke nuts and the switch.
- Planetary and sprocket tooth counts, chain pitch and link count, input and output spline counts.
- Skid plate and heat shield fastener counts, sizes and torques.
- Support bracket bolt size and torque (count is 3).
- Shift linkage fastener torques.
- A Ford shop manual section for BW1345 removal on F-series; any Chilton or Haynes text (not accessed).

Driveshafts
- U-bolt thread size and count used on this truck's 1330 joints.
- Whether each end of each shaft is a U-bolt yoke or a flange on this truck (only the generic figure note was found).
- Location of the slip spline on each shaft beyond the type 4 / type 5 drawings.
- Text of catalog note 42 on the 84/85 front shaft row.

Rear support
- Fastener counts and torques for the 1985/86 4WD arrangement.
- Crossmember-to-frame bolt torque.

Commonly quoted, unverified (do not use without checking)
- BW1345 fill plug 15-25 ft-lb, attributed to Chilton in a forum post (S20, search-result snippet only, page not opened).
- BW1345 capacity "3 quart (6 pint)" and Dexron II on a specialist page (S20, snippet only, page not opened).
- Flywheel bolts 75-85 ft-lb for the 300 six, repeated in several forum threads citing Chilton (S20, snippets only).

---

## 6. Sources

All Gary's Garagemahal items are scans of Ford or BorgWarner publications. Documents embedded from OneDrive were read in the page's embedded viewer; the "resid" identifies the embedded document on that page.

| # | Source | What it is | Years / applications covered |
|---|---|---|---|
| S1 | https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/1345_transfer_case.pdf (linked from https://www.garysgaragemahal.com/transfer-cases.html) | BorgWarner Automotive "13-45 Transfer Case" service manual, Form No. 1337-3/89, 37 pages. Maker manual | BW 13-45 generally; notes differences for cases made before January 1987 |
| S2 | https://www.garysgaragemahal.com/np435.html (embedded document resid 80736256535317EF!17154) | Ford Truck Shop Manual, Section 16-25, "New Process 435 Four-Speed Transmission", 13 pages. Factory | Header: F-100 to F-350, Bronco, F-150 to F-350 (4x4). Host applies it to 1980-87 except 6.9L and 7.5L. No print year on pages |
| S3 | https://www.garysgaragemahal.com/clutches-and-linkage.html (resid ...!28088) | Ford Truck Shop Manual, Section 16-02, "Clutch", 4 pages. Factory | "Applies to all models"; hydraulic-era printing. Fig. 4 covers 4.9L, 5.0L, 5.8L in E/F-series and Bronco |
| S4 | https://www.garysgaragemahal.com/clutches-and-linkage.html (resid ...!28086) | Ford Truck Shop Manual, Section 16-04, "Hydraulic Clutch System", 4 pages. Factory | All models with manual transmission; Fig. 1 drawn for 6.9L diesel and 7.5L |
| S5 | https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/editor/300-six-windsor.jpg | Ford Master Parts Catalog illustration, "Clutch Disc, Pressure Plate and Housing". Factory parts catalog | 1980/87 E-F-U100/350, 6 cyl 230 and 300, 8 cyl 255, 302, 351W |
| S6 | https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/hydraulic-linkage-a_1.jpg (also -b_1.jpg, -c_1.jpg) | Ford Master Parts Catalog illustration, "Clutch and Brake Pedals - Hydraulic Actuated", pages A to C. Factory parts catalog | 1983/86 F-U150/350 |
| S7 | https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/published/7550.jpg and https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/published/bell-housings-updated.jpg (page https://www.garysgaragemahal.com/bell-housings.html) | Ford Master Parts Catalog tables: clutch disc 7550 / pressure plate 7563 applications; clutch housing 7505. Factory parts catalog | 1980-89 light truck |
| S8 | https://www.garysgaragemahal.com/drive-shafts.html (resid ...!28113) | Ford Truck Shop Manual, Part 15-60, "Driveshaft - Single Snap Ring Type U-Joint". Factory | E-100 to E-350, F-100 to F-350, Bronco |
| S9 | https://www.garysgaragemahal.com/drive-shafts.html (resid ...!28114) | Ford Truck Shop Manual, Part 15-66, "Driveshaft - Double Cardan-Type U-Joint". Factory | Bronco only (not F-150) |
| S10 | https://www.garysgaragemahal.com/drive-shafts.html (resid ...!27864 application chart; ...!27862 slip and flange yoke codes; ...!27863 U-joint codes); https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/published/illustration_4.jpg (shaft types); https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/646787577.jpg (U-joint size identification chart) | Ford Master Parts Catalog, Sections 46.1/46.2, drive shaft application chart and code lists, March 1994 final issue. Factory parts catalog | 1980/89 light truck; rows used are 1980/86 F150 4WD with NP435 / T-18 / O/D |
| S11 | https://www.garysgaragemahal.com/clutch-driveline-transmission.html (resid ...!32625) | Ford 1984 Light Truck Data Book, clutch, driveline and transmission pages (printed 7/83). Factory dealer data | 1984 model year |
| S12 | https://www.garysgaragemahal.com/transmission--transfer-case-ratios.html (resid ...!26198) | Ford 1986 Light Truck Facts book, drivetrain pages 52-56. Factory dealer data | 1986 model year |
| S13 | https://www.garysgaragemahal.com/transfer-cases.html (images https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/8415286.jpg and .../9225030.jpg) | Ford Master Parts Catalog transfer case model application chart. Factory parts catalog | 1980-89 light truck |
| S14 | https://www.garysgaragemahal.com/crossmembers.html (images .../85-86-all-ex-diesel-illustration-4wd_orig.jpg, .../300-1_orig.jpg, .../300-2_orig.jpg, .../300-gusset-1_orig.jpg under https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/) | Ford Master Parts Catalog illustration P-19097, "Engine Supports, Insulators and Related Parts (Rear)", plus the 6A023 crossmember and 6096 gusset tables. Factory parts catalog | Illustration: 1985/86 F-U150/350 4WD, 300, 302, 351, 460. Tables: 1980-89 |
| S15 | https://www.garysgaragemahal.com/skid-plates.html (images https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/editor/transfer-case-illustration.jpg and .../7e063_orig.jpg) | Ford Master Parts Catalog illustration P-15573, "Transfer Case Gearshift Mechanism and Supports - Part Time - Page A", plus the 7E063 skid plate table. Factory parts catalog | 1980/86 F-U150/350 |
| S16 | https://www.garysgaragemahal.com/manual-transmissions.html, document link https://1drv.ms/b/c/80736256535317ef/IQSiIMzYFk_HRbY5KhN_wE76AapHkidpPiXmnJ4wW9MPPtk ; application chart at https://www.garysgaragemahal.com/manual-transmission-applications.html (image .../application-chart-4_orig.jpg) | Ford Master Parts Catalog, Section 70.3, "New Process 4 Speed Transmission", parts lists 3A to 3M, 4 pages, March 1994 final issue; and the transmission model application chart. Factory parts catalog | 1980/89 light truck. List 3B = F150/350 and U150 4x4, 1980-86 |
| S17 | https://www.novak-adapt.com/knowledge/transmissions/manual/np435/ | Novak Conversions NP435 knowledge page. Specialist reference. Read through a fetch tool, so wording is as relayed | NP435 in general, with Ford notes (1966 to 1992 per the page) |
| S18 | https://www.f150hub.com/trans/np435.html | F150Hub NP435 specification page. Specialist reference | Ford NP435 in general |
| S19 | https://workshop-manuals.com/ford/bronco/l6-300_4.9l_vin_y_1-bbl/transmission_and_drivetrain/flywheel/component_information/specifications/ | Online repair-database page, flywheel specification. Repair database of unstated origin | 1983 Bronco, 4.9L VIN Y (not the 1986 F-150) |
| S20 | https://www.ford-trucks.com/forums/148499-torque-specifications-for-a-300-ci-six.html and similar threads; https://www.broncozone.com/goto/post?id=124891 ; https://www.f150hub.com/drivetrain/bw1345.html | Forum threads and one specialist page seen ONLY as search-result snippets; pages not opened. Forum / unverified | Various |
| S21 | https://www.garysgaragemahal.com/uploads/6/5/8/7/65879365/published/9b007-illustration.jpg | Ford Master Parts Catalog illustration P-18789, "Fuel Tank and Related Parts - Midship". Factory parts catalog. Layout note only | 1985 on F150/350 with 116 in and 138 in wheelbase |

Not accessed: Chilton, Haynes, Motor manuals (including AutoZone's Chilton pages), Advance Adapters, and any New Process or Chrysler NP435 manual.
