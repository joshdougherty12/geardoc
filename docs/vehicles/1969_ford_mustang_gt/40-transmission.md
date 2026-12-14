## Clutch, Toploader, shifter and driveshaft

From the clutch disc to the pinion flange: clutch, release bearing and fork, cast iron bellhousing, the Ford "Toploader" four-speed, its floor shifter and three rods, the rear mount and crossmember, and the one-piece driveshaft. All four forward gears are always in mesh and synchronized. **Reverse is the odd one: a sliding gear on the reverse idler moves forward until it meets teeth cut on the outside of the 1-2 synchronizer sleeve.** The one-piece case has no side cover; the only way in is the lid on top, which is where the name comes from.

Three Ford documents carry most of it: the recognition form Ford filed for the **1969 Mustang 351 fastback itself** (S4002: ratios, tooth counts, clutch), the form for the 1969 Boss 302 with a photograph of the bare gearbox (S4003), and the 1967 Mustang shop manual (S4001), which covers the same gearbox and prints its torques. **No 1969 shop manual could be read**, so no torque here rates better than B.

Elsewhere: the flywheel, rear plate and pilot bushing (`10-engine.md`); the pedal (`75-interior.md`) and the rods between it and the fork (`80-chassis.md`); both shift boots and their four floor screws (`75-interior.md`); the back-up lamp switch (`85-electrical.md`).

### Where the sources disagree with the brief

| Subject | The brief | The sources | What the model does |
| --- | --- | --- | --- |
| Top cover bolts | Nine | Ten on the four-speed: kits hold eight short and two long, and the gasket has ten bolt holes (S4009 S4010). Nine is the three-speed's number (S4021). | Ten |
| Tailhousing | Aluminum | Cast iron, part C4ZR-7A040-A (S4005 S4008) | Aluminum, as the brief says |
| Gear set | Close ratio | Ford's form lists the wide set (2.78) as the manual gearbox and the close set (2.32) as the alternative, both for the 351 (S4002). Tags: RUG-AG close, RUG-E3 wide (S4005). | Close, RUG-AG |
| Reverse lockout T-handle | Fitted | One article says the T-handle gave way to another fixture in 1968 and the lockout went altogether for 1969 (S4019), and an owner of a 351 four-speed found none (S4023). A retailer sells a 1968–69 lever with one (S4024). Ford's 1967 manual describes it (S4001). | Fitted |
| Clutch size | (not given) | 10.0 in on Ford's form (S4002), 11 in from parts sellers for a 351W (S4012) | 10.0 in |

### Specifications

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Gearbox | Ford four-speed Toploader; tag RUG-AG, close ratio | B | S4005 |
| Ratios | First 2.32, second 1.69, third 1.29, fourth 1.00, reverse 2.32 | A | S4001 S4002 |
| Not fitted to a 351 | The 1-3/8 in input shaft and 31-spline output: 428 and 429 cars only | B | S4005 |
| Case, tailhousing, retainer castings | C8AR-7006-D, C4ZR-7A040-A, C6AR-7050-F | B | S4005 |
| Speedometer drive gear | 7 teeth, for axles from 2.80 to 3.50 | B | S4008 |
| Oil | 4 US pints to the bottom of the filler hole. Specialists ask for 80W-90 GL-4, not GL-5 | B | S4001 S4009 |
| Countershaft and reverse idler end play | 0.004–0.018 in | B | S4001 |
| Synchronizers | Hub, sleeve, three inserts and two insert springs each; one bronze blocker ring per gear | B | S4001 |
| Bellhousing face and bore runout | 0.014 in at most; correct with shims of no more than 0.010 in | B | S4001 |
| Loose rollers | Input gear's bore 15; cluster 21 at each end; reverse idler 22 at each end | B | S4001 S4004 S4007 |
| Fork set screws and detents | Three square-head set screws; five identical detent plugs, one interlock pin | B | S4001 |
| Rotation | Seen from the front, the input, the output shaft and the driveshaft turn clockwise in every forward gear; the cluster always turns the other way | B | S4001 |

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `trans.input_teeth` | Input shaft gear | 23 teeth | A | S4002 S4006 |
| `trans.cluster_teeth_drive` | Cluster gear, driven by the input | 25 teeth | A | S4002 S4006 |
| `trans.cluster_teeth_third` | Cluster gear, third | 21 teeth | A | S4002 S4006 |
| `trans.cluster_teeth_second` | Cluster gear, second | 18 teeth | A | S4002 S4006 |
| `trans.cluster_teeth_first` | Cluster gear, first; also drives the reverse idler | 15 teeth | A | S4002 S4006 |
| `trans.third_teeth` | Third gear on the mainshaft | 25 teeth | A | S4002 S4006 |
| `trans.second_teeth` | Second gear on the mainshaft | 28 teeth | A | S4002 S4006 |
| `trans.first_teeth` | First gear on the mainshaft | 32 teeth | A | S4002 S4006 |
| `trans.idler_teeth` | Reverse idler's helical gear (a seller's listing) | 19 teeth | C | S4025 |
| `trans.reverse_slider_teeth` | Reverse sliding gear. **Derived:** Ford prints the ratio but leaves the teeth blank; 22 with the 19 and 37 gives 2.316 | 22 teeth | U | — |
| `trans.sleeve_reverse_teeth` | Teeth round the outside of the 1-2 sleeve, counted on a photograph, give or take one | 37 teeth | C | S4009 |
| `trans.input_splines` | Input shaft splines | 10 teeth | B | S4005 S4012 |
| `trans.input_spline_diameter` | Input shaft at its splines | 1.0625 in | B | S4005 S4012 |
| `trans.output_splines` | Output shaft splines | 28 teeth | B | S4005 |
| `trans.centre_distance` | Mainshaft to countershaft centers | 3.03 in | C | S4021 |
| `trans.tailhousing_length` | Tailhousing length | 14 in | B | S4005 S4008 |
| `trans.mount_station` | Front of the case to the rear mount | 13.25 in | B | S4016 |
| `trans.output_station` | Front of the case to the end of the output shaft | 24.125 in | B | S4016 |
| `trans.retainer_index_diameter` | Input bearing retainer flange, which centers the gearbox in the bellhousing | 4.875 in | B | S4005 |
| `trans.bell_depth` | Bellhousing, engine face to gearbox face | 6.25 in | B | S4018 |
| `trans.clutch.disc_diameter` | Clutch lining outside diameter | 10.0 in | A | S4002 |
| `trans.clutch.disc_inside_diameter` | Clutch lining inside diameter | 6.75 in | A | S4002 |
| `trans.clutch.fork_length` | Clutch fork length | 10.5 in | B | S4012 |
| `trans.shifter.gauge_pin` | Gauge pin for setting the shifter | 0.25 in | B | S4001 |
| `trans.shifter.handle_bolt_spacing` | The two handle bolts, center to center | 2.0 in | B | S4011 |
| `driveline.length` | Driveshaft, joint center to joint center (50-7/32) | 50.22 in | C | S4020 |
| `driveline.slip_yoke_barrel` | Slip yoke barrel outside diameter | 1.50 in | B | S4014 |
| `driveline.slip_yoke_length` | Slip yoke overall length (8-3/32) | 8.094 in | B | S4014 |
| `driveline.cap_small` | Joint caps, all but the pair at the pinion | 1.0625 in | B | S4014 |
| `driveline.cap_large` | Joint caps at the pinion | 1.125 in | B | S4014 |
| `driveline.cap_span` | Joint, across a pair of caps | 3.219 in | B | S4014 |
| `driveline.u_bolt_spacing` | U-bolt legs, center to center | 1.625 in | B | S4014 |

### Layout the model is built on

**Datum:** the input shaft's center line at the bellhousing's engine face. +X is the car's left, +Y the rear, +Z up, **square to the gearbox, not to the road**: the car tips the whole powertrain down 4.12° at the rear. On the car this point is X 0, Y 12.08, Z 14.79. "Y" below is always from this datum. Positions marked C were scaled off photographs, with the 1969 Ford photograph (S4003) preferred; U are estimates. Where a figure depends on the engine section (flywheel face, bolt pattern, pilot bore) the engine section wins.

#### Lengthwise and outside

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `trans.layout.flywheel_face` | Flywheel's clutch face (from the engine section's crank flange, flywheel and rear plate) | 1.42 in | U | — |
| `trans.layout.input_tip` | Input shaft tip, inside the pilot bushing | -0.35 in | U | — |
| `trans.layout.pilot_diameter` | Input shaft pilot diameter, from the tip to Y 0.45 | 0.668 in | U | — |
| `trans.layout.input_spline_start` | Input splines begin (Y) and run into the retainer sleeve | 0.60 in | U | — |
| `trans.layout.case_front` | Front face of the case and back of the bellhousing (Y) | 6.25 in | B | S4018 |
| `trans.layout.case_rear` | Rear face of the case (Y) | 16.25 in | C | S4003 |
| `trans.layout.mount_y` | Rear mount center (Y) | 19.5 in | B | S4016 |
| `trans.layout.tail_end` | End of the tailhousing (Y) | 30.25 in | B | S4005 S4016 |
| `trans.layout.slip_joint_y` | Front universal joint center (Y) | 33.8 in | U | — |
| `trans.layout.case_top` | Case top face, where the cover sits (Z) | 2.65 in | C | S4009 |
| `trans.layout.case_bottom` | Case underside (Z) | -5.6 in | C | S4003 |
| `trans.layout.case_left` | Case left wall, outside (X); the shift shaft bosses stand out to X 4.6 | 3.9 in | C | S4009 |
| `trans.layout.case_right` | Case right wall, outside (X) | -3.75 in | C | S4009 |
| `trans.layout.case_wall` | Case wall thickness | 0.30 in | U | — |
| `trans.layout.flange_thickness` | Case front flange thickness | 0.60 in | U | — |
| `trans.layout.flange_top` | Front flange top edge (Z), half-width 4.73 | 2.8 in | C | S4009 |
| `trans.layout.flange_waist` | Front flange half-width at its waist, at Z -1.0 | 3.2 in | C | S4009 |
| `trans.layout.flange_bottom` | Front flange bottom edge (Z), half-width 4.7 | -5.1 in | C | S4009 |
| `trans.layout.bell_bolt_x` | Gearbox to bellhousing bolts, each way from center | 4.2 in | C | S4009 |
| `trans.layout.bell_bolt_z_upper` | The upper pair (Z) | 1.95 in | C | S4009 |
| `trans.layout.bell_bolt_z_lower` | The lower pair (Z) | -4.3 in | C | S4009 |
| `trans.layout.retainer_bolt_circle` | Input bearing retainer bolts, at 45° to the upright, circle diameter | 3.8 in | C | S4009 |
| `trans.layout.retainer_tube` | Retainer sleeve outside diameter; the release bearing slides on it | 1.4375 in | U | — |
| `trans.layout.retainer_tip` | Retainer sleeve's front end (Y) | 2.4 in | U | — |
| `trans.layout.tail_collar` | Tailhousing diameter at the rear seal | 2.9 in | C | S4003 |
| `trans.layout.mount_pad_z` | Mount pad under the tailhousing (Z) | -2.55 in | C | S4003 |
| `trans.layout.shifter_boss_front` | Shifter boss, upper front: Y (Z 1.05, X 2.15) | 21.3 in | C | S4003 |
| `trans.layout.shifter_boss_rear` | Shifter bosses, upper rear and lower rear: Y (Z 1.05 and -1.1, X 2.15) | 24.9 in | C | S4003 |
| `trans.layout.fill_plug_y` | Filler plug, right wall (Y; Z -1.7) | 12.45 in | U | — |
| `trans.layout.tag_y` | Gearbox tag, right wall near the front (Y; Z -0.8) | 7.6 in | C | S4005 |

Ford says only that the filler plug is on the right side, with the oil level at its lower edge (S4001).

Bellhousing, in the plane of its engine face (all U; placed to fit the engine model's flange):

| Feature | X | Z |
| --- | --- | --- |
| Top pair of bolts | ±2.95 | 7.85 |
| Upper side pair | ±7.05 | 4.0 |
| Lower side pair | ±7.8 | 0.7 |
| Dowels | ±7.5 | 2.55 |
| Starter hole, 4.13 in across | −6.7 | −3.0 |
| Flange radius about Z 0.7, outside; inside radius about the crankshaft | 8.15 | 7.25 |

| Cover bolt | X | Y |
| --- | --- | --- |
| Right side, front to rear | −2.3 | 9.43, 11.93, 14.38 |
| Left side, front to rear | 2.9 | 9.34, 12.31, 14.83 |
| Rear edge, right and left | −1.04, 1.49 | 15.97 |
| Front corners, right and left (both corners are cut off at an angle) | −1.41, 1.71 | 7.50 |

| Tailhousing bolt | X | Z |
| --- | --- | --- |
| Upper left, upper right | 2.08, −1.92 | 1.73, 1.55 |
| Lower left, lower right | 2.68, −1.92 | −2.13, −1.78 |
| Bottom | 0.11 | −4.2 |

**How it looks.**

| Part | Shape |
| --- | --- |
| Bellhousing | Gray cast iron, a deep cone from a 17 in round engine flange to a nearly square gearbox face. Ribbed outside, open inside, a cooling slot at the top and two drain slots at the bottom. The starter's nose enters a 4.13 in hole low on the right. The clutch fork comes out of a window in the left wall, closed by a rubber boot. Six holes round the rim, two dowel holes. |
| Case | Gray cast iron, a straight-sided box 10 in long, all in one piece. Its front flange is wider than the box, like a butterfly, with two holes at each corner: only the outer four are used here. The top is open and flat. The left wall has two flat panels with a deep groove between them, and three round bosses in a line for the shift shafts. |
| Top cover | Flat pressed steel, bare, with rolled edges and a small vent dimple at its left front. Ten bolts. |
| Tailhousing | Wide and round at the case, then a tapering box with a flat left side carrying three raised bosses for the shifter, then a plain tube ending in a collar with the rear seal and its rubber dust lip. A flat pad underneath takes the mount. The speedometer cable enters its left side low down, just behind the case (U). |
| Outside levers | Three flat steel arms on the left wall, each on a slotted shaft with a nut. Front one 3-4 and rear one 1-2 stand up and lean back; **the middle one is reverse, shorter, and hangs down** (S4001 S4003). |
| Clutch cover | A black pressed steel dish, roughly six-sided, with three thick levers inside it pointing in at the release bearing. |
| Fork | A black pressed steel lever. Its inner end is a two-pronged yoke round the bearing hub, its outer tip has a dimple for the rod. |

#### Clutch

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `trans.layout.disc_thickness` | Clutch disc, clamped | 0.33 in | U | — |
| `trans.layout.pressure_ring_rear` | Pressure plate's iron ring, clamped: from Y 1.75 back to | 2.35 in | U | — |
| `trans.layout.cover_rear` | Clutch cover's highest point (Y) | 3.35 in | U | — |
| `trans.layout.cover_bolt_circle` | Clutch cover bolts, circle diameter (the engine model's flywheel is drilled to it) | 11.8 in | U | — |
| `trans.layout.finger_tip_y` | Release lever tips, clutch engaged (Y), 1.1 in out from the center | 3.10 in | U | — |
| `trans.layout.bearing_face_y` | Release bearing face, pedal up (Y); the hub is 1.3 in long behind it | 3.20 in | U | — |
| `trans.layout.bearing_travel` | Release bearing, forward, full pedal (the first 0.10 in is free) | 0.40 in | U | — |
| `trans.layout.fork_pivot_x` | Fork's pivot on the fulcrum bracket (X; Z 0) | 2.6 in | U | — |
| `trans.layout.fork_pivot_y` | Fork's pivot (Y) | 4.55 in | U | — |
| `trans.layout.fork_tip_x` | Fork's outer tip (X; Y 4.4, Z 0) | 10.0 in | U | — |
| `trans.layout.fork_swing` | Fork swing, full pedal: the outer tip goes 1.1 in back, the yoke 0.40 in forward | 8.7 deg | U | — |
| `trans.layout.ring_lift` | Pressure ring, backward, full pedal | 0.06 in | U | — |
| `trans.layout.fork_window_y` | Window in the left wall, middle (Y); 2.2 in long, 2.0 high, at X 6.6 | 4.7 in | U | — |

Pedal down: fork turns about the pivot (seen from above, its left end goes to the rear), bearing slides forward on the retainer sleeve, the three levers' tips go forward and their outer ends lift the pressure ring back off the disc. Disc and input shaft are then free of the flywheel; flywheel, cover, ring and levers go on turning with the engine.

#### Gears

Four parallel shafts, all running front to rear:

| Shaft | X | Z | Turns |
| --- | --- | --- | --- |
| Input and output shafts (the output's front end runs in the input gear) | 0 | 0 | Input with the disc; output at the selected ratio |
| Countershaft: fixed, the cluster turns on it | −0.78 | −2.93 | Cluster always, opposite to the input |
| Reverse idler shaft: fixed, the idler and sliding gear turn on it | 1.38 | −3.27 | Always, in the input's direction |

Gear pitch diameters and positions (Y, front edge to rear edge). Outside diameter is the pitch diameter plus 0.2 in. The helical teeth lean about 25° (U): **left-hand on the input, mainshaft and idler gears, right-hand on the cluster** (seen on photographs, S4009); the reverse teeth on the slider and sleeve are straight.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `trans.layout.input_gear_pd` | Input gear pitch diameter (Y 6.90 to 7.67) | 2.904 in | U | — |
| `trans.layout.cluster_drive_pd` | Cluster 25-tooth gear (Y 6.87 to 7.70) | 3.156 in | U | — |
| `trans.layout.third_pd` | Third gear, mainshaft (Y 9.80 to 10.83) | 3.293 in | U | — |
| `trans.layout.cluster_third_pd` | Cluster 21-tooth gear | 2.767 in | U | — |
| `trans.layout.second_pd` | Second gear, mainshaft (Y 10.91 to 12.01) | 3.689 in | U | — |
| `trans.layout.cluster_second_pd` | Cluster 18-tooth gear | 2.371 in | U | — |
| `trans.layout.first_pd` | First gear, mainshaft (Y 14.35 to 15.40) | 4.126 in | U | — |
| `trans.layout.cluster_first_pd` | Cluster 15-tooth gear (same Y) | 1.934 in | U | — |
| `trans.layout.idler_pd` | Reverse idler's helical gear (Y 14.35 to 15.40), meshing with the cluster's 15-tooth gear | 2.45 in | U | — |
| `trans.layout.slider_pd` | Reverse sliding gear | 2.647 in | U | — |
| `trans.layout.sleeve_reverse_pd` | Reverse teeth on the 1-2 sleeve | 4.451 in | U | — |
| `trans.layout.sleeve_34_od` | 3-4 sleeve outside diameter | 3.6 in | U | — |
| `trans.layout.shaft_diameter` | Countershaft and idler shaft diameter | 0.80 in | U | — |

Mainshaft stack, front to rear (order S4001, B; positions scaled from photographs of the parts and case, C):

| Y | Part |
| --- | --- |
| 6.10 to 6.85 | Input bearing in the case front; snap ring in its rim, another on the shaft in front of it |
| 6.90 to 7.95 | Input gear, with fourth's dog teeth and cone behind it; 15 rollers in its bore carry the output shaft's nose |
| 7.97 to 8.27 | Fourth blocker ring |
| 8.23 to 9.37 | 3-4 hub and sleeve (hub 8.30 to 9.30; fork groove 8.60 to 9.10). The snap ring in front of it holds the front half of the stack |
| 9.33 to 9.63 | Third blocker ring |
| 9.63 to 10.83 | Third gear, dog teeth to the front |
| 10.83 to 10.91 | Snap ring, then a thrust washer |
| 10.91 to 12.20 | Second gear, dog teeth to the rear |
| 12.22 to 12.52 | Second blocker ring; snap ring in front of the hub |
| 12.42 to 13.87 | 1-2 hub and sleeve. **Reverse teeth on the front half (12.55 to 13.20), fork groove behind them (13.35 to 13.75).** The hub is a press fit on the shaft |
| 13.65 to 13.95 | First blocker ring |
| 13.97 to 15.40 | First gear, dog teeth to the front |
| 15.40 to 15.50 | Thrust washer |
| 15.50 to 16.33 | Rear bearing in the case rear, snap ring in its rim, another on the shaft |
| 17.0 to 17.9 | Speedometer drive gear, held by a ball and a snap ring |
| 25.6 to 30.4 | Output splines, with a rubber seal in the shaft's end |

The cluster is one piece of iron from Y 6.67 to 15.55. The idler is one piece too: helical gear at the rear, a long splined nose in front of it (Y 11.75 to 14.35). The sliding gear rides that nose, fork groove to the front: groove at Y 13.25 to 13.70 and teeth at 13.71 to 14.31 in neutral.

Speeds, for an input turning at 1.0 (minus: opposite to the engine). All these gears turn whenever the input does, whatever gear is selected:

| Part | Speed |
| --- | --- |
| Cluster | −0.920 |
| Third, second, first gear on the mainshaft | 0.773, 0.591, 0.431 |
| Reverse idler and sliding gear | 0.726 |
| Output shaft, both hubs and sleeves, speedometer gear, driveshaft: 1st, 2nd, 3rd, 4th, R, N | 0.431, 0.591, 0.773, 1.000, −0.432, not driven |

#### Shift parts inside the case

The three rails lie along the left wall, one above another, at X 2.70. From the top: 1-2, 3-4, reverse. Each carries one fork, locked to it by a set screw, and slides with it.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `trans.layout.rail_diameter` | Shift rail diameter | 0.625 in | U | — |
| `trans.layout.rail_x` | Shift rails (X) | 2.70 in | C | S4009 |
| `trans.layout.rail_12_z` | 1-2 rail (Z); it runs from Y 9.65 to 16.65 | 0.35 in | C | S4009 |
| `trans.layout.rail_34_z` | 3-4 rail (Z); it runs from Y 6.75 to 11.35, behind a plug in the case front | -0.40 in | C | S4009 |
| `trans.layout.rail_rev_z` | Reverse rail (Z); it runs from Y 9.95 to 16.22 | -1.23 in | C | S4009 |
| `trans.layout.detent_y` | Detent and interlock bore, straight down through the rails (Y) | 10.75 in | C | S4003 |
| `trans.layout.detent_bolt_z` | 3-4 detent bolt in the left wall at the same Y (Z) | -0.56 in | C | S4003 |
| `trans.layout.sleeve_travel` | 1-2 and 3-4 sleeves, forks and rails, each way from neutral | 0.40 in | U | — |
| `trans.layout.slider_travel` | Reverse sliding gear, fork and rail, forward only | 1.00 in | U | — |
| `trans.layout.cam_arm` | Arm inside the case, shaft center to the rail's notch | 1.3 in | U | — |

**Detents and interlock.** One bore runs down through the case wall past all three rails. From the top: a long spring and a plug that drops into the 1-2 rail's notches; a plug between the 1-2 and 3-4 rails; the interlock pin through the 3-4 rail; a plug between the 3-4 and reverse rails; and a last plug with a spring under the reverse rail. A fifth plug and spring behind the side bolt hold the 3-4 rail. The middle plugs and the pin together let only one rail leave neutral at a time. In 1967 the top spring was held by a set screw; on later cases, this one included, the top cover holds it down (S4001 S4009).

**The inside arms:** 3-4 and 1-2 point up, reverse points down (S4001).

#### Outside levers, rods and shifter

Lever shafts all at Z −0.95, coming out through the left wall; the levers turn about X.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `trans.layout.lever_34_y` | 3-4 lever shaft (Y) | 8.75 in | C | S4003 |
| `trans.layout.lever_rev_y` | Reverse lever shaft (Y) | 12.45 in | C | S4003 |
| `trans.layout.lever_12_y` | 1-2 lever shaft (Y) | 13.75 in | C | S4003 |
| `trans.layout.lever_x` | Plane of the levers (X) | 4.6 in | C | S4009 |
| `trans.layout.lever_length` | 3-4 and 1-2 levers, shaft to rod pin | 2.5 in | C | S4003 |
| `trans.layout.lever_rev_length` | Reverse lever, shaft to rod pin | 1.6 in | C | S4003 |
| `trans.layout.lever_34_lean` | 3-4 lever in neutral, leaning back from straight up (the photograph shows about 55°, taken to be third gear) | 35 deg | U | — |
| `trans.layout.lever_12_lean` | 1-2 lever in neutral, leaning back from straight up | 23 deg | C | S4003 |
| `trans.layout.lever_rev_lean` | Reverse lever in neutral, leaning back from straight down | 22 deg | C | S4003 |
| `trans.layout.lever_swing` | 3-4 and 1-2 levers, each way | 18 deg | U | — |
| `trans.layout.lever_rev_swing` | Reverse lever, forward only | 45 deg | U | — |
| `trans.layout.rod_34_length` | 3-4 rod, end to end: the longest, arched upward near its front | 17.4 in | C | S4011 |
| `trans.layout.rod_12_length` | 1-2 rod, nearly straight | 12.5 in | B | S4011 |
| `trans.layout.rod_rev_length` | Reverse rod, cranked up toward the shifter (15-3/8) | 15.375 in | B | S4011 |
| `trans.layout.rod_diameter` | Rod diameter | 0.375 in | U | — |
| `trans.layout.rod_plane_34` | Planes of the rods (X) at the gearbox: 3-4 outermost at this, 1-2 and reverse at 5.0; at the shifter 4.37, 3.62 and 2.82 | 5.5 in | U | — |
| `trans.layout.shifter_pivot_y` | Shifter's cross-shaft (Y; X 1.8 to 4.3, its end held in the trunnion) | 27.0 in | U | — |
| `trans.layout.shifter_pivot_z` | Shifter's cross-shaft (Z): kept low, under the tunnel | 2.1 in | U | — |
| `trans.layout.selector_arm` | 1-2 and 3-4 selector levers, cross-shaft down to the rod stud | 2.45 in | U | — |
| `trans.layout.selector_rev_arm` | Reverse selector lever, down and 10° back | 3.3 in | U | — |
| `trans.layout.handle_bolt_z` | The two handle bolts, at X 1.75, up the handle, which leans back 12° (the upper one's Z; the other is 2 in below it) | 5.9 in | U | — |
| `trans.layout.knob_y` | Knob center, neutral (Y; X 0.7) | 33.4 in | U | — |
| `trans.layout.knob_z` | Knob center, neutral (Z) | 15.6 in | U | — |
| `trans.layout.throw` | Shift lever, each way from neutral, fore and aft (the knob moves about 4.3 in) | 18 deg | U | — |
| `trans.layout.throw_reverse` | Shift lever, back from neutral, for reverse | 21 deg | U | — |
| `trans.layout.gate_spacing` | Knob, sideways between the 1-2 and 3-4 gates | 1.1 in | U | — |
| `trans.layout.gate_reverse` | Knob, sideways from the 1-2 gate to the reverse gate, farther left | 1.3 in | U | — |
| `trans.layout.t_handle_lift` | T-handle, lifted to clear the lockout | 0.6 in | U | — |

**The shifter.** A pressed steel bracket bolts to the three bosses on the tailhousing's left side and reaches back to a cross-shaft with the lever on top and three selector levers hanging from it. From the gearbox outward: reverse, then the fixed neutral plate, 1-2, 3-4, then a retainer, spring, washer and snap ring (S4001). One spring centers the lever sideways between the 1-2 and 3-4 gates and a stiffer one resists the reverse gate (owners' accounts, S4023). The lever can rock sideways in its trunnion; that slides a tongue into one selector lever's slot at a time, and fore-and-aft then swings that lever. A stud on each selector lever carries the slotted flat end of a rod, held by a nut: **the slot is the adjustment**. The front end of each rod is bent into a pin, pushed through a bronze bushing in the outside lever and kept there by a hairpin clip with a wave washer and a flat washer. A thin steel brace rod stiffens the bracket (S4011).

**The lever and T-handle.** Chrome lever, its flat foot bolted with two bolts to a plate that hangs on the trunnion's long pin and leans back 12°; the lever rocks sideways with that plate between the trunnion's cheeks. From the foot it slopes back about 3-1/4 in, then runs nearly straight up to the knob, passing through the console's boot opening (`cabin.layout.boot_opening`). The cross-shaft sits low, under the tunnel, so the floor's and the carpet's opening has to reach forward of the lever's foot. Round wood-look knob with the shift pattern on top, a chrome lock nut under it. The T-handle is a chrome cross-bar 2.6 in wide on a sleeve round the lever, drawn 2.2 in below the knob's center so that it can lift under the knob's nut. Pulling it up with two fingers draws a rod, drawn down the lever's inboard side, that lifts a spring-loaded plunger out of the way at the lever's foot; only then can the lever go past the 1-2 gate into the reverse gate. Let go, and it drops back (its detail is drawn by estimate).

**Pattern: first and third forward, second and fourth back, reverse far left and back, beside second.** A 1967–68 knob shows it, owners say it held through 1969 and changed in 1970 with the Hurst shifter (S4011 S4023), and Ford's 1969 photograph has the reverse lever hanging down, which is the arrangement that gives it (S4003).

| Gear | Knob | Outside lever that moves | Its rod | Inside |
| --- | --- | --- | --- | --- |
| N | Middle, upright | None | — | Both sleeves centered, sliding gear back |
| 1 | Left gate, forward | Rear (1-2), top goes **back** 18° | Back | 1-2 sleeve 0.40 to the **rear**, onto first gear |
| 2 | Left gate, back | Rear (1-2), top goes **forward** 18° | Forward | 1-2 sleeve 0.40 **forward**, onto second gear |
| 3 | Right gate, forward | Front (3-4), top goes **back** 18° | Back | 3-4 sleeve 0.40 to the **rear**, onto third gear |
| 4 | Right gate, back | Front (3-4), top goes **forward** 18° | Forward | 3-4 sleeve 0.40 **forward**, onto the input gear: straight through |
| R | T-handle up, far left, back | Middle (reverse), its hanging end goes **forward** 45° | Forward | Sliding gear 1.00 **forward**; 1-2 sleeve stays in the middle |

Which sleeve goes which way is Ford's own description (S4001, B). The rods move the same way as the outside levers' ends and opposite to the knob, because the selector levers hang below the cross-shaft. Let each rod follow its lever's pin; the small mismatch at the shifter end is the rod's own angle.

**How reverse engages.** In neutral the output shaft is still and the 1-2 sleeve is centered. The idler, driven by the cluster's first gear, is already turning the same way as the engine, and the sliding gear turns with it on its splines. The reverse lever's inside arm, which points down, pushes the reverse rail and fork forward; the sliding gear runs forward along the idler's nose until its straight teeth enter the straight teeth round the front half of the 1-2 sleeve. The sleeve is splined to the hub and the hub to the output shaft, so the shaft turns backward: input, cluster, idler, sliding gear, sleeve, output. Nothing synchronizes it, so the car must be still. A 1-2 sleeve out of neutral would stop the teeth meeting; the interlock prevents that.

#### Mount, crossmember and driveshaft

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `trans.layout.insulator_bottom` | Mount, from the pad at Z -2.55 down to | -4.2 in | U | — |
| `trans.layout.crossmember_bottom` | Crossmember underside (Z) | -5.7 in | U | — |
| `trans.layout.crossmember_span` | Crossmember, end to end | 22 in | C | S4013 |
| `trans.layout.crossmember_bolt_x` | The bolt through each end, lying fore and aft (X, each way; Z -5.9) | 10.5 in | U | — |
| `driveline.layout.tube_diameter` | Driveshaft tube diameter | 3.0 in | U | — |
| `driveline.layout.rear_joint_x` | Rear joint center, on the gearbox's axes (X) | -1.0 in | U | — |
| `driveline.layout.rear_joint_y` | Rear joint center (Y) | 84.0 in | U | — |
| `driveline.layout.rear_joint_z` | Rear joint center (Z) | 2.0 in | U | — |

The rear joint's place is the axle section's (X −1.0, Y 96.0, Z 10.75 on the car), turned onto these axes. Front joint to rear joint comes to 50.25 in, against 50-7/32 from an owner.

**Crossmember.** Black pressed steel: two flanged rails joined by a web, dipping in the middle like a saddle, with the mount's two studs through slots in the web. Each end turns into an ear clamped in a bracket on the floor by one long bolt. **The right side's bolt has a flat washer; the left has none** (S4013). The mount is a block of rubber between two steel plates: two bolts up into the tailhousing, two studs down.

**Driveshaft.** One plain steel tube with a forked yoke welded in each end. The slip yoke's smooth barrel goes into the tailhousing through the rear seal, onto the output splines, and moves in and out as the axle does. Both joints are the cross type. The front joint's caps are held by outside clips; at the rear, two caps are in the shaft with clips and the other two lie in saddles on the pinion flange under two U-bolts. The shaft is balanced; Ford painted a yellow mark on the rear yoke and one on the flange, and they go back in line (S4001).

### Part tree

```parttree
trans | Clutch, Toploader and shifter | - | asset:ford_toploader_4spd
  trans.clutch | Clutch and bellhousing | -
    trans.clutch.dust_shield | Clutch fork boot | rubber_black
    trans.clutch.release_bearing | Release bearing and hub | steel_machined
    trans.clutch.release_lever | Clutch fork | steel_black_oxide
    trans.clutch.fork_spring | Clutch fork retaining spring | steel_machined
    trans.clutch.fulcrum | Clutch fork fulcrum bracket | steel_stamped
    trans.clutch.housing | Bellhousing | cast_iron
    trans.clutch.pressure_plate | Clutch cover and springs | steel_black_oxide
    trans.clutch.release_finger_{1..3} | Clutch release lever {1..3} | steel_machined
    trans.clutch.pressure_ring | Pressure plate | cast_iron_machined
    trans.clutch.disc | Clutch disc | friction_lining
  trans.shifter | Floor shifter and rods | -
    trans.shifter.knob | Shift knob | woodgrain
    trans.shifter.t_handle | Reverse lockout T-handle | chrome
    trans.shifter.lockout_rod | Reverse lockout rod | steel_machined
    trans.shifter.lockout_plunger | Reverse lockout plunger and spring | steel_machined
    trans.shifter.lever | Shift lever | chrome
    trans.shifter.trunnion | Shift lever trunnion | steel_machined
    trans.shifter.pivot_pin_long | Trunnion pivot pin | steel_machined
    trans.shifter.pivot_pin_short | Selector shaft pin | steel_machined
    trans.shifter.selector_snap_ring | Selector shaft snap ring | steel_machined
    trans.shifter.selector_washer | Selector shaft washer | steel_machined
    trans.shifter.selector_spring | Selector shaft spring | steel_machined
    trans.shifter.selector_retainer | Selector lever retainer | steel_stamped
    trans.shifter.selector_34 | Third and fourth selector lever | steel_machined
    trans.shifter.selector_12 | First and second selector lever | steel_machined
    trans.shifter.neutral_plate | Neutral index plate | steel_stamped
    trans.shifter.selector_rev | Reverse selector lever | steel_machined
    trans.shifter.selector_shaft | Selector shaft | steel_machined
    trans.shifter.bracket | Shifter bracket | steel_black_oxide
    trans.shifter.brace | Shifter brace rod | steel_machined
    trans.shifter.backup_bracket | Back-up lamp switch bracket | steel_stamped
    trans.shifter.rod_{34,12,rev} | {Third and fourth,First and second,Reverse} shift rod | steel_machined
    trans.shifter.rod_clip_{34,12,rev} | {Third and fourth,First and second,Reverse} rod clip and washers | zinc_plated
    trans.shifter.rod_stud_{34,12,rev} | {Third and fourth,First and second,Reverse} rod adjusting stud | zinc_plated
  trans.top | Top cover, forks and rails | -
    trans.top.cover | Case top cover | steel_stamped
    trans.top.gasket | Top cover gasket | gasket_paper | gasket
    trans.top.lever_{34,rev,12} | {Third and fourth,Reverse,First and second} outside shift lever | steel_black_oxide
    trans.top.cam_{34,rev,12} | {Third and fourth,Reverse,First and second} shift shaft and inside arm | steel_machined
    trans.top.cam_seal_{34,rev,12} | {Third and fourth,Reverse,First and second} shift shaft O-ring | rubber_black | gasket
    trans.top.rail_{12,34,rev} | {First and second,Third and fourth,Reverse} shift rail | steel_machined
    trans.top.fork_{12,34,rev} | {First and second,Third and fourth,Reverse} shift fork | cast_iron_machined
    trans.top.rail_plug | Expansion plug, 3-4 rail | steel_stamped
    trans.top.detent_bolt | 3-4 rail detent bolt | steel_black_oxide | threaded
    trans.top.detent_spring_{top,side,bottom} | {Top,Side,Bottom} detent spring | steel_machined
    trans.top.detent_plug_{top,side,bottom} | {Top,Side,Bottom} detent plug | steel_machined
    trans.top.interlock_plug_{upper,lower} | {Upper,Lower} interlock plug | steel_machined
    trans.top.interlock_pin | Interlock pin | steel_machined
  trans.case | Toploader case and gears | -
    trans.case.tag | Transmission tag | zinc_plated
    trans.case.fill_plug | Filler plug | steel_black_oxide | threaded
    trans.case.drain_plug | Magnetic drain plug | steel_black_oxide | threaded
    trans.case.front_retainer | Input bearing retainer | cast_iron_machined
    trans.case.front_retainer_gasket | Input bearing retainer gasket | gasket_paper | gasket
    trans.case.front_seal | Input shaft seal | rubber_black | gasket
    trans.case.tailhousing | Tailhousing | aluminum_cast
    trans.case.tailhousing_gasket | Tailhousing gasket | gasket_paper | gasket
    trans.case.tail_bushing | Tailhousing bushing | brass
    trans.case.rear_seal | Tailhousing oil seal | rubber_black | gasket
    trans.case.speedo_retainer | Speedometer cable retainer | steel_stamped
    trans.case.speedo_driven | Speedometer driven gear and O-ring | plastic_natural
    trans.case.speedo_snap_ring | Speedometer gear snap ring | steel_machined
    trans.case.speedo_drive | Speedometer drive gear | steel_machined
    trans.case.speedo_ball | Speedometer gear ball | steel_machined
    trans.case.rear_bearing_rim_ring | Rear bearing rim snap ring | steel_machined
    trans.case.rear_bearing_snap_ring | Rear bearing shaft snap ring | steel_machined
    trans.case.rear_bearing | Output shaft bearing | steel_machined
    trans.case.input_rim_ring | Input bearing rim snap ring | steel_machined
    trans.case.input_snap_ring | Input shaft snap ring | steel_machined
    trans.case.input_bearing | Input shaft bearing | steel_machined
    trans.case.input_shaft | Input shaft and gear | steel_machined
    trans.case.pilot_rollers | Output shaft pilot roller | steel_machined | x15
    trans.case.blocker_{4,3,2,1} | {Fourth,Third,Second,First} blocker ring | brass
    trans.case.sync_34_snap_ring | 3-4 synchronizer snap ring | steel_machined
    trans.case.sync_34_hub | 3-4 synchronizer hub | steel_machined
    trans.case.sync_34_sleeve | 3-4 synchronizer sleeve | steel_machined
    trans.case.sync_34_insert | 3-4 synchronizer insert | steel_machined | x3
    trans.case.sync_34_spring | 3-4 insert spring | steel_machined | x2
    trans.case.gear_3rd | Third gear | steel_machined
    trans.case.gear_2nd_snap_ring | Second gear snap ring | steel_machined
    trans.case.gear_2nd_washer | Second gear thrust washer | steel_machined
    trans.case.gear_2nd | Second gear | steel_machined
    trans.case.sync_12_snap_ring | 1-2 synchronizer snap ring | steel_machined
    trans.case.sync_12_hub | 1-2 synchronizer hub | steel_machined
    trans.case.sync_12_sleeve | 1-2 synchronizer sleeve with reverse teeth | steel_machined
    trans.case.sync_12_insert | 1-2 synchronizer insert | steel_machined | x3
    trans.case.sync_12_spring | 1-2 insert spring | steel_machined | x2
    trans.case.gear_1st | First gear | steel_machined
    trans.case.gear_1st_washer | First gear thrust washer | steel_machined
    trans.case.output_seal | Output shaft spline seal | rubber_black | gasket
    trans.case.output_shaft | Output shaft | steel_machined
    trans.case.idler_shaft | Reverse idler shaft | steel_machined
    trans.case.idler_gear | Reverse idler gear | steel_machined
    trans.case.reverse_slider | Reverse sliding gear | steel_machined
    trans.case.idler_rollers | Reverse idler roller | steel_machined | x44
    trans.case.idler_roller_washer | Reverse idler roller washer | steel_machined | x2
    trans.case.idler_thrust_washer_{front,rear} | Reverse idler {front,rear} thrust washer | brass
    trans.case.countershaft | Countershaft | steel_machined
    trans.case.cluster_gear | Cluster gear | steel_machined
    trans.case.cluster_rollers | Cluster gear roller | steel_machined | x42
    trans.case.cluster_roller_washer | Cluster gear roller washer | steel_machined | x2
    trans.case.counter_thrust_washer_{front,rear} | Cluster gear {front,rear} thrust washer | brass
    trans.case.housing | Transmission case | cast_iron
  trans.support | Rear mount and crossmember | -
    trans.support.crossmember | Transmission crossmember | paint_chassis_black
    trans.support.insulator | Transmission mount | rubber_black
```

```parttree
driveline | Driveshaft | - | asset:ford_toploader_4spd
  driveline.u_bolt_{1,2} | Rear joint U-bolt {1,2} | zinc_plated
  driveline.slip_yoke | Slip yoke | steel_machined
  driveline.rear_joint_case | Front universal joint | steel_machined
  driveline.rear_joint_case_clips | Front joint cap clip | steel_machined | x4
  driveline.rear_joint_axle | Rear universal joint | steel_machined
  driveline.rear_joint_axle_clips | Rear joint cap clip | steel_machined | x2
  driveline.rear_shaft | Driveshaft | steel_machined
```

### Fasteners

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `trans.clutch.housing.engine_bolt` | Bellhousing to engine bolts | 6 | 7/16-14 with lock washers: four 2-1/4 in, two 1-1/2 in | 40–50 ft-lb | any | B | S4001 S4010 S4015 | The bellhousing's two dowels must be in the block. |
| `trans.clutch.housing.plate_bolt` | Engine rear plate to bellhousing bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S4001 | Count not found: at the lower front of the bellhousing, screwed in from the front. |
| `trans.clutch.pressure_plate.bolt` | Clutch cover to flywheel bolts | 6 | 5/16-18 × 13/16 in, shouldered, grade 5, with lock washers | 12–20 ft-lb | sequence | B | S4001 S4012 | Disputed: Ford's 1967 manual 12–20; sellers of the bolts print 23–28, 30–35 and 35. Mark the cover and flywheel first; center the disc with an arbor. |
| `trans.case.housing.clutch_housing_bolt` | Transmission to bellhousing bolts | 4 | 1/2 in with lock washers | 37–42 ft-lb | any | B | S4001 S4010 S4022 | Never let the gearbox hang by the input shaft. Pull it up by hand, not with the bolts. |
| `trans.top.cover.bolt` | Top cover bolts | 10 | Eight short, two long; hex head; thread not published | 14–19 ft-lb | any | B | S4001 S4009 S4010 | Sealer on the threads. |
| `trans.case.front_retainer.bolt` | Input bearing retainer bolts | 4 | Not published | 19–25 ft-lb | any | B | S4001 S4007 S4022 | Sealer on the threads. |
| `trans.case.tailhousing.bolt` | Tailhousing bolts | 5 | Not published; with lock washers | 42–50 ft-lb | any | B | S4001 S4010 S4022 | Sealer on the threads. One article says four; the kit and the gasket have five. |
| `trans.top.fork_{12,34,rev}.set_screw` | {First and second,Third and fourth,Reverse} fork set screw | 1 | Square head | 10–18 ft-lb | single | B | S4001 | |
| `trans.top.lever_{34,rev,12}.nut` | {Third and fourth,Reverse,First and second} outside lever nut | 1 | Hex nut with lock washer and flat washer | 18–23 ft-lb | single | B | S4001 S4010 | |
| `trans.case.speedo_retainer.bolt` | Speedometer cable retainer bolt | TBD | Not published | 3.0–4.5 ft-lb | any | B | S4001 S4022 | Count not found; one is usual. |
| `trans.shifter.bracket.bolt` | Shifter bracket to tailhousing bolts | 3 | Hex flange head | 96–144 in-lb | any | B | S4001 S4006 S4011 | That is 8–12 ft-lb. |
| `trans.shifter.selector_retainer.bolt` | Selector lever retainer bolts | 2 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S4001 | |
| `trans.shifter.lever.bolt` | Shift lever bolts | 2 | Shoulder bolts with washers, 2 in apart | Standard Grade 5/8 fastener torque by diameter | any | B | S4001 S4011 | Above the floor, under the boot. |
| `trans.shifter.rod_{34,12,rev}.nut` | {Third and fourth,First and second,Reverse} shift rod nut | 1 | Flanged lock nut | Standard Grade 5/8 fastener torque by diameter | single | B | S4001 S4011 | The adjustment: tighten with the gauge pin in. |
| `trans.shifter.knob.nut` | Shift knob lock nut | 1 | 1/2-20, chrome | No published torque | single | B | S4011 | |
| `trans.shifter.backup_bracket.screw` | Back-up switch bracket screws | TBD | Not published | No published torque | any | B | S4011 | Count not found. |
| `trans.support.insulator.bolt` | Mount to tailhousing bolts | 2 | Hex head with captive lock washer | 30–42 ft-lb | any | B | S4001 S4013 | Ford's 1967 figure for a 289 Mustang. |
| `trans.support.insulator.nut` | Mount to crossmember nuts | 2 | Hex nut with flat washer | 25–35 ft-lb | any | B | S4001 S4013 | |
| `trans.support.crossmember.bolt` | Crossmember bolts and nuts | 2 | Long flange-head bolts; a flat washer on the right side only | 20–30 ft-lb | any | B | S4001 S4013 | Ford's 1967 figure for a 289 Mustang with a manual transmission. Leave loose until the mount lines up. |
| `driveline.u_bolt_{1,2}.nut` | Rear joint U-bolt {1,2} nuts | 2 | 5/16-24 lock nut | 12–15 ft-lb | any | B | S4001 S4014 | Turn them down evenly. Too tight crushes the caps. |

Sequence for the clutch cover, positions counted clockwise from the top as seen from the rear:

```seq
group: trans.clutch.pressure_plate.bolt
positions: 1 just right of the top, then clockwise to 6, seen from the rear
tighten: 1, 4, 2, 5, 3, 6
loosen: 1, 4, 2, 5, 3, 6
steps: A few turns each until the cover meets the flywheel | 12–20 ft-lb
```

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `trans.case.fill_plug` | Square head; thread not published | 10–20 ft-lb | B | S4001 | Right side of the case. |
| `trans.case.drain_plug` | Magnetic; thread not published | 20–30 ft-lb | B | S4001 S4005 | Bottom of the case. |
| `trans.top.detent_bolt` | Hex head; thread not published | 10–18 ft-lb | B | S4001 S4006 | Disputed: Ford 10–18, a specialist 10–15. Left side of the case; the spring pushes out. |

### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `driveline.rear_shaft` | `driveline.u_bolt_1 driveline.u_bolt_2` | `driveline.slip_yoke driveline.rear_joint_case driveline.rear_joint_case_clips driveline.rear_joint_axle driveline.rear_joint_axle_clips` | The shaft drops at the rear, then slides out of the tailhousing with its joints and slip yoke | B | S4001 |
| `driveline.rear_joint_case` | `driveline.rear_joint_case_clips in the truck: driveline.rear_shaft` | — | Pressed out on the bench, clips first | B | S4001 |
| `driveline.rear_joint_axle` | `driveline.rear_joint_axle_clips driveline.u_bolt_1 driveline.u_bolt_2 in the truck: driveline.rear_shaft` | — | Pressed out on the bench, clips first | B | S4001 |
| `driveline.slip_yoke` | `driveline.rear_joint_case` | — | The joint holds it to the shaft | B | S4001 |
| `trans.support.crossmember` | `trans.support.insulator.nut` | — | Rear support: the mount's two nuts first, with a jack under the engine | B | S4001 |
| `trans.support.insulator` | `trans.support.crossmember` | — | Between the gearbox and the crossmember | B | S4001 |
| `trans.case` | `trans.shifter.rod_clip_{34,12,rev} trans.shifter.bracket.bolt trans.support.crossmember trans.case.housing.clutch_housing_bolt in the truck: driveline.rear_shaft trans.case.speedo_retainer exhaust.inlet_pipe` | `trans.top trans.support.insulator` | Transmission: driveshaft and speedometer cable off, the H-pipe that passes under it down, rods unclipped, shifter unbolted and left hanging in the tunnel, crossmember off, then the four bolts to the bellhousing | B | S4001 S8002 |
| `trans.case.housing.clutch_housing_bolt` | `trans.support.crossmember in the truck: driveline.rear_shaft` | — | Transmission: the last thing undone, with a jack under the case | B | S4001 |
| `trans.clutch` | `trans.case.housing.clutch_housing_bolt in the truck: trans.case trans.clutch.housing trans.clutch.pressure_plate` | — | In the car the bellhousing and clutch stay on the engine when the transmission comes out; on the bench they are set aside first | B | S4001 |
| `trans.clutch.housing` | `trans.case in the truck: eng.acc.starter clutch.fork_spring clutch.lower_rod` | `trans.clutch.release_lever trans.clutch.release_bearing trans.clutch.dust_shield trans.clutch.fork_spring trans.clutch.fulcrum` | Clutch: transmission and starter out, the release rod and spring off the fork; the bellhousing comes away with the fork and bearing in it | B | S4001 |
| `trans.clutch.housing.engine_bolt` | `in the truck: eng.acc.starter` | — | The starter goes through the bellhousing. With the transmission held up, the engine can part from it here | B | S4001 |
| `trans.clutch.release_bearing` | `trans.case` | — | Slides off the retainer sleeve once the gearbox is back | B | S4001 |
| `trans.clutch.release_lever` | `trans.clutch.release_bearing trans.clutch.dust_shield in the truck: clutch.fork_spring clutch.lower_rod` | `trans.clutch.fork_spring` | The bearing sits in its yoke and the boot is round it; the release rod and spring are on its end | B | S4001 |
| `trans.clutch.fulcrum` | `trans.clutch.release_lever` | — | Riveted inside the bellhousing, behind the fork | B | S4012 |
| `trans.clutch.pressure_plate` | `trans.clutch.housing` | `trans.clutch.disc trans.clutch.pressure_ring trans.clutch.release_finger_{1..3}` | Clutch: inside the bellhousing; the disc falls free as the cover comes away | B | S4001 |
| `trans.clutch.pressure_plate.bolt` | `trans.clutch.housing` | — | Inside the bellhousing | B | S4001 |
| `trans.shifter.t_handle` | `trans.shifter.knob` | — | Slides up the lever | C | S4001 |
| `trans.shifter.lockout_rod` | `trans.shifter.t_handle` | — | Hangs from the T-handle | C | S4001 |
| `trans.shifter.lever` | `in the truck: cabin.shift_boot` | `trans.shifter.knob trans.shifter.t_handle trans.shifter.lockout_rod` | Its two bolts are under the boot | B | S4001 |
| `trans.shifter.lever.bolt` | `in the truck: cabin.shift_boot` | — | Under the boot | B | S4001 |
| `trans.shifter.lockout_plunger` | `trans.shifter.lever` | — | In the lever's foot | U | — |
| `trans.shifter.rod_{34,12,rev}` | `trans.shifter.rod_clip_{34,12,rev}` | — | The clip keeps its pin in the outside lever | B | S4011 |
| `trans.shifter.rod_stud_{34,12,rev}` | `trans.shifter.rod_{34,12,rev}` | — | The rod's slot is over it | B | S4011 |
| `trans.shifter.bracket` | `trans.shifter.rod_clip_{34,12,rev} in the truck: trans.shifter.lever elec.backup_switch` | `trans.shifter.trunnion trans.shifter.pivot_pin_long trans.shifter.pivot_pin_short trans.shifter.selector_snap_ring trans.shifter.selector_washer trans.shifter.selector_spring trans.shifter.selector_retainer trans.shifter.selector_{34,12,rev} trans.shifter.neutral_plate trans.shifter.selector_shaft trans.shifter.rod_{34,12,rev} trans.shifter.rod_stud_{34,12,rev} trans.shifter.lockout_plunger trans.shifter.backup_bracket trans.shifter.brace` | Shifter: rods unclipped at the gearbox, then three bolts; it comes away with the rods hanging from it | B | S4001 |
| `trans.shifter.selector_washer` | `trans.shifter.selector_snap_ring` | — | Behind the snap ring | B | S4001 |
| `trans.shifter.selector_spring` | `trans.shifter.selector_washer` | — | Behind the washer | B | S4001 |
| `trans.shifter.selector_retainer` | `trans.shifter.selector_spring` | — | Behind the spring | B | S4001 |
| `trans.shifter.selector_34` | `trans.shifter.selector_retainer trans.shifter.rod_34.nut` | — | Behind the retainer | B | S4001 |
| `trans.shifter.selector_12` | `trans.shifter.selector_34 trans.shifter.rod_12.nut` | — | Behind the 3-4 lever | B | S4001 |
| `trans.shifter.neutral_plate` | `trans.shifter.selector_12` | — | Behind the 1-2 lever | B | S4001 |
| `trans.shifter.selector_rev` | `trans.shifter.neutral_plate trans.shifter.rod_rev.nut` | — | Innermost on the shaft | B | S4001 |
| `trans.shifter.selector_shaft` | `trans.shifter.selector_rev trans.shifter.pivot_pin_long` | `trans.shifter.pivot_pin_short` | All the levers are on it | B | S4001 |
| `trans.shifter.trunnion` | `trans.shifter.lever trans.shifter.pivot_pin_long` | — | The pin joins it to the selector shaft | B | S4001 |
| `trans.top.lever_{34,rev,12}` | `trans.shifter.rod_{34,rev,12}` | — | The rod's pin is in it | B | S4001 |
| `trans.top.cover` | `in the truck: trans.support.crossmember` | — | The tunnel is close above it: lower or remove the gearbox first | U | — |
| `trans.top.gasket` | `trans.top.cover` | — | Under the cover | B | S4001 |
| `trans.top.detent_spring_top` | `trans.top.cover` | — | The cover holds it down | B | S4001 S4009 |
| `trans.top.detent_plug_top` | `trans.top.detent_spring_top` | — | Under the spring | B | S4001 |
| `trans.top.detent_spring_side` | `trans.top.detent_bolt` | — | Behind the bolt | B | S4001 |
| `trans.top.detent_plug_side` | `trans.top.detent_spring_side` | — | Behind the spring | B | S4001 |
| `trans.top.fork_{12,34}.set_screw` | `trans.top.cover` | — | Inside the case | B | S4001 |
| `trans.top.rail_34` | `trans.top.cover trans.top.fork_34.set_screw trans.top.detent_plug_side trans.top.detent_plug_top trans.clutch` | `trans.top.rail_plug trans.top.interlock_pin` | Toploader teardown: drawn out through the front of the case, pushing its plug ahead of it | B | S4001 |
| `trans.top.rail_plug` | `trans.clutch` | — | In the front face, behind the bellhousing | B | S4001 |
| `trans.top.rail_12` | `trans.top.rail_34 trans.top.fork_12.set_screw trans.case.tailhousing` | — | Toploader teardown: drawn out of the back of the case | B | S4001 |
| `trans.top.interlock_plug_{upper,lower}` | `trans.top.rail_12 trans.top.rail_34` | — | Between the rails; lifted out with a magnet | B | S4001 |
| `trans.case.tailhousing` | `trans.support.insulator trans.shifter.bracket in the truck: driveline.rear_shaft` | `trans.case.tail_bushing trans.case.rear_seal trans.case.speedo_retainer trans.case.speedo_driven` | Toploader teardown: the shifter and mount are bolted to it | B | S4001 |
| `trans.case.tailhousing_gasket` | `trans.case.tailhousing` | — | Between it and the case | B | S4001 |
| `trans.case.rear_seal` | `in the truck: driveline.rear_shaft` | — | Round the slip yoke | B | S4001 |
| `trans.case.tail_bushing` | `trans.case.rear_seal` | — | In front of the seal | B | S4001 |
| `trans.case.speedo_driven` | `trans.case.speedo_retainer` | — | Held in by the retainer | B | S4001 |
| `trans.case.front_retainer` | `trans.clutch` | `trans.case.front_seal` | Toploader teardown: inside the bellhousing | B | S4001 |
| `trans.case.front_retainer.bolt` | `trans.clutch` | — | Inside the bellhousing | B | S4001 |
| `trans.case.front_retainer_gasket` | `trans.case.front_retainer` | — | Behind it | B | S4001 |
| `trans.case.front_seal` | `trans.case.front_retainer` | — | Pressed into it | B | S4001 |
| `trans.case.countershaft` | `trans.top.cover trans.case.tailhousing` | — | Toploader teardown: pushed out of the back of the case by a dummy shaft, which lets the cluster drop clear | B | S4001 |
| `trans.case.speedo_snap_ring` | `trans.case.tailhousing` | — | On the output shaft, inside the tailhousing | B | S4001 |
| `trans.case.speedo_drive` | `trans.case.speedo_snap_ring` | `trans.case.speedo_ball` | Behind the snap ring | B | S4001 |
| `trans.case.rear_bearing_snap_ring` | `trans.case.speedo_drive` | — | In front of the speedometer gear | B | S4001 |
| `trans.case.rear_bearing_rim_ring` | `trans.case.tailhousing` | — | The tailhousing covers it | B | S4001 |
| `trans.case.rear_bearing` | `trans.case.rear_bearing_snap_ring trans.case.rear_bearing_rim_ring` | — | Pulled off the shaft and out of the case | B | S4001 |
| `trans.case.input_shaft` | `trans.case.front_retainer trans.case.countershaft trans.case.rear_bearing` | `trans.case.input_bearing trans.case.input_rim_ring trans.case.input_snap_ring trans.case.pilot_rollers trans.case.blocker_4` | Toploader teardown: drawn out of the front once the cluster has dropped | B | S4001 |
| `trans.case.input_rim_ring` | `trans.case.front_retainer` | — | Behind the retainer | B | S4001 |
| `trans.case.input_snap_ring` | `trans.case.front_retainer` | — | Behind the retainer | B | S4001 |
| `trans.case.input_bearing` | `trans.case.input_shaft trans.case.input_snap_ring` | — | Pressed off on the bench | B | S4001 |
| `trans.top.fork_34` | `trans.top.rail_34 trans.case.input_shaft` | — | Turned out of the sleeve's groove with the output shaft pushed to the right | B | S4001 |
| `trans.top.fork_12` | `trans.top.rail_12 trans.case.input_shaft` | — | Turned out of the sleeve's groove with the output shaft pushed to the right | B | S4001 |
| `trans.case.output_shaft` | `trans.top.fork_12 trans.top.fork_34 trans.case.rear_bearing trans.case.input_shaft` | `trans.case.sync_34_snap_ring trans.case.sync_34_hub trans.case.sync_34_sleeve trans.case.sync_34_insert trans.case.sync_34_spring trans.case.blocker_{3,2,1} trans.case.gear_3rd trans.case.gear_2nd_snap_ring trans.case.gear_2nd_washer trans.case.gear_2nd trans.case.sync_12_snap_ring trans.case.sync_12_hub trans.case.sync_12_sleeve trans.case.sync_12_insert trans.case.sync_12_spring trans.case.gear_1st trans.case.gear_1st_washer trans.case.output_seal` | Toploader teardown: lifts out of the top with its gears | B | S4001 |
| `trans.case.sync_34_snap_ring` | `trans.top.fork_12 trans.top.fork_34 trans.case.rear_bearing trans.case.input_shaft` | — | On the bench, with the output shaft out through the top | B | S4001 |
| `trans.case.sync_34_hub` | `trans.case.sync_34_snap_ring` | `trans.case.sync_34_sleeve trans.case.sync_34_insert trans.case.sync_34_spring` | Slides off the front of the shaft | B | S4001 |
| `trans.case.gear_3rd` | `trans.case.sync_34_hub` | `trans.case.blocker_3` | Behind the 3-4 synchronizer | B | S4001 |
| `trans.case.gear_2nd_snap_ring` | `trans.case.gear_3rd` | — | Behind third gear | B | S4001 |
| `trans.case.gear_2nd_washer` | `trans.case.gear_2nd_snap_ring` | — | Behind the snap ring | B | S4001 |
| `trans.case.gear_2nd` | `trans.case.gear_2nd_washer` | `trans.case.blocker_2` | Behind the thrust washer | B | S4001 |
| `trans.case.sync_12_snap_ring` | `trans.case.gear_2nd` | — | Behind second gear | B | S4001 |
| `trans.case.gear_1st_washer` | `trans.top.fork_12 trans.top.fork_34 trans.case.rear_bearing trans.case.input_shaft` | — | Loose at the rear once the bearing is off and the shaft is out | B | S4001 |
| `trans.case.gear_1st` | `trans.case.gear_1st_washer` | `trans.case.blocker_1` | Off the rear of the shaft | B | S4001 |
| `trans.case.sync_12_hub` | `trans.case.sync_12_snap_ring trans.case.gear_1st` | `trans.case.sync_12_sleeve trans.case.sync_12_insert trans.case.sync_12_spring` | Pressed on the shaft: pressed off, never hammered | B | S4001 |
| `trans.top.fork_rev.set_screw` | `trans.case.output_shaft` | — | Low in the case, under the gears | B | S4001 |
| `trans.top.rail_rev` | `trans.top.fork_rev.set_screw trans.case.tailhousing trans.top.rail_12` | — | Turned a quarter turn, then out of the back | B | S4001 |
| `trans.top.fork_rev` | `trans.top.rail_rev` | — | Free once the rail is out | B | S4001 |
| `trans.top.detent_plug_bottom` | `trans.top.rail_rev` | — | Under the reverse rail | B | S4001 |
| `trans.top.detent_spring_bottom` | `trans.top.detent_plug_bottom` | — | Under the plug | B | S4001 |
| `trans.top.cam_{34,12,rev}` | `trans.top.lever_{34,12,rev} trans.top.fork_{34,12,rev}` | `trans.top.cam_seal_{34,12,rev}` | Pushed into the case and lifted out | B | S4001 |
| `trans.case.idler_shaft` | `trans.case.output_shaft trans.case.tailhousing` | — | Toploader teardown: drawn out of the back | B | S4001 |
| `trans.case.idler_gear` | `trans.case.idler_shaft trans.top.fork_rev` | `trans.case.reverse_slider trans.case.idler_rollers trans.case.idler_roller_washer trans.case.idler_thrust_washer_front trans.case.idler_thrust_washer_rear` | Lifts out with the sliding gear and its rollers | B | S4001 |
| `trans.case.cluster_gear` | `trans.case.countershaft trans.case.idler_gear` | `trans.case.cluster_rollers trans.case.cluster_roller_washer trans.case.counter_thrust_washer_front trans.case.counter_thrust_washer_rear` | Last out of the case | B | S4001 |

### Supplies

| Supply ID | When | Kind | Item | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `gear_oil_trans` | `trans.case` | fluid | Gear oil, 4 US pt: 80W-90 GL-4 | B | S4001 S4009 |
| `yoke_plug_trans` | `driveline.rear_shaft` | tool | Plug for the tailhousing: oil runs out with the driveshaft off | B | S4001 |
| `trans_jack` | `trans.case` | tool | Transmission jack, and a second jack under the engine | B | S4001 |
| `guide_pins_trans` | `trans.case.housing.clutch_housing_bolt` | tool | Two guide pins for the lower bolt holes | B | S4001 |
| `clutch_arbor` | `trans.clutch.pressure_plate` | tool | Clutch aligning arbor, 1-1/16 in by 10 splines | B | S4001 |
| `clutch_grease` | `trans.clutch.release_bearing` | fluid | Lithium grease, a thin film on the retainer sleeve | B | S4001 |
| `shift_gauge_pin` | `trans.shifter.rod_{34,12,rev}.nut` | tool | 1/4 in drill rod bent to an L, legs 1-1/2 and 3-3/4 in | B | S4001 |
| `dummy_countershaft` | `trans.case.countershaft trans.case.idler_shaft` | tool | Dummy shafts as long as the cluster and the idler, to keep the rollers in | B | S4001 |
| `snap_ring_pliers_trans` | `trans.case.output_shaft trans.case.rear_bearing trans.case.input_bearing` | tool | Snap ring pliers and a bearing puller | B | S4001 |
| `press_trans` | `trans.case.sync_12_hub trans.case.input_bearing` | tool | Arbor press | B | S4001 |
| `magnet_trans` | `trans.top.interlock_plug_{upper,lower} trans.top.detent_plug_{top,side,bottom}` | tool | Pencil magnet | B | S4001 |
| `gaskets_trans` | `trans.top.gasket trans.case.tailhousing_gasket trans.case.front_retainer_gasket` | part | Toploader gasket set | B | S4001 |
| `seals_trans` | `trans.case.rear_seal trans.case.front_seal trans.top.cam_seal_{34,rev,12}` | part | Front and rear seals, three shift shaft O-rings | B | S4001 |
| `plug_trans` | `trans.top.rail_plug` | part | Expansion plug | B | S4001 |
| `bolt_sealer_trans` | `trans.top.cover.bolt trans.case.front_retainer.bolt trans.case.tailhousing.bolt trans.top.rail_plug` | sealant | Oil-resistant thread sealer | B | S4001 |
| `roller_grease_trans` | `trans.case.pilot_rollers trans.case.cluster_rollers trans.case.idler_rollers` | fluid | Light grease, to hold the rollers while assembling | B | S4001 |
| `yoke_lube` | `driveline.slip_yoke` | fluid | Spline lubricant B8A-19589-A or equivalent | B | S4001 |
| `u_joint_press` | `driveline.rear_joint_case driveline.rear_joint_axle` | tool | Universal joint press, or a vise and sockets | B | S4001 |

### Procedures

**Driveshaft, out and in** (S4001):

1. Mark the rear yoke and pinion flange if no yellow paint shows.
2. Take off the four U-bolt nuts and both U-bolts. Tape the two loose caps to the joint.
3. Lower the rear end, slide the yoke out of the tailhousing, and plug the hole.
4. Going back: lubricate the splines, look at the rear seal, slide the yoke in, marks in line, U-bolt nuts 12–15 ft-lb evenly.
5. If the car then vibrates, turn the shaft half a turn on the flange.

**Universal joints** (S4001): clips out, press one cap through until the opposite one can be pulled, turn over, and repeat. New caps go in a quarter inch past flush with the thrust washers in place, then the clip. The joint must swing freely; a sharp tap on the yoke seats a tight one.

**Transmission out** (S4001):

1. Raise the car.
2. Driveshaft out. Unscrew the speedometer cable retainer and pull the cable. Unplug the back-up switch.
3. Pull the clip and washers at the front of each shift rod and push the rods off the levers. Take out the three shifter bracket bolts and let the shifter hang by its lever in the tunnel. (To take the shifter right out: knob, console and boots off, then the two lever bolts.)
4. Jack under the engine, a block of wood on the pan. Two mount nuts off; lift the engine a little; the two crossmember bolts out; crossmember out.
5. Transmission jack under the case. Take out the four bolts to the bellhousing.
6. Roll it straight back until the input shaft is clear, then down. **Do not touch the clutch pedal while it is out.**

**Transmission in** (S4001):

1. Two guide pins in the lower holes of the bellhousing. Clean both faces; a thin film of grease on the retainer sleeve, none in the bearing.
2. Roll it forward on the pins until the input splines find the disc. It must go home by hand.
3. Two upper bolts snug, pins out, two lower bolts in. All four 37–42 ft-lb.
4. Crossmember up, its bolts loose; engine down onto the mount; mount nuts 25–35; crossmember bolts 20–30 ft-lb.
5. Shifter bracket, rods, driveshaft, speedometer cable, switch.
6. Set the shift rods, then the clutch's free travel. Fill with 4 pints.

**Clutch** (S4001):

1. Transmission out. Fork return spring and rod off; starter out; the engine rear plate's bolts at the lower front of the bellhousing out.
2. Six bolts out; the bellhousing comes away with the fork and release bearing.
3. Mark cover and flywheel. Slacken the six cover bolts a little at a time, round and round, or the cover will bend. Hold the disc as it comes free.
4. Look at the flywheel, the pilot bushing in the crankshaft and the release bearing. **Never wash the release bearing in solvent.**
5. Disc on the arbor, cover on its marks, six bolts evenly to 12–20 ft-lb. Arbor out.
6. Bearing on the fork, a thin film of lithium grease where it slides. Bellhousing 40–50 ft-lb.

**Shift rods, adjusting** (S4001):

1. Everything in neutral. Slacken the three rod nuts at the shifter.
2. Push the short leg of the gauge pin through the bracket and all three selector levers. If it will not go, move the lever it catches on.
3. With each outside lever in its own neutral, tighten the three nuts. Pull the pin out.
4. Run through all the gears. The lever must cross between gates without catching.

**Shifter, stripping** (S4001): shifter out; snap ring, washer, spring; two retainer bolts; 3-4 lever, 1-2 lever, neutral plate, reverse lever; drive out the pins. Grease every part going back.

**Toploader, taking down** (S4001 S4004):

1. Drain. Ten cover bolts, cover, long detent spring and plug.
2. Five tailhousing bolts, tailhousing. Four retainer bolts, retainer.
3. Push the countershaft out of the **back** with the dummy shaft, until the cluster drops to the bottom of the case with its rollers still in it.
4. Leave 1-2 and reverse in neutral; put 3-4 in third. Side detent bolt, spring and plug out.
5. 3-4 fork set screw out; push the rail out of the **front** of the case, driving its plug out. Catch the interlock pin.
6. 1-2 set screw out; the rail goes out of the **back**. Lift the interlock plugs out with a magnet.
7. Speedometer gear: snap ring, gear, ball. Both snap rings, then pull the rear bearing.
8. Draw the input shaft out of the front, with fourth's blocker ring. Catch the 15 rollers.
9. Push the output shaft to the right; turn both forks out of their sleeves and lift them out. Lift the whole output shaft out through the top.
10. Reverse fork set screw; turn the rail a quarter turn and pull it out of the back; fork out; bottom plug and spring out.
11. Idler shaft out of the back; idler and sliding gear out. Cluster out.

**Toploader, output shaft** (S4001): off the front: snap ring, 3-4 synchronizer, ring, third gear, snap ring, thrust washer, second gear, ring, snap ring. Off the back: thrust washer, first gear, ring. Press the 1-2 synchronizer off. Mark hub and sleeve before parting them; keep 3-4 and 1-2 parts separate. The two insert springs in each go in with their bent ends in the same insert. Going back: 1-2 sleeve's reverse teeth to the **front**.

**Toploader, building up** (S4001): taking down in reverse, with these settings.

1. Cluster with 21 rollers each end, idler with 22 each end, held by grease; end play of each 0.004–0.018 in, set by the thrust washers.
2. Let the cluster lie in the bottom until the input and output shafts are in, then raise it and push the countershaft in from the back.
3. Detents and interlock in order from the bottom, a rail at a time. Set screws and side bolt 10–18 ft-lb.
4. New expansion plug in the front, with sealer. New O-rings on the shift shafts.
5. Retainer 19–25 ft-lb, its oil return slot over the hole in the case. Tailhousing 42–50. Pour oil over the gears. Cover 14–19.
6. Turn the input and select every gear before it goes back in the car.

**Rear seal and bushing** (S4001): driveshaft out; pull the seal, then the bushing, with pullers; drive the new ones in.

### Check on the car

1. **Is there a T-handle under the knob, and what pattern is on it?** It may have been dropped for 1969. The model has reverse far left and back.
2. **The tag on the gearbox** (right side, front): RUG-AG is close ratio, RUG-E3 wide. Or turn the driveshaft once in first and count the engine's turns: 2.3 or 2.8.
3. Clutch disc: 10 in or 11. Ford's own form and the parts sellers differ.
4. Is the tailhousing iron or aluminum? A magnet will tell.
5. How many bolts hold the engine's rear plate to the bottom of the bellhousing, the speedometer cable retainer, and the back-up switch bracket.
6. Teeth on the reverse sliding gear and its idler, if the box is ever opened. The model's 22 and 19 are worked out from the ratio.
7. Where the filler plug is along the right side.
8. Driveshaft tube diameter, and its length between joints.
9. The positions of the six bellhousing bolts and the shape of the crossmember's ends.
10. Thread sizes of the cover, retainer and tailhousing bolts.

### Sources

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S4001 | Ford shop manual, Mustang, Cougar, Fairlane and Falcon: parts 5-1 (driveshaft), 5-3 (clutch), 6-1 and 6-5 (four-speed), 8-5 (support torques), read page by page from the scan | Ford publication | 1967 | https://archive.org/details/1967shopmanual |
| S4002 | FIA recognition form 5249, 1969 Mustang 351 fastback: gear teeth, ratios, clutch | Homologation papers supplied by Ford | 1969 | https://historicdb.fia.com/sites/default/files/car_attachment/1649336401/homologation_form_number_5249_group_1.pdf |
| S4003 | FIA recognition form 1562, 1969 Mustang Boss 302: photograph of the four-speed from the left | Homologation papers supplied by Ford | 1969 | https://historicdb.fia.com/sites/default/files/car_attachment/1589589001/homologation_form_number_1562_group_2.pdf |
| S4004 | Ford four-speed overhaul section reproduced by a Sunbeam Tiger club page | Reprint of a Ford manual | 1964–67 | https://www.classictiger.com/techtips/toplodr/topldr.html |
| S4005 | Anghel Restorations, Toploader guide 1967 to 1973: tags, castings | Specialist's guide | 1967–73 | https://anghelrestorations.com/wp-content/uploads/2021/09/Toploader-67-to-73-1.4_opt.pdf |
| S4006 | David Kee Toploaders: torque and gear charts | Specialist rebuilder | 1964–73 | http://www.davidkeetoploaders.com/torqueandgear.htm |
| S4007 | David Kee Toploaders: numbered parts list with quantities | Specialist rebuilder | 1964–73 | http://www.davidkeetoploaders.com/explodedview.htm |
| S4008 | David Kee Toploaders: identification pages and catalog | Specialist rebuilder | 1964–73 | http://www.davidkeetoploaders.com/tailhousingid.htm |
| S4009 | 4speedtoploaders.com: photographs of case, gaskets, cover, gears, forks and rails; oil advice | Specialist's store | 1964–73 | https://4speedtoploaders.com/store/4speedparts.html |
| S4010 | National Parts Depot: bellhousing, transmission, tailhousing and shift lever hardware kits, by piece count (first of several pages) | Retailer catalog | 1965–73 | https://www.npdlink.com/product/bellhousing-mounting-kit/105338 |
| S4011 | National Parts Depot: 1969 shifter lever, knob, rods, studs and hardware kits (first of several pages) | Retailer catalog | 1967–70 | https://www.npdlink.com/product/shifter-control-mounting-kit/212364 |
| S4012 | National Parts Depot: clutch, fork, bearing and clutch hardware (first of several pages) | Retailer catalog | 1965–73 | https://www.npdlink.com/product/clutch-kit/105837 |
| S4013 | National Parts Depot: transmission mount, crossmember and hardware kits (first of several pages) | Retailer catalog | 1967–70 | https://www.npdlink.com/product/transmission-crossmember/146183 |
| S4014 | National Parts Depot: universal joint, slip yoke and U-bolt kits (first of several pages) | Retailer catalog | 1965–73 | https://www.npdlink.com/product/universal-joint/149298 |
| S4015 | ARP 154-0903 bellhousing bolt kit | Parts maker | 289–351W | https://www.summitracing.com/parts/arp-154-0903 |
| S4016 | Summit Racing SR-02505: Toploader dimensions | Retailer | 1964–73 | https://help.summitracing.com/knowledgebase/article/SR-02505/en-us |
| S4018 | Mustang Tek: Ford bellhousing list | Specialist's reference | 1965–73 | https://www.mustangtek.com/Bellhousings/Bellhousings.html |
| S4019 | The Vintage Mustang: Toploader and shifter article | Enthusiast article | 1964–73 | https://thevintagemustang.com/ford-toploader-and-shifter-article-by-kevinstang/ |
| S4020 | Vintage Mustang Forum, driveshaft length thread (search excerpt only) | Forum | 1969 | https://www.vintage-mustang.com/threads/1969-351w-4spd-driveshaft-dimensions.1140412/ |
| S4021 | Wikipedia: Ford Toploader transmission | Encyclopedia | 1964–73 | https://en.wikipedia.org/wiki/Ford_Toploader_transmission |
| S4022 | 1969 Ford Car Shop Manual, volume 1 (search excerpt only) | Ford publication | 1969 | https://www.scribd.com/document/491586674/Ford-1969-Car-Shop-Manual-Volume-One-Chassis-pdf |
| S4023 | Owners on four-speed patterns, lockouts and shifter springs: several threads (also mustangsandmore.com and Vintage Mustang Forum; some as search excerpts) | Forum | 1967–70 | https://mustangforums.com/forum/classic-mustangs-tech/720311-four-speed-manual-shifter-question.html |
| S4024 | Mac's Auto Parts: 1968–69 Mustang four-speed lever with reverse lockout (search excerpt only) | Retailer | 1968–69 | https://www.macsautoparts.com/1968-1969-mustang-4-speed-manual-transmission-shift-lever-with-reverse-lockout-mechanism-44-42627-1.html |
| S4025 | AMP Distributing: Toploader reverse idler gear, 19 tooth | Retailer | 1964–73 | https://ampdistributing.com/products/ford-top-loader-heh-4-speed-transmission-reverse-idler-gear-19-tooth |
