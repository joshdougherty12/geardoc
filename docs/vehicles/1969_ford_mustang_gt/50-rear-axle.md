## Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch)

The 9-inch is the axle whose whole middle drops out: housing and tubes stay in the car, and the cast carrier (the "third member") comes forward off ten studs with the pinion, ring gear and differential inside it. There is no rear cover and no drain plug. The shafts are held at the **outer** ends, by a plate behind each axle flange, so there are no C-locks and nothing inside has to come apart to pull a shaft.

Two sources carry most of it: Ford's 1967 shop manual for the Mustang (S5001), which covers the same axle, brake and spring design, and the racing recognition form Ford filed for the **1969 Mustang 351 fastback itself** (S5019). **No 1969 Ford shop manual was found**, so no torque here rates better than B. This section is also the master for the wheels and tires at all four corners: the first rows below.

### Where the sources disagree with the brief

| Subject | The brief | The sources | What the model does |
| --- | --- | --- | --- |
| Axle ratio | 3.25 or 3.50 | The 351 fastback's form lists 3.00, 3.25, 3.50, 3.70, 3.89 and 4.11 (S5019). But the 1969 fact sheet gives a 290 hp car **with air conditioning, which this one has, a 3.00** (S5007). | 3.25 drawn, 3.50 on offer |
| Staggered rear shocks | Factory on the 4-speed | The 351 fastback's form does not mention them (S5019); the Boss 302's lists them as an option (S5002). One specialist ties them to 4-speed cars of April 1968 to 1970, naming the Mach 1, Boss 302 and Boss 429 (S5012). Owners say a 351W car has the ordinary floor (S5017). | Staggered |
| Axle shaft splines | "28/31" | 28 for a 351; 31 was for the Drag Pack, Super Cobra Jet and Boss cars (S5011) | 28 |

The sources also disagree with each other about the rear brake. The 351 fastback's own form prints shoes **2.00 in** wide (S5019); Ford's 1967 manual and the Boss 302 forms print 1-3/4 (S5001 S5002 S5003), and one specialist says the big-block 1969 cars had 1-3/4 too (S5014). The model follows the car's own form.

### Specifications

Wheels and tires, all four corners:

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `raxle.wheel_diameter` | Rim diameter at the bead seat (the form allows 14 or 15; the styled steel wheel is a 14) | 14 in | A | S5019 S5016 |
| `raxle.wheel_width` | Rim width between the flanges | 6 in | A | S5019 S5016 |
| `raxle.wheel_bolt_circle` | Wheel bolt circle; five studs and nuts (five is from the form, the circle from a reproduction wheel) | 4.5 in | C | S5016 S5019 |
| `raxle.track` | Rear track. The front is 59.0 in on the same form. | 58.5 in | A | S5019 S5003 S5001 |
| `raxle.layout.wheel_offset` | Wheel mounting face outboard of the rim's center line. Worked out from the track and the width over the wheel faces below; reproduction wheels print 0.47 to 0.51 in | 0.625 in | U | — |
| `raxle.layout.wheel_faces` | Rear wheel mounting face to wheel mounting face, over the brake drums: 59.25 in over the axle flanges plus two drum webs. With the same wheel at 59.0 in track, the front faces are 60.25 in apart. | 59.75 in | U | — |
| `raxle.layout.tire_diameter` | E70-14 Wide Oval tire, outside diameter as drawn (the car's wheel center height, 13.0 in, is half of it). That a GT came on wide oval belted tires is sourced (S5007 S5015); the size is not. | 26.0 in | U | — |
| `raxle.layout.tire_section` | Tire section width, sidewall to sidewall | 8.3 in | U | — |
| `raxle.layout.tire_tread` | Tread width, nearly flat across, square shoulders | 5.9 in | U | — |
| `raxle.layout.rim_flange_diameter` | Rim flange (lip) outside diameter | 15.3 in | U | — |
| `raxle.layout.rim_overall_width` | Rim overall width, lip to lip | 6.9 in | U | — |
| `raxle.layout.rim_inner_diameter` | Clear inside diameter under the rim's drop center (it has to pass the 11.4 in drum); inboard of X 29.3 the rim is clear to 13.2, for the front caliper | 12.7 in | U | — |
| `raxle.layout.wheel_center_hole` | Wheel center hole | 2.81 in | U | — |
| `raxle.layout.wheel_dish` | Outer face of the spokes at the hub, outboard of the mounting face | 0.6 in | U | — |
| `raxle.layout.wheel_cap_diameter` | GT center cap, outside diameter | 2.95 in | U | — |
| `raxle.layout.wheel_cap_height` | GT center cap, height outboard of the spokes | 0.9 in | U | — |

Axle, brakes and suspension:

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `raxle.ring_gear_diameter` | Ring gear outside diameter | 9.0 in | B | S5001 S5013 |
| `raxle.ring_teeth_325` | Ring gear teeth, 3.25 axle | 39 teeth | A | S5019 S5001 S5002 |
| `raxle.pinion_teeth_325` | Pinion teeth, 3.25 axle | 12 teeth | A | S5019 S5001 S5002 |
| `raxle.ring_teeth_350` | Ring gear teeth, 3.50 axle | 35 teeth | A | S5019 S5001 S5002 |
| `raxle.pinion_teeth_350` | Pinion teeth, 3.50 axle | 10 teeth | A | S5019 S5001 S5002 |
| `raxle.hypoid_offset` | Pinion center line below the axle center line | 2.25 in | C | S5013 |
| `raxle.shaft_splines` | Axle shaft splines | 28 teeth | C | S5011 |
| `raxle.housing_width` | Housing end flange to housing end flange (an eighth to a quarter either way is normal) | 54.25 in | B | S5012 |
| `raxle.flange_width` | Axle shaft flange face to axle shaft flange face | 59.25 in | B | S5012 S5009 S5010 |
| `raxle.spring_centers` | Spring pad center to spring pad center | 43.0 in | B | S5012 |
| `raxle.wheel_bearing_od` | Axle shaft bearing outside diameter (the small bearing; every 8 and 9-inch Mustang) | 2.8346 in | B | S5012 |
| `raxle.wheel_bearing_bore` | Axle shaft bearing bore | 1.378 in | B | S5012 |
| `raxle.side_bearing_od` | Differential side bearing cup outside diameter. The article prints two factory sizes, this and 3.250 in, without saying which car had which. | 3.0625 in | C | S5013 |
| `raxle.backlash_min` | Ring gear backlash, least | 0.008 in | B | S5001 S5008 |
| `raxle.backlash_max` | Ring gear backlash, most (a later Ford figure is 0.015). It may vary 0.003 in round the gear. | 0.012 in | B | S5001 S5008 |
| `raxle.side_preload_new` | Differential bearing preload, new bearings, measured as spread across the caps; 0.008 to 0.012 in | 0.010 in | B | S5001 |
| `raxle.side_preload_used` | The same with the original bearings; 0.005 to 0.008 in | 0.0065 in | B | S5001 |
| `raxle.ring_runout` | Ring gear back face runout, most | 0.003 in | B | S5001 |
| `raxle.pinion_shim` | Pinion locating shim, starting thickness; made from 0.010 to 0.029 in | 0.015 in | B | S5001 |
| `raxle.thrust_washer` | Side gear and differential pinion thrust washer thickness; 0.030 to 0.032 in | 0.031 in | B | S5001 |
| `raxle.lube_capacity` | Axle lubricant | 5.0 pt | B | S5001 |
| `raxle.drum_diameter` | Rear drum inside diameter, new | 10.000 in | A | S5019 S5001 S5002 |
| `raxle.drum_diameter_max` | Rear drum inside diameter, most after machining | 10.060 in | B | S5001 S5012 |
| `raxle.drum_surface_width` | Machined braking surface width of the 2 in drum | 2.25 in | B | S5012 |
| `raxle.drum_runout` | Drum runout, most | 0.007 in | B | S5001 |
| `raxle.shoe_width` | Brake lining width | 2.00 in | A | S5019 |
| `raxle.lining_total` | Both linings' length round the arc, added together | 19.34 in | A | S5019 |
| `raxle.lining_primary` | Primary (front) lining length, from the 1-3/4 in shoe, which is as long | 8.43 in | B | S5001 |
| `raxle.lining_secondary` | Secondary (rear) lining length, the same | 10.82 in | B | S5001 |
| `raxle.lining_limit` | Replace the lining at 1/32 in thick | 0.031 in | B | S5001 |
| `raxle.wheel_cylinder_bore` | Rear wheel cylinder bore | 0.875 in | A | S5019 S5002 S5003 |
| `raxle.adjuster_cable_length` | Self-adjuster cable, between eye and hook | 9.75 in | B | S5001 |
| `raxle.backing_plate_diameter` | Backing plate outside diameter | 11.0 in | B | S5012 |
| `raxle.ride_height` | Axle housing to the body rail's underside, just behind the axle bumper, at ride height | 5.50 in | B | S5001 |
| `raxle.spring_bolt_to_shackle` | Spring's front bolt to the shackle's top pin, center to center, in a straight line | 51.875 in | B | S5018 |
| `raxle.spring_bolt_below_rail` | Spring's front bolt below the body rail's underside at the axle bumper (14-7/8 less 6-1/2) | 8.375 in | B | S5018 |
| `raxle.ground_clearance` | Ground clearance under the axle housing | 7.5 in | A | S5019 S5002 |
| `raxle.shackle_shaft_diameter` | Shackle shaft diameter, 1966 on | 0.500 in | C | S5011 |
| `raxle.spring_leaves` | Leaves in each spring, counted from a forum description: three long leaves and a short bottom leaf | 4 | C | S5011 |

Other published facts:

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Axle type | Ford 9-inch, removable carrier, semi-floating; pinion carried at both ends (two taper bearings in front, a roller pilot bearing behind) | A | S5019 S5001 |
| Differential | Open, two pinions, two-piece case joined only by the ring gear bolts. Traction-Lok was an option behind the 351. | B | S5001 S5007 |
| Ring gear side | Left of the pinion, teeth facing right. The left axle shaft is the shorter. | B | S5001 |
| Filler plug | In the carrier casting, not the housing, from April 1967. Level with the bottom of the hole. | B | S5012 |
| Lubricant | Hypoid gear lubricant ESW-M2C105-A (C6AZ-19580-B); with Traction-Lok ESW-M2C104-A (C6AZ-19580-C) | B | S5001 |
| Pinion bearing preload | 22–32 in-lb with new bearings and a new seal, 8–14 in-lb with the originals. A later Ford list says 16–29 and 8–14. | B | S5001 S5008 |
| Vent and brake hose | The 4-speed staggered-shock housing has two tapped holes on top of the left tube: the hose block on the inner, on a long strap, the vent on the outer. Ordinary housings put both in one hole. | B | S5012 S5011 |
| Housing end gasket | One, between housing and backing plate, from April 1968. None between backing plate and retainer plate; the 1967 manual still shows both. | B | S5012 S5001 |
| Drum | Cast iron, one groove machined round the outside (the 1-3/4 in drum has two); the open lip overlaps the edge of the backing plate. The 2 in backing plate's shoe pads beside the anchor pin stand out more than the narrower plate's. | B | S5012 |
| Wheel | Steel, 19.5 lb, five studs and nuts | A | S5019 |
| Gear set type | The manual's gear sets with painted timing marks (non-hunting and partial non-hunting) go together on the marks | B | S5001 |
| Tire and wheel equipment | GT Equipment Group: styled steel wheels, wide oval belted tires, heavy-duty springs, shocks and front bar | B | S5007 S5015 |
| Universal joint U-bolts at the pinion flange | 12–15 ft-lb; the bolts belong to the driveshaft section | B | S5001 |
| Rear shock paint daub | Orange for 4-speed cars, violet for automatics, on Super Cobra Jets | C | S5011 |

### Layout the model is built on

**Datum: the middle of the line joining the two wheel mounting faces**, which is the axle shafts' center line, at ride height. +X is the car's left, −Y the front, +Z up. In the car it sits at X 0, Y +108, Z +13.0. The ground is at Z −13.0. **Few of these positions are published**: rows rated U are estimates that agree with each other and with the published widths, C rows are scaled off photographs.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `raxle.layout.flange_face_x` | Axle shaft flange outer face, X either side | 29.625 in | B | S5012 |
| `raxle.layout.wheel_face_x` | Wheel mounting face (outside of the drum), X either side | 29.875 in | U | — |
| `raxle.layout.rim_center_x` | Center line of rim and tire, X either side | 29.25 in | A | S5019 |
| `raxle.layout.housing_end_x` | Housing end flange face, X either side | 27.125 in | B | S5012 |
| `raxle.layout.brake_offset` | Housing end flange face to axle flange face | 2.5 in | B | S5012 |
| `raxle.layout.tube_diameter` | Axle tube outside diameter, beside the middle | 3.0 in | U | — |
| `raxle.layout.tube_end_diameter` | Axle tube outside diameter at the end flange; the taper is slight and even | 2.75 in | U | — |
| `raxle.layout.tube_inner_x` | Where the tube flares into the middle of the housing, X either side | 8.0 in | C | S5012 |
| `raxle.layout.housing_front_y` | Machined front face of the housing, where the carrier bolts on, ahead of the axle center | 1.9 in | U | — |
| `raxle.layout.housing_rear_y` | Back of the housing's bulge, behind the axle center | 5.4 in | U | — |
| `raxle.layout.housing_od` | Housing middle: outside diameter of the face and flange | 11.2 in | C | S5012 |
| `raxle.layout.housing_bore` | Opening in the housing face | 9.6 in | U | — |
| `raxle.layout.stud_circle` | Circle of the ten carrier studs, drawn evenly spaced with the first at the top | 10.4 in | U | — |
| `raxle.layout.stud_length` | Carrier stud showing ahead of the housing face | 1.1 in | U | — |
| `raxle.layout.carrier_flange_thickness` | Carrier mounting flange thickness | 0.5 in | U | — |
| `raxle.layout.pinion_x` | Pinion center line right of the car's center line (so at X −1.0) | 1.0 in | U | — |
| `raxle.layout.pinion_head_rear_y` | Pinion gear, small end, ahead of the axle center | 1.90 in | U | — |
| `raxle.layout.pinion_head_front_y` | Pinion gear, large end, ahead of the axle center | 4.10 in | U | — |
| `raxle.layout.pinion_big_radius_325` | Pinion gear radius over the teeth at the large end, 3.25 | 1.98 in | U | — |
| `raxle.layout.pinion_small_radius_325` | The same at the small end, 3.25 | 1.50 in | U | — |
| `raxle.layout.pinion_big_radius_350` | Pinion gear radius over the teeth at the large end, 3.50 | 1.85 in | U | — |
| `raxle.layout.pinion_small_radius_350` | The same at the small end, 3.50 | 1.37 in | U | — |
| `raxle.layout.pinion_spiral` | Pinion spiral angle; the ring's is near 28 | 50 deg | U | — |
| `raxle.layout.pilot_bearing_y` | Pilot bearing center, ahead of the axle center | 1.47 in | U | — |
| `raxle.layout.pilot_bearing_od` | Pilot bearing outside diameter | 2.05 in | U | — |
| `raxle.layout.pilot_bearing_bore` | Pilot bearing bore; the pinion's rear stub is this size | 1.065 in | U | — |
| `raxle.layout.pilot_bearing_width` | Pilot bearing width | 0.8 in | U | — |
| `raxle.layout.pinion_rear_bearing_y` | Rear (gear end) pinion bearing center, ahead of the axle center | 4.95 in | U | — |
| `raxle.layout.pinion_rear_bearing_od` | Rear pinion bearing cup outside diameter | 3.5 in | U | — |
| `raxle.layout.pinion_rear_bearing_bore` | Rear pinion bearing bore | 1.625 in | U | — |
| `raxle.layout.pinion_rear_bearing_width` | Rear pinion bearing assembled width | 1.19 in | U | — |
| `raxle.layout.retainer_face_y` | Carrier's front nose face, where shim and pinion retainer seat, ahead of the axle center | 6.3 in | U | — |
| `raxle.layout.retainer_flange_od` | Pinion retainer, over its five ears | 6.2 in | U | — |
| `raxle.layout.retainer_bolt_circle` | Pinion retainer bolt circle; five bolts, one at the bottom | 5.2 in | U | — |
| `raxle.layout.retainer_flange_thickness` | Pinion retainer flange thickness | 0.5 in | U | — |
| `raxle.layout.retainer_pilot_od` | Pinion retainer barrel that enters the carrier; the O-ring sits in a groove round it | 4.1 in | U | — |
| `raxle.layout.retainer_nose_y` | Front end of the pinion retainer, ahead of the axle center | 9.6 in | U | — |
| `raxle.layout.retainer_nose_od` | Pinion retainer nose outside diameter | 3.4 in | U | — |
| `raxle.layout.pinion_front_bearing_y` | Front pinion bearing center, ahead of the axle center | 8.45 in | U | — |
| `raxle.layout.pinion_front_bearing_od` | Front pinion bearing cup outside diameter | 2.6875 in | U | — |
| `raxle.layout.pinion_front_bearing_bore` | Front pinion bearing bore | 1.3125 in | U | — |
| `raxle.layout.pinion_front_bearing_width` | Front pinion bearing assembled width | 0.875 in | U | — |
| `raxle.layout.pinion_seal_y` | Pinion seal center, ahead of the axle center | 9.35 in | U | — |
| `raxle.layout.pinion_seal_od` | Pinion seal outside diameter | 2.9 in | U | — |
| `raxle.layout.flange_hub_rear_y` | Pinion flange hub, rear end, ahead of the axle center | 9.1 in | U | — |
| `raxle.layout.flange_hub_od` | Pinion flange hub diameter in the seal | 1.9 in | U | — |
| `raxle.layout.pinion_nut_y` | Outer face of the pinion nut, ahead of the axle center | 11.0 in | U | — |
| `raxle.layout.pinion_joint_y` | Center of the rear universal joint, ahead of the axle center | 12.0 in | U | — |
| `raxle.layout.ring_back_x` | Ring gear back face, left of the datum | 1.50 in | U | — |
| `raxle.layout.ring_tip_x` | Ring gear tooth tips at mid-face, left of the datum | 0.35 in | U | — |
| `raxle.layout.ring_inner_diameter` | Ring gear bore | 5.9 in | U | — |
| `raxle.layout.ring_face_width` | Ring gear tooth face width | 1.45 in | U | — |
| `raxle.layout.ring_bolt_circle` | Circle of the ten ring gear bolts | 6.8 in | U | — |
| `raxle.layout.case_center_x` | Differential pinion shaft (the cross-shaft) center, left of the datum | 1.1 in | U | — |
| `raxle.layout.case_flange_od` | Differential case and cover flanges, outside diameter | 8.0 in | U | — |
| `raxle.layout.case_flange_thickness` | Each of the two flanges, stacked to the left of the ring gear | 0.42 in | U | — |
| `raxle.layout.case_radius` | Differential case body radius, inside the ring gear | 2.75 in | U | — |
| `raxle.layout.side_bearing_lh_x` | Left side bearing center, left of the datum | 3.45 in | U | — |
| `raxle.layout.side_bearing_rh_x` | Right side bearing center, right of the datum | 1.75 in | U | — |
| `raxle.layout.side_bearing_bore` | Side bearing bore (the case journal) | 1.781 in | U | — |
| `raxle.layout.side_bearing_width` | Side bearing assembled width | 0.84 in | U | — |
| `raxle.layout.adjuster_od` | Side bearing adjusting nut outside diameter | 3.2 in | U | — |
| `raxle.layout.adjuster_thickness` | Side bearing adjusting nut thickness | 0.45 in | U | — |
| `raxle.layout.cap_width` | Bearing cap width | 0.9 in | U | — |
| `raxle.layout.cap_bolt_z` | Bearing cap bolts, above and below the axle center | 2.0 in | U | — |
| `raxle.layout.side_gear_teeth` | Side gear teeth | 16 teeth | U | — |
| `raxle.layout.spider_teeth` | Differential pinion (spider) teeth | 10 teeth | U | — |
| `raxle.layout.side_gear_radius` | Side gear outside radius | 1.55 in | U | — |
| `raxle.layout.side_gear_back` | Side gear thrust face, from the cross-shaft center | 1.45 in | U | — |
| `raxle.layout.spider_radius` | Differential pinion outside radius | 1.02 in | U | — |
| `raxle.layout.spider_back` | Differential pinion thrust face, from the axle center | 2.05 in | U | — |
| `raxle.layout.cross_shaft_diameter` | Differential pinion shaft diameter | 0.75 in | U | — |
| `raxle.layout.cross_shaft_length` | Differential pinion shaft length | 5.2 in | U | — |
| `raxle.layout.shaft_length_lh` | Left axle shaft, flange face to inner end | 27.95 in | U | — |
| `raxle.layout.shaft_length_rh` | Right axle shaft, flange face to inner end | 30.15 in | U | — |
| `raxle.layout.shaft_spline_diameter` | Axle shaft diameter over the splines | 1.20 in | U | — |
| `raxle.layout.shaft_body_diameter` | Axle shaft diameter between bearing and splines | 1.25 in | U | — |
| `raxle.layout.shaft_spline_length` | Length of the splined end | 2.0 in | U | — |
| `raxle.layout.axle_flange_diameter` | Axle shaft flange outside diameter | 5.8 in | C | S5012 |
| `raxle.layout.axle_flange_thickness` | Axle shaft flange thickness | 0.45 in | U | — |
| `raxle.layout.axle_pilot_diameter` | Axle shaft's center boss, which the drum and wheel center on | 2.77 in | C | S5012 |
| `raxle.layout.axle_pilot_height` | Height of that boss outboard of the flange face | 0.5 in | U | — |
| `raxle.layout.axle_access_hole` | The one big hole through the axle flange, on the stud circle, midway between two studs | 1.3 in | C | S5012 |
| `raxle.layout.wheel_stud_length` | Wheel stud showing outboard of the axle flange | 1.2 in | U | — |
| `raxle.layout.bearing_x` | Axle bearing center, X either side | 26.75 in | U | — |
| `raxle.layout.bearing_width` | Axle bearing width | 0.67 in | U | — |
| `raxle.layout.bearing_ring_x` | Bearing retainer ring center, X either side, hard against the bearing's inner side | 26.2 in | U | — |
| `raxle.layout.bearing_ring_od` | Bearing retainer ring outside diameter | 1.9 in | U | — |
| `raxle.layout.axle_seal_x` | Axle seal center, X either side | 25.4 in | U | — |
| `raxle.layout.axle_seal_od` | Axle seal outside diameter | 2.25 in | U | — |
| `raxle.layout.backing_plate_x` | Backing plate, flat middle, inner face, X either side | 27.16 in | U | — |
| `raxle.layout.backing_plate_bore` | Backing plate center hole | 2.87 in | C | S5012 |
| `raxle.layout.backing_bolt_y` | The four retainer bolts: ahead of and behind the axle center | 1.65 in | C | S5012 |
| `raxle.layout.backing_bolt_z` | The four retainer bolts: above and below the axle center | 0.97 in | C | S5012 |
| `raxle.layout.retainer_plate_thickness` | Bearing retainer plate thickness | 0.2 in | U | — |
| `raxle.layout.shoe_x` | Middle of the brake shoes, X either side | 28.2 in | U | — |
| `raxle.layout.drum_lip_x` | Open edge of the drum, X either side | 26.85 in | U | — |
| `raxle.layout.drum_height` | Drum overall, face to open edge | 3.025 in | U | — |
| `raxle.layout.drum_outside` | Drum outside diameter over the braking surface | 10.65 in | U | — |
| `raxle.layout.drum_lip_diameter` | Drum outside diameter at the lip | 11.4 in | U | — |
| `raxle.layout.drum_web` | Thickness of the drum's face, between axle flange and wheel | 0.25 in | U | — |
| `raxle.layout.anchor_pin_z` | Anchor pin above the axle center | 4.45 in | C | S5012 |
| `raxle.layout.wheel_cylinder_z` | Wheel cylinder center above the axle center | 2.75 in | C | S5012 |
| `raxle.layout.parking_strut_z` | Parking brake link above the axle center | 1.7 in | C | S5012 |
| `raxle.layout.hold_down_y` | Hold-down pins ahead of and behind the axle center | 4.0 in | C | S5012 |
| `raxle.layout.hold_down_z` | Hold-down pins below the axle center | 1.3 in | C | S5012 |
| `raxle.layout.adjuster_z` | Adjusting screw center below the axle center | 4.45 in | C | S5012 |
| `raxle.layout.parking_entry_z` | Where the parking cable housing enters the front of the plate, below the axle center | 1.7 in | C | S5012 |
| `raxle.layout.perch_z` | Underside of the spring pad, below the axle center: the top of the spring at its middle | 2.1 in | U | — |
| `raxle.layout.perch_length` | Spring pad, front to rear (a tab shows ahead of and behind the tube) | 4.6 in | C | S5012 |
| `raxle.layout.spring_width` | Leaf width | 2.5 in | U | — |
| `raxle.layout.leaf_thickness` | Thickness of each leaf | 0.25 in | U | — |
| `raxle.layout.spring_front` | Spring center bolt to front eye, along the main leaf | 22 in | U | — |
| `raxle.layout.spring_rear` | Spring center bolt to rear eye, along the main leaf | 31 in | U | — |
| `raxle.layout.spring_front_eye_y` | Front eye and bolt center, ahead of the axle center (the frame chart draws it 21.3 in ahead of the axle bumper) | 21.5 in | C | S5018 |
| `raxle.layout.spring_front_eye_z` | Front eye center, below the axle center: rail height less 8.375 in | 1.4 in | C | S5018 S5001 |
| `raxle.layout.spring_rear_eye_y` | Rear eye center, behind the axle center | 30.5 in | U | — |
| `raxle.layout.spring_rear_eye_z` | Rear eye center, above the axle center | 2.6 in | U | — |
| `raxle.layout.spring_eye_bore` | Spring eye inside diameter, front and rear | 1.4 in | U | — |
| `raxle.layout.leaf_lengths_second` | Second leaf, overall | 41 in | U | — |
| `raxle.layout.leaf_lengths_third` | Third leaf, overall | 28 in | U | — |
| `raxle.layout.leaf_lengths_fourth` | Bottom leaf, overall | 15 in | U | — |
| `raxle.layout.shackle_length` | Shackle, shaft center to shaft center | 3.0 in | U | — |
| `raxle.layout.shackle_top_y` | Shackle's upper shaft, behind the axle center | 29.9 in | C | S5018 |
| `raxle.layout.shackle_top_z` | Shackle's upper shaft, above the axle center | 5.5 in | C | S5018 |
| `raxle.layout.shackle_plate_thickness` | Shackle bar thickness (a reproduction) | 0.156 in | C | S5011 |
| `raxle.layout.u_bolt_diameter` | U-bolt rod diameter | 0.4375 in | U | — |
| `raxle.layout.u_bolt_x` | Each U-bolt inboard and outboard of the spring's center line | 1.5 in | U | — |
| `raxle.layout.u_bolt_y` | U-bolt legs ahead of and behind the axle center | 1.72 in | U | — |
| `raxle.layout.spring_plate_z` | Top of the plate under the spring, below the axle center | 3.15 in | U | — |
| `raxle.layout.spring_plate_thickness` | Thickness of that plate | 0.25 in | U | — |
| `raxle.layout.shock_lower_x` | Shock lower mount, X either side | 18.9 in | U | — |
| `raxle.layout.shock_lower_y` | Shock lower mount: **behind** the axle center on the left, **ahead** of it by the same amount on the right | 4.6 in | U | — |
| `raxle.layout.shock_lower_z` | Shock lower mount, below the axle center | 3.2 in | U | — |
| `raxle.layout.shock_upper_x` | Shock upper mount, X either side | 17.5 in | U | — |
| `raxle.layout.shock_upper_lh_y` | Left shock upper mount, behind the axle center | 8.5 in | U | — |
| `raxle.layout.shock_upper_rh_y` | Right shock upper mount, behind the axle center | 1.0 in | U | — |
| `raxle.layout.shock_upper_z` | Shock upper mounts, above the axle center (the trunk floor) | 12.0 in | U | — |
| `raxle.layout.shock_body_diameter` | Shock outer tube diameter; the lower body is 0.25 in smaller | 2.1 in | U | — |
| `raxle.layout.rail_z` | Underside of the body rail over the axle, above the axle center | 7.0 in | B | S5001 |
| `raxle.layout.bumper_height` | Axle bumper, hanging from the rail over the tube | 2.6 in | U | — |
| `raxle.layout.hose_block_x` | Brake hose block on top of the left tube, left of the datum | 12.2 in | C | S5012 |
| `raxle.layout.vent_x` | Axle vent on top of the left tube, left of the datum | 17.6 in | C | S5012 |
| `raxle.layout.brake_tube_diameter` | Axle brake tube outside diameter | 0.1875 in | U | — |

Where it meets the rest of the car, in the car's own frame (X, Y, Z):

| Point | X | Y | Z |
| --- | --- | --- | --- |
| Wheel centers | ±29.25 | 108.0 | 13.0 |
| Rear universal joint center | −1.0 | 96.0 | 10.75 |
| Spring front bolt, across the car | ±21.5 | 86.5 | 11.6 |
| Shackle top pin, across the car | ±21.5 | 137.9 | 18.5 |
| Underside of the body rail over the axle | ±21.5 | 108.0 | 20.0 |
| Left shock, top | 17.5 | 116.5 | 25.0 |
| Right shock, top | −17.5 | 109.0 | 25.0 |
| Brake hose, body end | 10.0 | 100.0 | 21.0 |

The rail height is Ford's ride-height figure: wheel center, half a tube, and 5.5 in. The body section's rail is drawn lower, its underside 15.4 in up over the axle, which would leave an inch between rail and tube and no room for the bumper. One of the two has to move before the car goes together.

How it looks, part by part:

| Part | Looks and place |
| --- | --- |
| Housing | Stamped steel, semi-gloss black, the paint full of runs. Two plain tubes meet a round banjo in the middle. The back is closed: a dome with a raised vertical hump down the middle (wider than it is deep) and a dimple either side. No cover, no plug in the back. The front is an open ring with a bare machined face and ten studs pointing forward. Each end has a forged flange with ears for four bolts whose heads are trapped behind it, threads outboard. Flat spring pads under the tubes at X 21.5 either side. |
| Carrier | Bare gray cast iron, heavily ribbed. From in front: a round bolting flange with the pinion nose low and just right of center, a smooth bulge over the ring gear to the left of it, ribs running out to the flange. Ten locknuts with copper washers under them; **the bottom two sit under the nose where a socket will not reach**. The filler plug is drawn in the front face on the right, an inch below the axle center (U). The metal ratio tag hangs on one of the upper nuts. |
| Pinion nose | A five-eared cast retainer bolted to the carrier's nose, with the flange's stamped dust deflector in front of it. The flange has two half-round saddles for the universal joint. Order from the front: nut, flange, seal, slinger, front bearing, collapsible spacer, retainer with both cups pressed in, O-ring, shim, rear bearing, pinion, pilot bearing and its pressed retainer. |
| Inside the carrier | Looking in from behind: ring gear left of center with its teeth facing right, pinion below and to the right of it, two bearing caps with their bolts pointing forward, a notched adjusting nut outboard of each bearing, and a small bent lock tab on each cap reaching into a notch. The case is two halves; both flanges sit on the ring gear's left side, and the bolts come through them from the left into the ring. |
| Axle end, from inboard out | Seal (in the tube), retainer ring, bearing (pressed on the shaft, flush in the housing end), housing flange, gasket, backing plate, retainer plate, four nuts, then the shaft flange with its five studs. The big hole in the flange lets a socket through to the nuts one at a time. |
| Brake | Seen from outside on the **left** wheel, front of the car to the left; the right is its mirror image. Primary shoe in front with the short lining, secondary behind with the long one. At the top a fixed anchor pin with a diamond guide plate on it and the cable's eye over that; a spring slants down from the pin to each shoe. Wheel cylinder under the pin, a push rod out to each shoe. Under it the parking link, a flat bar from lever (rear) to primary shoe (front), its small coil spring at the front end. The lever hangs behind the secondary shoe. The adjuster cable runs from the pin round a curved guide on the secondary shoe and down to the adjusting lever at the bottom rear. The star-wheel screw joins the shoes' lower ends, star wheel toward the rear shoe. The adjuster spring slants from the lever up and forward to the primary shoe. A pin, spring and cup hold each shoe at mid-height. Original colors on one 1970 car: rear retracting spring yellow, front green, adjuster spring blue, link spring maroon. |
| Drum | Gray cast iron, open side in, one thin groove round the outside near the open edge, five stud holes and a center hole. Three push nuts on three of the studs. |
| Wheel | The 1969 GT's styled steel wheel, as the owner's photographs show it: chrome trim ring, a stamped dish with twelve rectangular slots round a raised inner ring, dark charcoal in the slots, five exposed chrome lug nuts and a chrome cap with a red GT medallion. Drawn by `blender/assets/mustang/wheel.py`. Nothing here is sourced but the size. |
| Tire | Satin charcoal radial: crowned tread with circumferential grooves and shoulder blocks, a rib on the sidewall, and raised white letters GT RADIAL on the upper and lower arcs of both sidewalls, per the owner's request. |
| Springs | Under the axle. Nearly straight at ride height, the rear half longer, both ends higher than the middle. Four leaves with rounded ends and a steel clamp over the pack toward each end. The spring's center bolt head locates in the pad's hole. Two U-bolts go over each tube and down through a plate under the spring, nuts below. No rubber pads between spring and axle on a Mustang. |
| Front eye | A rubber-and-steel bushing pressed in the eye, one through bolt fitted from inboard, nut outboard, in a channel welded to the body rail (the body's part). |
| Shackle | At the rear: an outer bar with two studs pointing inboard, through rubber bushings in the body rail (top) and the spring eye (bottom), closed by a plain inner bar and two nuts. |
| Staggered shocks | Seen from the side, an X: the **left** shock stands behind the axle, the **right** one ahead of it. Both stand inboard of the springs and lean in at the top. Each spring plate has a tongue for the shock's lower stud; the tongue points back on the left and forward on the right, so one pattern of plate turned round fits both (S5017). The right shock's top bolts to the ordinary floor pocket; the left needs an extra stamped crossmember and pocket welded under the trunk floor farther back (S5017). Which side is which rests on general knowledge of these cars, not on a source read. |
| Brake plumbing | One hose from the body down to a brass block on top of the left tube, in a long bent strap. A steel tube runs from the block along the top of the left tube to the left wheel cylinder; another over the banjo, ahead of the hump, and along the right tube. Both enter their backing plates from inboard, level with the wheel cylinder. The vent hose, black and ribbed, loops up from the outer hole to a clip on the body. |
| Parking cables | Each leaves the front of its backing plate, runs forward and inward over the leaf spring and down to a floor bracket at X 14, Y −24, Z −4.6, where the housing ends. From there it is bare: the left one goes round the equalizer, the right one round the link's hook, and they meet in the connector under the transmission (`80-chassis.md`, `brakes.layout.park_*`). |

What turns, for the simulator:

| Moves | Turns about | How |
| --- | --- | --- |
| `raxle.pinion.gear` and everything pressed on it (flange, nut, slinger, spacer, both cones) | The line parallel to Y through X −1.0, Z −2.25 | Driveshaft speed; clockwise seen from in front when the car goes forward |
| `raxle.diff.ring_gear`, `raxle.diff.case`, `raxle.diff.case_cover`, side bearings' cones | The X axis through the datum | Pinion speed x 12/39, or x 10/35; the top moves forward |
| `raxle.diff.pinion_shaft`, its pin, `raxle.diff.pinion_gear_{1,2}` and washers | Carried round with the case | Each gear also spins on the cross-shaft: (left shaft − right shaft) ÷ 2 x 16/10, the two in opposite directions. Nothing when both wheels agree. |
| `raxle.diff.side_gear_lh`, then the left shaft, drum and wheel; the same on the right | The X axis | Their average is always the case's speed: if one is held, the other goes twice as fast |
| Brake shoes | Their lower ends, on the adjusting screw | Out 0.03 in at the top when the brake is applied; the secondary shoe stays on the anchor pin going forward |

### Part tree

```parttree
raxle | Rear axle, brakes and suspension | - | asset:ford_9in_rear
  raxle.housing | Axle housing | paint_satin_black
  raxle.vent | Axle vent and lockwasher | zinc_plated | threaded
  raxle.vent_hose | Axle vent hose | rubber_black | hose
  raxle.brake_hose | Rear brake hose and block | rubber_black | hose
  raxle.hose_bracket | Brake hose block strap | steel_black_oxide
  raxle.carrier | Differential carrier (third member) | cast_iron
  raxle.carrier_gasket | Carrier gasket | gasket_paper | gasket
  raxle.carrier_washers | Copper washers, carrier nuts (set) | copper
  raxle.ratio_tag | Axle ratio tag | zinc_plated
  raxle.fill_plug | Axle filler plug | steel_black_oxide | threaded
  raxle.diff | Differential | -
    raxle.diff.case | Differential case | cast_iron_machined
    raxle.diff.case_cover | Differential case cover | cast_iron_machined
    raxle.diff.ring_gear | Ring gear | steel_machined
    raxle.diff.pinion_shaft | Differential pinion shaft | steel_machined
    raxle.diff.pinion_shaft_pin | Differential pinion shaft lock pin | steel_machined
    raxle.diff.pinion_gear_{1,2} | Differential pinion gear {1,2} | steel_machined
    raxle.diff.pinion_gear_washer_{1,2} | Differential pinion thrust washer {1,2} | steel_machined
    raxle.diff.side_gear_{lh,rh} | {Left,Right} side gear | steel_machined
    raxle.diff.side_gear_washer_{lh,rh} | {Left,Right} side gear thrust washer | steel_machined
    raxle.diff.bearing_{lh,rh} | {Left,Right} side bearing | steel_machined
    raxle.diff.bearing_cup_{lh,rh} | {Left,Right} side bearing cup | steel_machined
    raxle.diff.adjuster_{lh,rh} | {Left,Right} side bearing adjusting nut | cast_iron_machined
    raxle.diff.adjuster_lock_{lh,rh} | {Left,Right} adjusting nut lock | steel_stamped
    raxle.diff.bearing_cap_{lh,rh} | {Left,Right} bearing cap | cast_iron_machined
  raxle.pinion | Drive pinion | -
    raxle.pinion.flange | Pinion flange and deflector | steel_machined
    raxle.pinion.seal | Pinion seal | rubber_black
    raxle.pinion.slinger | Oil slinger | steel_stamped
    raxle.pinion.front_bearing | Front pinion bearing | steel_machined
    raxle.pinion.spacer | Collapsible spacer | steel_machined
    raxle.pinion.retainer | Pinion retainer and bearing cups | cast_iron_machined
    raxle.pinion.retainer_oring | Pinion retainer O-ring | rubber_black | gasket
    raxle.pinion.shim | Pinion locating shim | steel_machined
    raxle.pinion.rear_bearing | Rear pinion bearing | steel_machined
    raxle.pinion.gear | Drive pinion | steel_machined
    raxle.pinion.pilot_bearing | Pinion pilot bearing | steel_machined
    raxle.pinion.pilot_retainer | Pilot bearing retainer | steel_stamped
  raxle.{lh,rh} | {Left,Right} rear wheel end | -
    raxle.{lh,rh}.wheel | {Left,Right} rear wheel, tire and GT cap | chrome
    raxle.{lh,rh}.drum | {Left,Right} brake drum | cast_iron_machined
    raxle.{lh,rh}.axle_shaft | {Left,Right} axle shaft and studs | steel_machined
    raxle.{lh,rh}.bearing_retainer | {Left,Right} axle bearing retainer plate | steel_black_oxide
    raxle.{lh,rh}.wheel_bearing | {Left,Right} axle bearing | steel_machined
    raxle.{lh,rh}.bearing_ring | {Left,Right} axle bearing retainer ring | steel_machined
    raxle.{lh,rh}.axle_seal | {Left,Right} axle seal | rubber_black
    raxle.{lh,rh}.shoe_primary | Primary brake shoe | friction_lining
    raxle.{lh,rh}.shoe_secondary | Secondary brake shoe | friction_lining
    raxle.{lh,rh}.spring_primary | Primary shoe retracting spring | paint_ford_blue
    raxle.{lh,rh}.spring_secondary | Secondary shoe retracting spring | zinc_dichromate
    raxle.{lh,rh}.anchor_plate | Anchor pin guide plate | zinc_dichromate
    raxle.{lh,rh}.hold_down | Hold-down pin, spring and cup | zinc_plated | x2
    raxle.{lh,rh}.cylinder_link | Wheel cylinder push rod | steel_machined | x2
    raxle.{lh,rh}.adjuster | Star-wheel adjusting screw | zinc_plated
    raxle.{lh,rh}.adjuster_cable | Self-adjuster cable | steel_machined
    raxle.{lh,rh}.cable_guide | Self-adjuster cable guide | zinc_plated
    raxle.{lh,rh}.adjuster_lever | Adjusting lever | zinc_plated
    raxle.{lh,rh}.adjuster_spring | Adjuster spring | paint_ford_blue
    raxle.{lh,rh}.parking_lever | Parking brake lever | steel_black_oxide
    raxle.{lh,rh}.parking_lever_clip | Parking lever clip and spring washer | steel_black_oxide
    raxle.{lh,rh}.parking_strut | Parking brake link and spring | zinc_dichromate
    raxle.{lh,rh}.parking_cable | {Left,Right} rear parking brake cable | rubber_black
    raxle.{lh,rh}.wheel_cylinder | {Left,Right} rear wheel cylinder | cast_iron
    raxle.{lh,rh}.bleeder | {Left,Right} rear bleeder screw | steel_black_oxide | threaded
    raxle.{lh,rh}.brake_tube | {Left,Right} axle brake tube | steel_machined | threaded
    raxle.{lh,rh}.adjusting_hole_plug | Adjusting hole plug | rubber_black
    raxle.{lh,rh}.backing_plate | {Left,Right} backing plate | paint_satin_black
    raxle.{lh,rh}.backing_gasket | Backing plate gasket | gasket_paper | gasket
    raxle.{lh,rh}.spring_plate | {Left,Right} spring and shock plate | steel_stamped
    raxle.{lh,rh}.u_bolt | Spring U-bolt | steel_black_oxide | x2
    raxle.{lh,rh}.leaf_spring | {Left,Right} leaf spring | steel_black_oxide
    raxle.{lh,rh}.spring_bushing | Spring front eye bushing | rubber_black
    raxle.{lh,rh}.shackle | Spring shackle, outer bar and studs | steel_black_oxide
    raxle.{lh,rh}.shackle_bar | Spring shackle inner bar | steel_black_oxide
    raxle.{lh,rh}.shackle_bushing_outer | Shackle outer bushing | rubber_black | x2
    raxle.{lh,rh}.shackle_bushing_inner | Shackle inner bushing | rubber_black | x2
    raxle.{lh,rh}.shock | {Left,Right} rear shock absorber | paint_satin_black | unit
    raxle.{lh,rh}.shock_upper_bushing | Shock upper bushings and washers (set) | rubber_black
    raxle.{lh,rh}.shock_lower_bushing | Shock lower bushings and washers (set) | rubber_black
    raxle.{lh,rh}.shock_cover | Shock access cover, trunk floor | steel_stamped
    raxle.{lh,rh}.axle_bumper | Axle bumper | rubber_black
```

### Fasteners

Quantities on `{lh,rh}` rows are per side.

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `raxle.carrier.nut` | Carrier to housing locknuts | 10 | 3/8-24, cadmium plated, on studs with copper washers | 30–40 ft-lb | any | B | S5001 S5012 S5008 | Disputed: 30–40 in Ford's 1967 manual, 25–40 in a later Ford list. 30–40 satisfies both. Cross-wise. The bottom two need a wrench, not a socket. |
| `raxle.pinion.retainer.bolt` | Pinion retainer bolts | 5 | Not published | 30–45 ft-lb | any | B | S5001 S5008 | Count from the manual's exploded view. |
| `raxle.diff.ring_gear.bolt` | Ring gear bolts | 10 | 7/16-20 | 70–80 ft-lb | any | B | S5001 S5008 | Disputed: 65–80 in Ford's 1967 manual, 70–85 in a later Ford list. 70–80 satisfies both. Alternately across the gear. They also hold the two halves of the case together. |
| `raxle.diff.bearing_cap_{lh,rh}.bolt` | {Left,Right} differential bearing cap bolts | 2 | Not published | 70–85 ft-lb | any | B | S5001 S5008 | While the bearings are being adjusted: full torque once to seat them, slacken, then 25 ft-lb. |
| `raxle.diff.adjuster_lock_{lh,rh}.bolt` | {Left,Right} adjusting nut lock bolt | 1 | Not published | 12–25 ft-lb | single | B | S5001 S5008 | |
| `raxle.pinion.flange.nut` | Pinion nut | 1 | Integral locknut and washer; thread not published | 175 ft-lb minimum, then on until the bearing preload is met | single | B | S5001 | Never back it off to reduce preload: fit a new collapsible spacer instead. A used spacer that will not reach 175 is replaced too. |
| `raxle.brake_hose.bolt` | Brake hose block bolt and lockwasher | 1 | Taper pipe thread in the housing | 12–18 ft-lb | single | B | S5001 S5012 | Also holds the strap. Two-hole housing only; on a one-hole housing the vent does this. |
| `raxle.{lh,rh}.wheel.lug_nut` | {Left,Right} rear wheel lug nuts | 5 | Not published | 70–115 ft-lb | sequence | B | S5001 | |
| `raxle.{lh,rh}.drum.retainer` | {Left,Right} drum push nuts | 3 | Push-on speed nut on a wheel stud | No published torque | any | B | S5001 | Pushed on by hand. |
| `raxle.{lh,rh}.wheel_cylinder.bolt` | {Left,Right} wheel cylinder bolts | 2 | Not published | 10–20 ft-lb | any | B | S5001 | The manual gives the torque for a 10 in brake; the count is read off its drawing. |
| `raxle.{lh,rh}.bearing_retainer.nut` | {Left,Right} axle bearing retainer nuts | 4 | 3/8-24 (9/16 in socket) | 35–40 ft-lb | any | B | S5001 S5008 S5009 S5012 | Disputed: 30–40 in Ford's 1967 manual, 35–55 in a later Ford list. 35–40 satisfies both. Reached through the hole in the axle flange. They clamp the retainer plate, backing plate and gasket to the housing. |
| `raxle.{lh,rh}.spring_plate.nut` | {Left,Right} spring U-bolt nuts | 4 | Not published | 30–45 ft-lb | any | B | S5001 | |
| `raxle.{lh,rh}.leaf_spring.front_bolt` | {Left,Right} spring front eye bolt, washer and locknut | 1 | Not published | 30–50 ft-lb | single | B | S5001 | In from the inboard side. Final torque with the car's weight on the springs. |
| `raxle.{lh,rh}.shackle_bar.nut` | {Left,Right} shackle nuts | 2 | Not published | 15–22 ft-lb | any | B | S5001 | Inboard. Final torque with the car's weight on the springs. |
| `raxle.{lh,rh}.shock.upper_nut` | {Left,Right} rear shock upper nut | 1 | Not published | 15–25 ft-lb | single | B | S5001 | In the trunk, under a cover in the floor. |
| `raxle.{lh,rh}.shock.lower_nut` | {Left,Right} rear shock lower nut | 1 | Not published | 15–22 ft-lb | single | B | S5001 | Disputed: the same manual prints 15–25 in one part and 15–22 in another. 15–22 satisfies both. Under the spring plate. |
| `raxle.{lh,rh}.shock_cover.screw` | {Left,Right} trunk floor access cover screws | TBD | Not published | No published torque | any | U | — | The manual says there is a cover, not how it is held. |
| `raxle.{lh,rh}.axle_bumper.nut` | {Left,Right} axle bumper to body rail | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | |

```seq
group: raxle.{lh,rh}.wheel.lug_nut
positions: numbered clockwise from the top stud
tighten: 1, 3, 5, 2, 4
steps: Snug in this star order | Final torque in the same order with the wheel on the ground
```

Threaded parts:

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `raxle.fill_plug` | Not published | 15–50 ft-lb | C | S5008 | |
| `raxle.vent` | Taper pipe thread, about 1/2 in long; split lockwasher | No published torque | B | S5012 | Pipe thread in thin metal: snug only. |
| `raxle.{lh,rh}.brake_tube` | 3/8-24 at the hose block (28-spline axle); the wheel cylinder end not found | 8–15 ft-lb | B | S5001 S5011 | The figure for a 3/8-24 tube nut. |
| `raxle.{lh,rh}.bleeder` | Not published | No published torque | U | — | |

### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `raxle.{lh,rh}.drum` | `raxle.{lh,rh}.wheel` | — | Behind the wheel | B | S5001 |
| `raxle.{lh,rh}.drum.retainer` | `raxle.{lh,rh}.wheel` | — | Behind the wheel | B | S5001 |
| `raxle.{lh,rh}.spring_primary` | `raxle.{lh,rh}.drum` | — | Brake shoes: the retracting springs first | B | S5001 |
| `raxle.{lh,rh}.adjuster_cable` | `raxle.{lh,rh}.spring_primary` | — | Its eye sits on the anchor pin under the primary spring's hook | B | S5001 |
| `raxle.{lh,rh}.spring_secondary` | `raxle.{lh,rh}.adjuster_cable` | `raxle.{lh,rh}.cable_guide` | The cable passes over the spring's hook and the guide is trapped under it | B | S5001 |
| `raxle.{lh,rh}.cable_guide` | `raxle.{lh,rh}.spring_secondary` | — | Held by the secondary spring | B | S5001 |
| `raxle.{lh,rh}.anchor_plate` | `raxle.{lh,rh}.spring_secondary` | — | Under both springs on the anchor pin | B | S5012 |
| `raxle.{lh,rh}.adjuster_spring` | `raxle.{lh,rh}.drum` | — | Behind the drum | B | S5001 |
| `raxle.{lh,rh}.adjuster_lever` | `raxle.{lh,rh}.adjuster_spring raxle.{lh,rh}.adjuster_cable` | — | Held by the cable and the spring | B | S5001 |
| `raxle.{lh,rh}.hold_down` | `raxle.{lh,rh}.drum` | — | Behind the drum | B | S5001 |
| `raxle.{lh,rh}.shoe_primary` | `raxle.{lh,rh}.hold_down raxle.{lh,rh}.spring_primary` | `raxle.{lh,rh}.adjuster raxle.{lh,rh}.adjuster_spring raxle.{lh,rh}.parking_strut` | Brake shoes: retracting springs and hold-downs off, then the shoes lift away with the adjuster | B | S5001 |
| `raxle.{lh,rh}.shoe_secondary` | `raxle.{lh,rh}.hold_down raxle.{lh,rh}.spring_secondary` | `raxle.{lh,rh}.adjuster raxle.{lh,rh}.adjuster_spring raxle.{lh,rh}.adjuster_lever raxle.{lh,rh}.parking_lever raxle.{lh,rh}.parking_lever_clip` | Brake shoes: the parking lever comes away on the secondary shoe | B | S5001 |
| `raxle.{lh,rh}.adjuster` | `raxle.{lh,rh}.adjuster_lever` | — | Between the shoes' lower ends, under the lever | B | S5001 |
| `raxle.{lh,rh}.parking_strut` | `raxle.{lh,rh}.shoe_primary` | — | Trapped between the two shoes | B | S5001 |
| `raxle.{lh,rh}.parking_lever` | `raxle.{lh,rh}.shoe_secondary` | — | On the back of the secondary shoe | B | S5001 |
| `raxle.{lh,rh}.parking_lever_clip` | `raxle.{lh,rh}.drum` | — | Behind the drum | B | S5001 |
| `raxle.{lh,rh}.cylinder_link` | `raxle.{lh,rh}.shoe_primary raxle.{lh,rh}.shoe_secondary` | — | Trapped between the shoes and the cylinder | B | S5001 |
| `raxle.{lh,rh}.parking_cable` | `raxle.{lh,rh}.shoe_secondary in the truck: brakes.park.connector brakes.park.cable_bracket_{lh,rh}.clip` | — | Its ends hook on the parking lever and the connector, and a clip holds it at the rail | B | S5001 S8001 |
| `raxle.{lh,rh}.wheel_cylinder` | `raxle.{lh,rh}.cylinder_link raxle.{lh,rh}.brake_tube` | `raxle.{lh,rh}.bleeder` | Between the shoes; its tube comes off behind the plate | B | S5001 |
| `raxle.{lh,rh}.bearing_retainer.nut` | `raxle.{lh,rh}.drum` | — | Reached through the hole in the axle flange once the drum is off | B | S5001 |
| `raxle.{lh,rh}.axle_shaft` | `raxle.{lh,rh}.bearing_retainer.nut` | `raxle.{lh,rh}.bearing_retainer raxle.{lh,rh}.wheel_bearing raxle.{lh,rh}.bearing_ring` | Axle shaft: the bearing, ring and plate stay on the shaft and come out with it | B | S5001 |
| `raxle.{lh,rh}.bearing_retainer` | `raxle.{lh,rh}.axle_shaft` | — | Loose on the shaft between the bearing and the flange | B | S5001 |
| `raxle.{lh,rh}.wheel_bearing` | `raxle.{lh,rh}.axle_shaft raxle.{lh,rh}.bearing_ring` | — | Pressed on the shaft behind its ring | B | S5001 |
| `raxle.{lh,rh}.bearing_ring` | `raxle.{lh,rh}.axle_shaft` | — | Pressed on the shaft; split with a chisel | B | S5001 |
| `raxle.{lh,rh}.axle_seal` | `raxle.{lh,rh}.axle_shaft` | — | In the housing end behind the bearing | B | S5001 |
| `raxle.{lh,rh}.backing_plate` | `raxle.{lh,rh}.axle_shaft raxle.{lh,rh}.brake_tube raxle.{lh,rh}.parking_cable` | `raxle.{lh,rh}.wheel_cylinder raxle.{lh,rh}.bleeder raxle.{lh,rh}.shoe_primary raxle.{lh,rh}.shoe_secondary raxle.{lh,rh}.adjusting_hole_plug` | The shaft's flange stands in front of it | B | S5001 |
| `raxle.{lh,rh}.backing_gasket` | `raxle.{lh,rh}.backing_plate` | — | Behind the backing plate | B | S5001 S5012 |
| `raxle.carrier.nut` | `in the truck: driveline.rear_shaft` | — | Carrier: the driveshaft off the pinion flange | B | S5001 |
| `raxle.carrier` | `raxle.lh.axle_shaft raxle.rh.axle_shaft in the truck: driveline.rear_shaft` | `raxle.diff raxle.pinion raxle.fill_plug raxle.ratio_tag raxle.carrier_washers` | Carrier: both shafts pulled out of the side gears and the driveshaft off; pinion and differential come out in the carrier | B | S5001 |
| `raxle.carrier_washers` | `raxle.carrier.nut` | — | Under the nuts | B | S5001 |
| `raxle.ratio_tag` | `raxle.carrier.nut` | — | Under one of the nuts | B | S5001 |
| `raxle.carrier_gasket` | `raxle.carrier` | — | Behind the carrier | B | S5001 |
| `raxle.diff.adjuster_lock_{lh,rh}` | `in the truck: raxle.diff` | — | Inside the housing: it comes out with the third member | B | S5001 |
| `raxle.diff.adjuster_lock_{lh,rh}.bolt` | `in the truck: raxle.diff` | — | Inside the housing: it comes out with the third member | B | S5001 |
| `raxle.diff.bearing_cap_{lh,rh}` | `raxle.diff.adjuster_lock_{lh,rh}` | — | Differential: the locks first, then the caps | B | S5001 |
| `raxle.diff.bearing_cap_{lh,rh}.bolt` | `in the truck: raxle.diff` | — | Inside the housing: it comes out with the third member | B | S5001 |
| `raxle.diff.adjuster_{lh,rh}` | `raxle.diff.bearing_cap_{lh,rh}` | — | Threaded between the cap and the carrier | B | S5001 |
| `raxle.diff.case` | `raxle.diff.adjuster_lh raxle.diff.adjuster_rh` | `raxle.diff.case_cover raxle.diff.ring_gear raxle.diff.pinion_shaft raxle.diff.pinion_shaft_pin raxle.diff.pinion_gear_{1,2} raxle.diff.pinion_gear_washer_{1,2} raxle.diff.side_gear_{lh,rh} raxle.diff.side_gear_washer_{lh,rh} raxle.diff.bearing_{lh,rh} raxle.diff.bearing_cup_{lh,rh}` | Differential: caps and adjusters off, then the whole case lifts out | B | S5001 |
| `raxle.diff.bearing_cup_{lh,rh}` | `raxle.diff.adjuster_{lh,rh}` | — | Held by the cap and the adjuster | B | S5001 |
| `raxle.diff.bearing_{lh,rh}` | `raxle.diff.adjuster_lh raxle.diff.adjuster_rh` | — | Pressed on the case: pulled once the differential is out | B | S5001 |
| `raxle.diff.ring_gear.bolt` | `raxle.diff.adjuster_lh raxle.diff.adjuster_rh` | — | On the bench, with the differential out of the carrier | B | S5001 |
| `raxle.diff.ring_gear` | `raxle.diff.adjuster_lh raxle.diff.adjuster_rh` | — | On the bench, with the differential out of the carrier | B | S5001 |
| `raxle.diff.pinion_shaft_pin` | `raxle.diff.ring_gear` | — | The ring gear covers it | B | S5001 |
| `raxle.diff.case_cover` | `raxle.diff.ring_gear` | — | The ring gear bolts hold the two halves together | B | S5001 |
| `raxle.diff.pinion_shaft` | `raxle.diff.pinion_shaft_pin` | — | Locked by the pin | B | S5001 |
| `raxle.diff.pinion_gear_{1,2}` | `raxle.diff.pinion_shaft raxle.diff.case_cover` | `raxle.diff.pinion_gear_washer_{1,2}` | Turn on the cross-shaft inside the case | B | S5001 |
| `raxle.diff.side_gear_lh` | `raxle.diff.case_cover` | `raxle.diff.side_gear_washer_lh` | Inside the case | B | S5001 |
| `raxle.diff.side_gear_rh` | `raxle.diff.pinion_gear_{1,2}` | `raxle.diff.side_gear_washer_rh` | Behind the two pinion gears | B | S5001 |
| `raxle.pinion.flange` | `in the truck: driveline.rear_shaft` | — | The driveshaft bolts to it | B | S5001 |
| `raxle.pinion.flange.nut` | `in the truck: driveline.rear_shaft` | — | Behind the driveshaft | B | S5001 |
| `raxle.pinion.seal` | `raxle.pinion.flange` | — | Behind the flange | B | S5001 |
| `raxle.pinion.slinger` | `raxle.pinion.seal` | — | Behind the seal | B | S5001 |
| `raxle.pinion.retainer.bolt` | `raxle.diff.case` | — | Pinion: the differential comes out of the carrier first | B | S5001 |
| `raxle.pinion.retainer` | `raxle.diff.case` | `raxle.pinion.gear raxle.pinion.rear_bearing raxle.pinion.spacer raxle.pinion.front_bearing raxle.pinion.retainer_oring raxle.pinion.slinger raxle.pinion.seal raxle.pinion.flange` | Pinion: the retainer draws the pinion out with it | B | S5001 |
| `raxle.pinion.retainer_oring` | `raxle.pinion.retainer` | — | In a groove round the retainer | B | S5001 |
| `raxle.pinion.shim` | `raxle.pinion.retainer` | — | Between retainer and carrier | B | S5001 |
| `raxle.pinion.gear` | `raxle.pinion.retainer.bolt raxle.pinion.flange` | `raxle.pinion.rear_bearing` | Pressed out of the retainer once that is off the carrier and the flange is off | B | S5001 |
| `raxle.pinion.spacer` | `raxle.pinion.gear` | — | On the pinion between the bearings | B | S5001 |
| `raxle.pinion.front_bearing` | `raxle.pinion.gear raxle.pinion.slinger` | — | Inside the retainer | B | S5001 |
| `raxle.pinion.rear_bearing` | `raxle.pinion.gear` | — | Pressed on the pinion | B | S5001 |
| `raxle.pinion.pilot_retainer` | `raxle.pinion.retainer` | — | Behind the pinion's inner end | B | S5001 |
| `raxle.pinion.pilot_bearing` | `raxle.pinion.pilot_retainer` | — | Held by its pressed retainer | B | S5001 |
| `raxle.hose_bracket` | `raxle.brake_hose.bolt` | — | Under the brake hose block | B | S5012 |
| `raxle.brake_hose` | `raxle.lh.brake_tube raxle.rh.brake_tube in the truck: brakes.line_rear.tube_nut brakes.hose_clip_rear` | — | Both axle tubes screw into its block, and the tube from the valve into its other end | C | S5011 S8001 |
| `raxle.vent` | `raxle.vent_hose` | — | The hose pushes onto it | B | S5012 |
| `raxle.{lh,rh}.shock.upper_nut` | `raxle.{lh,rh}.shock_cover` | — | Under the cover in the trunk floor | B | S5001 |
| `raxle.{lh,rh}.shock` | `raxle.{lh,rh}.shock_cover` | `raxle.{lh,rh}.shock_upper_bushing raxle.{lh,rh}.shock_lower_bushing` | The upper nut is under the cover | B | S5001 |
| `raxle.{lh,rh}.shock_upper_bushing` | `raxle.{lh,rh}.shock.upper_nut` | — | On the shock's upper stud | B | S5001 |
| `raxle.{lh,rh}.shock_lower_bushing` | `raxle.{lh,rh}.shock.lower_nut` | — | On the shock's lower stud | B | S5001 |
| `raxle.{lh,rh}.spring_plate` | `raxle.{lh,rh}.shock.lower_nut` | — | Leaf spring: the shock off the plate first | B | S5001 |
| `raxle.{lh,rh}.u_bolt` | `raxle.{lh,rh}.spring_plate` | — | Leaf spring: the plate holds the U-bolts up | B | S5001 |
| `raxle.{lh,rh}.shackle_bushing_inner` | `raxle.{lh,rh}.shackle_bar` | — | Behind the inner bar | B | S5001 |
| `raxle.{lh,rh}.shackle` | `raxle.{lh,rh}.shackle_bar` | `raxle.{lh,rh}.shackle_bushing_outer` | Leaf spring: inner bar off, then the outer bar and studs draw out | B | S5001 |
| `raxle.{lh,rh}.shackle_bushing_outer` | `raxle.{lh,rh}.shackle` | — | On the shackle's studs | B | S5001 |
| `raxle.{lh,rh}.leaf_spring` | `raxle.{lh,rh}.spring_plate raxle.{lh,rh}.shackle` | `raxle.{lh,rh}.spring_bushing` | Leaf spring: plate and shackle off, then the front eye bolt | B | S5001 |
| `raxle.{lh,rh}.spring_bushing` | `raxle.{lh,rh}.leaf_spring` | — | Pressed in the front eye | B | S5001 |
| `raxle.housing` | `raxle.carrier.nut raxle.{lh,rh}.backing_plate raxle.{lh,rh}.u_bolt raxle.{lh,rh}.brake_tube raxle.vent raxle.brake_hose.bolt in the truck: raxle.carrier` | `raxle.carrier_gasket raxle.{lh,rh}.axle_seal raxle.hose_bracket` | Housing: carrier, backing plates, brake tubes and vent off, then the U-bolts | B | S5001 |

### Supplies

| Supply ID | When | Kind | Item | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `gear_oil_rear` | `raxle.carrier` | fluid | Hypoid gear lubricant ESW-M2C105-A or today's equivalent, 5 US pt | B | S5001 |
| `gasket_rear_carrier` | `raxle.carrier` | part | Carrier gasket and ten copper washers | B | S5001 |
| `gasket_backing_plate` | `raxle.{lh,rh}.backing_plate` | part | Backing plate gasket | B | S5001 S5012 |
| `axle_bearing_rear` | `raxle.{lh,rh}.wheel_bearing` | part | Axle bearing and retainer ring: neither can be used twice | B | S5001 |
| `axle_seal_rear` | `raxle.{lh,rh}.axle_seal` | part | Axle seal, soaked half an hour in SAE 10 oil | B | S5001 |
| `pinion_seal_rear` | `raxle.pinion.seal` | part | Pinion seal, soaked half an hour in SAE 10 oil | B | S5001 |
| `pinion_spacer_rear` | `raxle.pinion.spacer` | part | Collapsible spacer | B | S5001 |
| `brake_fluid_rear` | `raxle.{lh,rh}.wheel_cylinder raxle.{lh,rh}.brake_tube raxle.brake_hose` | fluid | Brake fluid; bleed the rear brakes afterward | B | S5001 |
| `slide_hammer_rear` | `raxle.{lh,rh}.axle_shaft` | tool | Slide hammer and axle flange adapter | B | S5001 |
| `press_rear_bearing` | `raxle.{lh,rh}.wheel_bearing raxle.pinion.rear_bearing` | tool | Arbor press | B | S5001 |
| `cylinder_clamp_rear` | `raxle.{lh,rh}.shoe_primary` | tool | Wheel cylinder clamp | B | S5001 |
| `inch_pound_wrench_rear` | `raxle.pinion.flange.nut` | tool | Inch-pound torque wrench, for pinion preload | B | S5001 |
| `backlash_gauge_rear` | `raxle.diff.case` | tool | Dial indicator, for backlash and preload | B | S5001 |

### Procedures

**Wheel and drum** (S5001):

1. Slacken the five lug nuts with the tire on the ground, then raise the car and take the wheel off.
2. Pull the three push nuts off the studs and slide the drum off. If it will not pass the shoes, take the rubber plug out of the backing plate, hold the adjusting lever off the star wheel and back the screw off.
3. On refitting, set the shoes just clear of the drum, push the drum and push nuts on, fit the wheel, and tighten 1-3-5-2-4 to 70–115 ft-lb.

**Brake shoes** (S5001):

1. Wheel and drum off. Clamp the wheel cylinder so its pistons cannot come out.
2. Unhook the primary retracting spring from the anchor pin, lift the cable's eye off, unhook the secondary spring and take out the cable guide and the anchor pin plate.
3. Unhook the adjuster spring; take off the adjusting lever.
4. Press and turn the two hold-down cups; take out pins and springs.
5. Lift both shoes away with the adjusting screw. Take out the parking brake link and its spring.
6. Unhook the parking cable from its lever. Move the lever to the new secondary shoe: pin, spring washer, then crimp the clip.
7. Going back: a light coat of high-temperature grease where the shoes rub on the plate, and on the adjuster's threads. Secondary spring before the cable's eye, primary spring last; the eye's crimped side faces the backing plate.
8. Parts are handed. The adjusting screw's socket is stamped R or L, and so are the levers; two grooves round the pivot nut mean right, one means left. The star wheel goes toward the secondary shoe.
9. Screw the adjuster fully in, then back it out half a turn. The lever should meet the star wheel 3/16 in (within 1/32) above the screw's center.

**Axle shaft, bearing and seal** (S5001):

1. Wheel and drum off.
2. Turn the shaft to bring the big hole in its flange to each of the four retainer nuts in turn, and take them off.
3. Pull the shaft with a slide hammer. Run one nut back on to hold the backing plate up.
4. Only to replace the bearing: nick the retainer ring deeply with a cold chisel in several places until it slides off, then press the shaft out of the bearing. Neither goes back on.
5. Slide the retainer plate on, press the new bearing fully home, then press the new ring on against it. **Two separate pressings, never both at once.**
6. Pull the old seal. Soak the new one half an hour in SAE 10 oil, seal its outer edge, and drive it in square.
7. New gasket between housing and backing plate. Slide the shaft in without dragging the splines over the seal, find the side gear's splines, and push until the bearing seats.
8. Plate over the bolts, four nuts, 35–40 ft-lb.

**Carrier, out and in** (S5001):

1. Wheels, drums and both axle shafts out: only a few inches are needed to clear the side gears.
2. Mark the driveshaft and pinion flange, unbolt the joint and tie the shaft up.
3. Drain pan underneath. Take off the ten carrier nuts; the oil comes out round the gasket as the carrier moves. It is heavy: support it on a jack, then lift it forward off the studs.
4. Clean both faces. New gasket, carrier onto the studs, a new copper washer under every nut, 30–40 ft-lb cross-wise. The ratio tag goes back under its nut.
5. Shafts, drums and driveshaft back; fill with 5 pints to the bottom of the filler hole.

**Differential, on the bench** (S5001):

1. Carrier out. Measure backlash before anything is disturbed.
2. Mark one bearing cap and its adjuster with a punch. Take off the locks, then the caps and adjusting nuts, and lift the differential out with its cups.
3. Take out the ten ring gear bolts and tap the ring gear off.
4. Drive the lock pin out, part the two halves of the case, drift out the pinion shaft, then lift out the gears and thrust washers.
5. Going back: gears oiled, washers 0.030 to 0.032 in, pin below the surface. Ring gear bolts 70–80 ft-lb, alternately across.
6. Cups on, differential in, adjusting nuts in so their threads enter cap and carrier alike, caps on their marks. Cap bolts to 70–85, slacken, then 25.
7. Left nut is the ring gear's, right the pinion's. Run the right one back, then the left in until backlash just goes. Left back 1 to 1-1/2 notches, right in until it touches, and turn the gears both ways to seat the bearings. Right off again; left in to take up what backlash there is, leaving a slot where its lock will reach; right in until it touches.
8. Now turn the right nut on for preload: the caps spread 0.008 to 0.012 in with new bearings, 0.005 to 0.008 with the old. That usually brings the backlash right: 0.008 to 0.012 in, varying no more than 0.003 round the gear. To change it, slacken one nut and tighten the other the same amount, **always finishing with a tightening move**.
9. Check the tooth pattern. Cap bolts 70–85, locks 12–25 ft-lb.

**Pinion, seal and preload** (S5001):

1. Differential out of the carrier. Take off the five retainer bolts and draw the pinion out in its retainer. Keep the shim: it sets pinion depth.
2. Hold the flange, take off the nut, pull the flange, then press the pinion out of the retainer.
3. New spacer, new seal, new O-ring. Pinion back through the retainer, flange on.
4. Nut to at least 175 ft-lb, then a little at a time, turning the pinion, until it takes 22–32 in-lb to turn with new bearings or 8–14 with the old. **Overshoot means another new spacer; never slacken the nut.**
5. Snap the O-ring into its groove, oiled, without rolling it. Shim and retainer onto the carrier, 30–45 ft-lb. Line up any painted timing marks.
6. A thicker shim moves the pinion away from the ring gear; a thinner one moves it in.

**Leaf spring** (S5001):

1. Raise the car by the body so the axle hangs, with a jack under the axle.
2. Shock off the spring plate; four U-bolt nuts off; plate and U-bolts off. Lift the axle clear of the spring.
3. At the back: two nuts, inner bar, two inner bushings, then the outer bar and its bushings.
4. At the front: nut, then the bolt, which comes out inboard. Lower the spring.
5. Going back, everything finger tight until the car's weight is on the axle. Then U-bolt nuts 30–45, front eye 30–50, shackle 15–22 ft-lb.

**Rear shock** (S5001):

1. Underneath: take off the lower nut at the spring plate.
2. In the trunk: lift out the floor cover over the shock and take off the upper nut, washer and bushing. Push the shock shut and take it out from below.
3. Going back, top first: a washer and bushing each side of the mount, nut, cover; then the bottom.

### Check on the car

1. **Which side's shock is ahead of the axle**, and whether the floor has the welded pocket for it. The model has the left behind, the right ahead.
2. **The tag on the carrier**: it gives the true ratio. A 351 car with air conditioning most likely left Ford with 3.00.
3. Tire size on the sidewall, the rear shoes' width (2 in or 1-3/4), and the wheel's offset: everything at all four corners is drawn from these.
4. Pinion flange: how far right of the car's center line, and how far ahead of the axle tube's center, the rear universal joint sits. Both are estimates, and the driveshaft is drawn to them.
5. Leaves per spring, spring eye to center bolt lengths, and the shackle's length.
6. How the trunk floor covers and the two axle bumpers are fastened, and with how many.
7. Where the filler plug is on the carrier's face.
8. Whether a pinion snubber (a rubber bumper on a bracket over the pinion nose, held by three of the pinion retainer's bolts) is fitted. High-performance 9-inch Mustangs had one (S5012). It is left out of the model.
9. Lug nut, U-bolt nut and pinion nut sizes.

### Sources

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S5001 | Ford shop manual, Cougar, Falcon, Fairlane and Mustang: parts 2-1 to 2-3 (brakes), 3-1 to 3-3 (suspension), 4-1 to 4-3 (9-inch axle), read page by page from the scan | Ford publication | 1967 | https://archive.org/details/1967shopmanual |
| S5002 | FIA homologation form 1562, Mustang Boss 302, group 2 | Homologation papers supplied by Ford | 1969 | https://historicdb.fia.com/sites/default/files/car_attachment/1589589001/homologation_form_number_1562_group_2.pdf |
| S5003 | FIA homologation form 5273, Mustang Boss 302, group 1 | Homologation papers supplied by Ford | 1969 | https://historicdb.fia.com/sites/default/files/car_attachment/1649336401/homologation_form_number_5273_group_1.pdf |
| S5007 | Over-Drive magazine, 1969 Ford Mustang fact sheet (equipment, axle ratios) | Magazine | 1969 | https://over-drive-magazine.com/2023/11/10/1969-ford-mustang-fact-sheet |
| S5008 | 7173mustangs, rebuilding a Ford 9-inch, part 2, with a later Ford torque list | Forum | 1971–1973 | https://7173mustangs.com/threads/how-to-rebuild-a-ford-9-inch-part-2.1024/ |
| S5009 | The Ranger Station, Ford 9-inch axles | Specialist page | 1957–1986 | https://www.therangerstation.com/tech/ford-9-inch-axles/ |
| S5010 | Mustang Forums, axle housing width | Forum | 1967–1970 | https://mustangforums.com/forum/classic-mustangs-tech/221408-axle-housing-width.html |
| S5011 | Concours Mustang forum: threads 31721, 27732, 32008, 6847, 19104, 30554, 31307 | Forum | 1967–1970 | https://www.concoursmustang.com/forum/ |
| S5012 | Anghel Restorations, 9-inch guides: axle housings; backing plates and drums; pinion snubber brackets | Restoration specialist | 1965–1973 | https://anghelrestorations.com/mustang-factoids/ |
| S5013 | Wikipedia, Ford 9-inch axle | Encyclopedia | 1957–1986 | https://en.wikipedia.org/wiki/Ford_9-inch_axle |
| S5014 | SAAC forum, rear shoe width of 390 and 428 cars | Forum | 1967–1969 | https://www.saac.com/forum/index.php?msg=163800 |
| S5015 | Mustang Specs, 1969 Ford Mustang | Enthusiast site | 1969 | https://www.mustangspecs.com/1969-ford-mustang/ |
| S5016 | Scott Drake 14 x 6 styled steel wheel, retail listing (read only as a search result) | Reproduction parts | 1967–1973 | https://www.vividracing.com/scott-drake-14x6-styled-steel-wheel-chromecharcoal-p-153770331.html |
| S5017 | Mustangs and More and 7173mustangs, threads on staggered shocks | Forum | 1968–1973 | https://7173mustangs.com/threads/staggered-shocks.422/ |
| S5018 | Frame chart, 1970 Ford Mustang, on the Boss 302 Registry | Frame-shop chart | 1970 | https://www.boss302.com/framed.php |
| S5019 | FIA recognition form 5249, 1969 Mustang 351 Fastback | Manufacturer's homologation form | 1969 | https://historicdb.fia.com/sites/default/files/car_attachment/1649336401/homologation_form_number_5249_group_1.pdf |
