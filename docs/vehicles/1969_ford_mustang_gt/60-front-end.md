## Front suspension, disc brakes and steering

Unequal-length arms on each side: a long stamped lower arm on one pivot bolt, a short upper arm bolted through the side of the shock tower, and a coil spring standing **on the upper arm** with the shock absorber inside it. A strut rod running forward from the lower arm takes the place of a wide-based arm. The steering linkage lies behind the axle: an ordinary manual-type recirculating-ball box, with the power assist bolted to the linkage instead of built into the box. The steering column and wheel are in the interior section, the pump in the accessories section.

Four things surprise people:

- **The brake is not the four-piston one.** This car has a single-piston floating caliper. See the next table.
- **The steering box has no hydraulics in it.** A spool valve on the left end of the center link senses the Pitman arm's push, and a cylinder behind the link does the work.
- **The upper arm is the spring's base.** Nothing above or behind the lower ball joint can be undone until the spring is compressed or the upper arm is blocked.
- **Camber and caster adjust at the lower arm:** camber at the cam on its pivot bolt, caster at the strut rod's two nuts. There are no shims.

The torque figures for the brakes and hubs are Ford's for 1969 (S6001). Those for the suspension and steering are Ford's for the 1968 Mustang (S6002), which has the same front end; no 1969 volume covering them was found.

### Where the sources disagree with the brief

| Subject | The brief, or a common claim | The sources | What the model does |
| --- | --- | --- | --- |
| Front disc brake | "Front power disc brakes", no type. The Kelsey-Hayes four-piston fixed caliper is often said to run into 1968 and 1969. | Ford's 1969 manual gives the floating single-piston caliper to every model but the Lincoln Continental, and the four-piston fixed one to the Lincoln only (S6001). Ford's 1968 and 1970 Mustang manuals and the 1969 racing papers agree: one 2.38 in piston a side (S6002 S6003 S6004 S6005). Four pistons on a Mustang means 1965 to 1967. | Floating, one piston |
| How that caliper bolts on | Bracket and a "four-bolt spindle" | Two bolts of different sizes, upper and lower, through an anchor plate (S6001) | Two bolts a side |
| Maker of the power steering | "Bendix-style" | Ford's specification sheet says linkage type, make Ford (S6005). It is the Bendix pattern. | Linkage type |
| Front track | Not given | 58.5 in on Ford's fact sheet (S6010), 59.0 on the racing papers of a 1969 351 fastback (S6006), 58.1 for 1968 (S6002) | 58.5, to keep one wheel figure for the car (`raxle.layout.wheel_faces`) |
| Lower arm length | Not given | An owner measured a 1970 arm at 13-3/16 in (S6012). A body shop's frame chart puts the two pivot bolts 19-1/8 in apart (S6007), from which that arm would carry the ball joint too far inboard to meet the wheel. | 15.1 in, to fit the chart |
| Sway bar | Not given | 0.85 in on Ford's Boss 302 sheet (S6005); a bushing seller lists 11/16 (S6015) | 0.85 in |
| Inner wheel bearing bore | Not given | Ford's sheet prints 1.75 in (S6005); the bearing Ford used is 1.250 (S6011) | 1.250 in |
| Caliper mounting bolts | Not given | 110–120 and 60–70 ft-lb in the 1968 manual (S6002); 100–140 and 55–75 in the 1969 (S6001) | The 1969 figures |
| Brake lining size | Not given | Inner 4.95 x 2.07 and outer 6.815 x 2.20 in on the 1969 sheet (S6005); 4.90 x 1.84 and 6.82 x 1.80 in the 1970 manual (S6003). The larger is wider than the 1.97 in the rotor offers. | The 1970 figures |

### Specifications

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `faxle.track` | Front track (59.0 on the racing papers, S6006) | 58.5 in | B | S6010 |
| `faxle.kingpin_angle` | Steering axis inclination, leaning in toward the top; fixed | 6.75 deg | A | S6005 |
| `faxle.caster` | Caster, preferred; limits −3/4 to +1-1/4 (1968 manual), −1/4 to +3/4 (1969 sheet) | 0.25 deg | A | S6002 S6005 |
| `faxle.camber` | Camber, preferred; limits +1/4 to +1-3/4 | 1.0 deg | A | S6002 S6005 |
| `faxle.toe_in` | Toe-in, preferred; limits 1/16 to 5/16 (1968 manual), 1/8 to 1/4 (1969 sheet) | 0.1875 in | A | S6002 S6005 |
| `faxle.side_difference` | Most difference in caster or camber from side to side; 1/4 is better | 0.5 deg | B | S6002 |
| `faxle.toe_out_turn` | Outside wheel's angle with the inside wheel at 20 (18-3/4 in the 1968 manual) | 18.67 deg | A | S6005 S6002 |
| `faxle.rotor_diameter` | Rotor outside diameter | 11.29 in | A | S6001 S6003 |
| `faxle.rotor_inner_diameter` | Braking surface, inside diameter | 7.355 in | A | S6001 S6003 |
| `faxle.rotor_thickness` | Rotor thickness, new | 0.935 in | A | S6001 S6003 |
| `faxle.rotor_runout` | Rotor runout, most, 1 in from the edge | 0.003 in | A | S6001 |
| `faxle.rotor_parallelism` | Thickness variation, most | 0.0007 in | A | S6001 |
| `faxle.caliper_bore` | Caliper bore | 2.381 in | A | S6001 S6003 |
| `faxle.lining_limit` | Replace the shoes when shoe and lining together are this thick (about 0.030 in of lining) | 0.230 in | A | S6001 |
| `faxle.lining_taper` | Most taper along a lining | 0.125 in | A | S6001 |
| `faxle.lining_outer_length` | Outer lining length | 6.82 in | B | S6003 S6005 |
| `faxle.lining_outer_height` | Outer lining height | 1.80 in | B | S6003 |
| `faxle.lining_outer_thickness` | Outer lining thickness | 0.333 in | B | S6003 |
| `faxle.lining_inner_length` | Inner lining length | 4.90 in | B | S6003 S6004 |
| `faxle.lining_inner_height` | Inner lining height | 1.84 in | B | S6003 S6002 |
| `faxle.lining_inner_thickness` | Inner lining thickness | 0.362 in | A | S6003 S6002 S6005 |
| `faxle.bearing_outer_bore` | Outer wheel bearing bore | 0.750 in | A | S6005 S6011 |
| `faxle.bearing_outer_od` | Outer wheel bearing cup outside diameter | 1.781 in | C | S6011 |
| `faxle.bearing_inner_bore` | Inner wheel bearing bore | 1.250 in | C | S6011 |
| `faxle.bearing_inner_od` | Inner wheel bearing cup outside diameter | 2.328 in | C | S6011 |
| `faxle.bearing_inner_width` | Inner wheel bearing assembled width | 0.625 in | C | S6011 |
| `faxle.upper_ball_joint_play` | Upper ball joint, most side play at the tire | 0.250 in | B | S6002 |
| `faxle.spring_height` | Coil spring height at ride height (Boss 302; assumed the same here) | 10.03 in | C | S6005 |
| `faxle.spring_inner_diameter` | Coil spring inside diameter (the same) | 3.87 in | C | S6005 |
| `faxle.sway_bar_diameter` | Sway bar diameter (Ford's Boss 302 figure; that a GT's heavy-duty bar is the same one is assumed) | 0.85 in | C | S6005 S6010 |
| `faxle.strut_diameter` | Strut rod diameter | 0.75 in | C | S6013 |
| `faxle.upper_arm_spread` | Upper arm: gap between its two bushing flanges, held by a spacer while the bushings are tightened | 6.9375 in | B | S6002 |
| `steering.wheel_turn` | Steering wheel, straight ahead to either stop (3.74 turns in all) | 673 deg | A | S6005 S6002 |
| `steering.pitman_turn` | Pitman arm, straight ahead to either stop: the above divided by 16 | 42.1 deg | A | S6005 |
| `steering.turning_circle` | Turning circle, curb to curb | 37.6 ft | A | S6005 S6008 |
| `steering.turning_wall` | Turning circle, wall to wall | 39.43 ft | A | S6005 |
| `steering.gear_lube` | Steering gear lubricant, plus or minus 0.05 | 0.55 lb | A | S6005 S6002 |
| `steering.valve_setting` | Center of the valve sleeve's lube plug to the center of the left tie rod's inner stud | 4.875 in | B | S6002 |
| `steering.spool_travel` | Control valve spool, from center to either end | 0.060 in | B | S6002 |
| `steering.mesh_clearance` | Sector adjusting screw, end clearance in its slot, most | 0.002 in | B | S6002 |

Other published facts:

| Item | Value | Conf | Src |
| --- | --- | --- | --- |
| Steering ratio, power | 16 to 1 in the gear (the 1968 manual prints 16 and 16.1), 20.32 to 1 overall, 3.74 turns | A | S6005 S6002 |
| Steering ratio, manual | 19.9 to 1 in the gear, 25.3 to 1 overall, 4.64 turns. The Boss 302's quick manual steering is the power car's gear. | A | S6005 S6004 |
| Steering gear | Ford recirculating ball. Tags SMB-K (power), SMB-D (manual), SMB-F (quick manual). 58 to 62 balls. | B | S6002 |
| Gear adjustment, in-lb to turn the input shaft | Power: worm bearing 3–4, total over center 8–9. Manual: 4–5 and 9–10. Over center must add at least 2. | B | S6002 |
| Power steering pressure | 750–900 psi at 1,000 rpm | B | S6002 |
| Power steering fluid | Ford M2C33-F (automatic transmission fluid, C1AZ-19582-A) | A | S6005 S6002 |
| Effort at the rim, engine idling | Even both ways, 12 lb at most | B | S6002 |
| Rotor | Cast iron, vented, 40 fins, cast in one with the hub; finish 15–80 microinches | A | S6001 |
| Caliper | Nodular iron, one chrome-plated piston. Left and right do not interchange. Bleeder to the rear. | A | S6001 S6005 |
| Linings | Bonded. Outer shoe longer than the inner. Change all four together. | A | S6001 S6003 |
| Wheel studs | Five, 1/2 in | A | S6005 |
| Spindle thread | 3/4-16 | A | S6005 |
| Wheel bearings | Outer LM11949 and cup LM11910 (A2); inner LM67048 and cup LM67010 (A6) | C | S6011 |
| Springs | SAE 5160 steel. Rate 350 lb/in on the Boss 302; the 351 GT's not found | B | S6005 |
| Shock absorbers | Gabriel | B | S6005 |
| Upper arm | Its pivot shaft is tilted front to rear to resist nose-dive | A | S6005 |
| Lower ball joint | Never serviced apart from the arm. Replace if loose. | B | S6002 |
| Alignment | Springs held at ride height by spacers T65P-3000 for caster and camber (the front one's pin in the third hole, 2-1/2 in), not for toe. Engine idling while toe is set, so the valve sits centered. | B | S6002 |

### Layout the model is built on

**Datum: the middle of the line joining the two front wheel mounting faces**, at ride height, brakes off, steering straight ahead. +X is the car's left, −Y the front, +Z up. In the car the model sits at X 0, Y 0, Z +13.0, so the ground is at Z −13. Every position below is the **left** side; mirror X for the right. The steering box, Pitman arm, control valve and cylinder are on the left only; the idler arm only on the right.

**Few of these are published.** The anchors are the track and wheel (from the rear axle section), Ford's 6-3/4° steering axis, the frame chart's lower pivots, an owner's measurements of the ball joints and pivots, the spring's 10.03 in, and Ford's 4-7/8 in from valve to tie rod. The rest was chosen to agree with them and checked by working the linkage: it gives 20.3 to 1 overall and 18.7° outside for 20° inside, Ford's own figures within a twentieth of a degree.

**Two agreed meeting points.** The body section's shock tower wall (`inside.tower`) stands at X 14.75, where the upper arm's shaft bolts on. The steering shaft's lower end is at X 12.3, Y 14.5, Z 17.4 in the car's frame (`cabin.layout.column_flange`), inboard of the frame rail with the steering box.

Wheel, hub and brake:

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `faxle.layout.wheel_face_x` | Wheel mounting face (the hub flange's outer face), half of `raxle.layout.wheel_faces` | 29.875 in | U | — |
| `faxle.layout.rim_center_x` | Center line of rim and tire | 29.25 in | B | S6010 |
| `faxle.layout.rim_clear_radius` | Clear radius inside the rim, inboard of X 29.3: draw the drop center outboard of that so the caliper passes | 6.6 in | U | — |
| `faxle.layout.hub_flange_diameter` | Hub flange and the hat behind it (scaled off a photo) | 6.4 in | C | S6006 |
| `faxle.layout.hub_flange_thickness` | Hub flange thickness | 0.45 in | U | — |
| `faxle.layout.hub_barrel_od` | Hub barrel outboard of the flange; the wheel's center hole goes over it | 2.60 in | U | — |
| `faxle.layout.hub_outer_x` | Outer end of the hub barrel | 30.55 in | U | — |
| `faxle.layout.hub_inner_x` | Inner end of the hub barrel, where the grease seal sits | 26.60 in | U | — |
| `faxle.layout.hub_inner_od` | Hub barrel outside diameter at its inner end | 3.10 in | U | — |
| `faxle.layout.stud_length` | Wheel stud showing outboard of the flange; its tip is inside the capped lug nut | 1.00 in | U | — |
| `faxle.layout.rotor_outer_x` | Rotor's outboard face: the hat is 2.05 in deep (scaled off a photo) | 27.82 in | C | S6006 |
| `faxle.layout.rotor_inner_x` | Rotor's inboard face | 26.885 in | C | S6006 S6001 |
| `faxle.layout.rotor_slot` | Width of the cooling slot between the rotor's two faces | 0.35 in | U | — |
| `faxle.layout.outer_bearing_x` | Outer wheel bearing, center | 30.15 in | U | — |
| `faxle.layout.outer_bearing_width` | Outer wheel bearing assembled width | 0.655 in | U | — |
| `faxle.layout.inner_bearing_x` | Inner wheel bearing, center | 27.15 in | U | — |
| `faxle.layout.seal_od` | Grease seal outside diameter; 0.24 in wide, its inner end flush with the hub | 2.45 in | U | — |
| `faxle.layout.spindle_shoulder_x` | Shoulder the inner bearing seats against | 26.80 in | U | — |
| `faxle.layout.spindle_tip_x` | Outer end of the spindle | 31.10 in | U | — |
| `faxle.layout.spindle_nut_x` | Inner face of the adjusting nut; the washer is inboard of it | 30.60 in | U | — |
| `faxle.layout.spindle_nut_hex` | Adjusting nut, across the flats; 0.40 in thick | 1.12 in | U | — |
| `faxle.layout.grease_cap_diameter` | Grease cap | 2.10 in | C | S6006 |
| `faxle.layout.grease_cap_x` | Outer end of the grease cap. It just fits inside the GT cap. The photo suggests half an inch more; then the front GT caps must be deeper. | 31.28 in | U | — |
| `faxle.layout.shield_x` | Splash shield, outer face | 26.20 in | C | S6006 |
| `faxle.layout.shield_diameter` | Splash shield | 11.6 in | U | — |
| `faxle.layout.shield_bolt_radius` | Shield bolts from the wheel's center, at 90, 210 and 330 degrees | 1.95 in | U | — |
| `faxle.layout.caliper_angle` | Caliper's middle above horizontal, to the rear of the wheel center; it covers from 11 below horizontal to 81 above | 35 deg | C | S6006 S6001 |
| `faxle.layout.caliper_radius` | Piston axis from the wheel's center: the middle of the braking surface | 4.66 in | U | — |
| `faxle.layout.piston_y` | Piston axis, Y | 3.82 in | U | — |
| `faxle.layout.piston_z` | Piston axis, Z | 2.67 in | U | — |
| `faxle.layout.piston_length` | Piston length | 1.45 in | U | — |
| `faxle.layout.caliper_inner_x` | Caliper, inboard end of the piston bore | 24.40 in | U | — |
| `faxle.layout.caliper_outer_x` | Caliper, outboard end of the fingers | 29.15 in | U | — |
| `faxle.layout.caliper_bridge_radius` | Caliper, top of the bridge from the wheel's center | 6.35 in | U | — |
| `faxle.layout.caliper_length` | Caliper, end to end along the rotor's edge | 6.6 in | U | — |
| `faxle.layout.pad_plate` | Brake shoe steel backing: the limit above less the last of the lining | 0.200 in | C | S6001 |
| `faxle.layout.anchor_plate_x` | Anchor plate, center of its thickness | 26.35 in | U | — |
| `faxle.layout.anchor_plate_thickness` | Anchor plate thickness | 0.50 in | U | — |
| `faxle.layout.pin_upper_y` | Upper locating pin, Y; it lies along X from 24.6 to 26.9 | 2.31 in | U | — |
| `faxle.layout.pin_upper_z` | Upper locating pin, Z | 5.77 in | U | — |
| `faxle.layout.pin_lower_y` | Lower locating pin, Y | 6.21 in | U | — |
| `faxle.layout.pin_lower_z` | Lower locating pin, Z | 0.20 in | U | — |
| `faxle.layout.upper_bolt_x` | Upper caliper bolt: lies fore and aft, head to the front | 25.40 in | U | — |
| `faxle.layout.upper_bolt_z` | Upper caliper bolt, Z (off a drawing) | 3.8 in | C | S6001 |
| `faxle.layout.lower_bolt_y` | Lower caliper bolt: lies across the car, head inboard, level with the wheel's center (off a drawing) | 2.8 in | C | S6001 |
| `faxle.layout.hose_length` | Front brake hose | 14 in | U | — |
| `faxle.layout.hose_block_x` | Hose's inboard block, on the apron behind the tower | 17.6 in | U | — |
| `faxle.layout.hose_block_y` | Hose's inboard block, Y | 8.2 in | U | — |
| `faxle.layout.hose_block_z` | Hose's inboard block, Z; here the chassis section's tube ends | 4.0 in | U | — |

Suspension:

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `faxle.layout.lower_ball_x` | Lower ball joint center, X | 24.60 in | C | S6007 |
| `faxle.layout.lower_ball_z` | Lower ball joint center, Z (Y is 0) | -4.60 in | U | — |
| `faxle.layout.upper_ball_x` | Upper ball joint center, X: on the steering axis above the lower one | 23.42 in | U | — |
| `faxle.layout.upper_ball_y` | Upper ball joint center, Y (a quarter degree of caster) | 0.044 in | U | — |
| `faxle.layout.upper_ball_z` | Upper ball joint center, Z | 5.39 in | U | — |
| `faxle.layout.ball_spacing` | Ball joint to ball joint, center to center | 10.06 in | C | S6012 |
| `faxle.layout.kingpin_x` | Where the steering axis crosses the height of the wheel's center, X | 24.06 in | U | — |
| `faxle.layout.lower_pivot_x` | Lower arm pivot bolt, X: half of 19-1/8 | 9.5625 in | B | S6007 |
| `faxle.layout.lower_pivot_z` | Lower arm pivot bolt, Z; it lies fore and aft through Y 0, nut to the rear | -3.50 in | U | — |
| `faxle.layout.lower_arm_length` | Lower arm, pivot to ball joint | 15.1 in | U | — |
| `faxle.layout.lower_arm_width` | Lower arm, fore and aft, at its widest near the pivot; 2.6 at the ball joint | 4.0 in | U | — |
| `faxle.layout.lower_arm_depth` | Lower arm, height of the pressed channel | 1.3 in | U | — |
| `faxle.layout.cam_diameter` | Camber cam on the pivot bolt; 0.25 in off center | 1.6 in | U | — |
| `faxle.layout.pivot_spacing` | Upper arm shaft above the lower pivot | 9.44 in | C | S6012 |
| `faxle.layout.upper_pivot_x` | Upper arm shaft, X | 15.31 in | U | — |
| `faxle.layout.upper_pivot_z` | Upper arm shaft, Z, at Y 0 | 5.94 in | U | — |
| `faxle.layout.upper_arm_length` | Upper arm, shaft to ball joint | 8.125 in | C | S6012 |
| `faxle.layout.upper_shaft_tilt` | Upper arm shaft, rear end lower (that it tilts is Ford's; the amount is a guess) | 4 deg | U | — |
| `faxle.layout.upper_shaft_length` | Upper arm shaft, end to end over the bushings | 9.0 in | U | — |
| `faxle.layout.shaft_bolt_spacing` | Upper arm shaft's two bolts, center to center, fore and aft; they run inboard through the tower wall, nuts in the engine bay | 4.6 in | U | — |
| `faxle.layout.tower_wall_x` | Tower's inner wall, outer side, where the shaft bolts on | 14.75 in | U | — |
| `faxle.layout.spring_seat_x` | Spring seat's pivot on the upper arm, X; it lies fore and aft | 19.70 in | U | — |
| `faxle.layout.spring_seat_z` | Spring seat's pivot, Z | 6.52 in | U | — |
| `faxle.layout.spring_seat_bolt_spacing` | Spring seat's two bolts, center to center, fore and aft | 3.8 in | U | — |
| `faxle.layout.spring_bottom_x` | Coil spring's lower end, center, X | 19.9 in | U | — |
| `faxle.layout.spring_bottom_z` | Coil spring's lower end, Z | 7.10 in | U | — |
| `faxle.layout.spring_top_x` | Coil spring's upper end, center, X | 20.2 in | U | — |
| `faxle.layout.spring_top_z` | Coil spring's upper end, Z; the insulator is above it | 17.13 in | U | — |
| `faxle.layout.spring_wire` | Coil spring wire, worked out from the rate | 0.61 in | U | — |
| `faxle.layout.insulator_thickness` | Spring's upper insulator | 0.35 in | U | — |
| `faxle.layout.tower_cap_z` | Top of the shock tower (the body section's) | 19.0 in | U | — |
| `faxle.layout.shock_lower_z` | Shock's lower cross plate, on the spring seat | 6.90 in | U | — |
| `faxle.layout.shock_stud_spacing` | Shock's two lower studs, center to center, side to side: one each side of the seat's pivot | 2.2 in | U | — |
| `faxle.layout.shock_crown_z` | Shock bracket's crown, where the shock's top stud passes through | 20.1 in | U | — |
| `faxle.layout.shock_top_z` | Tip of the shock's top stud; the hood is at about 22 | 21.1 in | U | — |
| `faxle.layout.shock_diameter` | Shock's upper tube; the lower is 0.25 in smaller | 2.2 in | U | — |
| `faxle.layout.bracket_bolt_radius` | Shock bracket's three studs, from the bracket's center (one outboard, two inboard) | 2.7 in | U | — |
| `faxle.layout.bumper_x` | Jounce bumper, X, above the outer half of the upper arm | 23.3 in | U | — |
| `faxle.layout.bumper_z` | Jounce bumper's underside, Z; it is 1.4 in tall | 8.0 in | U | — |
| `faxle.layout.strut_front_x` | Strut rod, front bushing, X | 16.4 in | U | — |
| `faxle.layout.strut_front_y` | Strut rod, front bushing, Y | -16.0 in | U | — |
| `faxle.layout.strut_front_z` | Strut rod, front bushing, Z | -3.6 in | U | — |
| `faxle.layout.strut_bolt_front_x` | Strut rod's forward bolt on the lower arm, X | 21.4 in | U | — |
| `faxle.layout.strut_bolt_front_y` | The same, Y | -2.2 in | U | — |
| `faxle.layout.strut_bolt_rear_x` | Strut rod's rear bolt on the lower arm, X | 22.1 in | U | — |
| `faxle.layout.strut_bolt_rear_y` | The same, Y | -0.3 in | U | — |
| `faxle.layout.strut_bolt_z` | Strut rod's flat end, on top of the lower arm, Z | -3.6 in | U | — |
| `faxle.layout.strut_bushing_diameter` | Strut rod bushings, each side of the body bracket; 1.0 in thick | 2.1 in | U | — |
| `faxle.layout.bar_y` | Sway bar's straight run across the car, Y | -12.5 in | U | — |
| `faxle.layout.bar_z` | Sway bar's straight run, Z | -0.9 in | U | — |
| `faxle.layout.bar_bracket_x` | Sway bar brackets, under the rails, X | 14.5 in | U | — |
| `faxle.layout.bar_bend_x` | Where the bar bends to the rear, X | 17.5 in | U | — |
| `faxle.layout.bar_eye_x` | Sway bar eye and link, X | 19.2 in | U | — |
| `faxle.layout.bar_eye_y` | Sway bar eye and link, Y | -1.9 in | U | — |
| `faxle.layout.bar_eye_z` | Sway bar eye, Z | -0.9 in | U | — |
| `faxle.layout.link_length` | Sway bar link bolt, under its head | 4.5 in | U | — |

Steering:

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `steering.pitman_arm_length` | Pitman arm, sector shaft to valve ball; the idler arm is the same | 4.65 in | U | — |
| `steering.layout.slope` | Worm and column, rising to the rear (the interior section's angle). The sector shaft is square to it, its top leaning forward by the same angle. | 22 deg | U | — |
| `steering.layout.ball_x` | Valve's ball stud, center, X | 11.0 in | U | — |
| `steering.layout.ball_y` | Valve's ball stud, Y | 8.0 in | U | — |
| `steering.layout.ball_z` | Valve's ball stud, Z | -4.42 in | U | — |
| `steering.layout.sector_y` | Sector shaft's axis where it crosses the ball's plane of swing, Y (X as the ball) | 12.31 in | U | — |
| `steering.layout.sector_z` | The same, Z | -2.68 in | U | — |
| `steering.layout.pitman_rise` | Pitman arm above the ball's plane, measured up the sector shaft | 1.3 in | U | — |
| `steering.layout.worm_x` | Worm's axis, X: 1.3 in outboard of the sector shaft | 12.3 in | U | — |
| `steering.layout.worm_y` | Worm's axis abeam of the sector shaft, Y | 10.16 in | U | — |
| `steering.layout.worm_z` | The same, Z | 2.65 in | U | — |
| `steering.layout.worm_barrel_diameter` | Gear housing's barrel round the worm, outside | 2.0 in | U | — |
| `steering.layout.worm_barrel_length` | The same, end to end, centered abeam of the sector shaft; the adjuster and locknut stand 0.5 in out of its rear end | 5.0 in | U | — |
| `steering.layout.gear_cover_y` | Sector shaft cover's outer face, on the sector shaft's axis, Y | 9.53 in | U | — |
| `steering.layout.gear_cover_z` | The same, Z | 4.23 in | U | — |
| `steering.layout.sector_shaft_diameter` | Sector shaft, through the bottom of the housing | 1.1 in | U | — |
| `steering.layout.worm_lead` | Ball nut's travel for one turn of the steering wheel | 0.295 in | U | — |
| `steering.layout.nut_travel` | Ball nut, center to either stop | 0.55 in | U | — |
| `steering.layout.sector_radius` | Sector gear's pitch radius | 0.75 in | U | — |
| `steering.layout.input_tip_y` | Tip of the input shaft, Y | 13.9 in | U | — |
| `steering.layout.input_tip_z` | Tip of the input shaft, Z | 4.16 in | U | — |
| `steering.layout.coupling_y` | Flexible coupling, center, Y | 14.0 in | U | — |
| `steering.layout.coupling_z` | Flexible coupling, center, Z | 4.20 in | U | — |
| `steering.layout.coupling_diameter` | Flexible coupling, over the disc | 3.0 in | U | — |
| `steering.layout.column_y` | Lower end of the steering shaft, Y | 14.5 in | U | — |
| `steering.layout.column_z` | Lower end of the steering shaft, Z | 4.40 in | U | — |
| `steering.layout.gear_face_x` | Gear's mounting feet, against the inner face of the left rail | 13.3 in | U | — |
| `steering.layout.gear_bolt_1_y` | Gear bolt 1 (front, upper), Y | 8.35 in | U | — |
| `steering.layout.gear_bolt_1_z` | The same, Z | 2.76 in | U | — |
| `steering.layout.gear_bolt_2_y` | Gear bolt 2 (rear, upper), Y | 11.65 in | U | — |
| `steering.layout.gear_bolt_2_z` | The same, Z | 2.56 in | U | — |
| `steering.layout.gear_bolt_3_y` | Gear bolt 3 (lower), Y | 10.65 in | U | — |
| `steering.layout.gear_bolt_3_z` | The same, Z | 0.16 in | U | — |
| `steering.layout.idler_x` | Idler arm's pivot, on the right, outboard of the right head pipe: Y and Z as the sector shaft's, its axis parallel | -12.0 in | U | — |
| `steering.layout.link_y` | Center link's axis, Y | 8.0 in | U | — |
| `steering.layout.link_z` | Center link's axis, Z | -4.42 in | U | — |
| `steering.layout.link_diameter` | Center link, bar diameter | 0.95 in | U | — |
| `steering.layout.tie_inner_x` | Tie rod's inner ball, each way from center: the valve's ball less Ford's 4-7/8 in | 6.1 in | C | S6002 |
| `steering.layout.tie_inner_y` | Tie rod's inner ball, Y, ahead of the link | 6.3 in | U | — |
| `steering.layout.tie_inner_z` | Tie rod's inner ball, Z | -4.15 in | U | — |
| `steering.layout.stud_x` | Tie rod's outer ball, each way from center | 23.65 in | U | — |
| `steering.layout.stud_y` | Tie rod's outer ball, Y | 5.9 in | U | — |
| `steering.layout.stud_z` | Tie rod's outer ball, Z; the spindle's arm is above it | -2.2 in | U | — |
| `steering.layout.sleeve_diameter` | Tie rod sleeve; 5.5 in long | 1.0 in | U | — |
| `steering.layout.valve_inner_x` | Valve sleeve's right end, on the center link | 8.7 in | U | — |
| `steering.layout.valve_joint_x` | Where sleeve and valve housing meet | 12.3 in | U | — |
| `steering.layout.valve_cap_x` | Where valve housing and spring cap meet | 15.0 in | U | — |
| `steering.layout.valve_outer_x` | Spring cap's outer end | 16.5 in | U | — |
| `steering.layout.valve_sleeve_diameter` | Valve sleeve | 1.6 in | U | — |
| `steering.layout.valve_housing_diameter` | Valve housing, across the body | 2.2 in | U | — |
| `steering.layout.cylinder_stud_x` | Assist cylinder's ball on the center link, X | -2.5 in | U | — |
| `steering.layout.cylinder_stud_y` | Assist cylinder's ball, Y, behind the link | 8.55 in | U | — |
| `steering.layout.cylinder_stud_z` | Assist cylinder's ball, Z | -5.85 in | U | — |
| `steering.layout.rod_end_x` | Assist cylinder's rod, at its bracket on the left rail, X | 15.8 in | U | — |
| `steering.layout.rod_end_y` | The same, Y | 11.3 in | U | — |
| `steering.layout.rod_end_z` | The same, Z | -5.1 in | U | — |
| `steering.layout.cylinder_diameter` | Assist cylinder's body | 1.75 in | U | — |
| `steering.layout.cylinder_body_length` | Ball to the end the rod comes out of | 11.3 in | U | — |
| `steering.layout.rod_diameter` | Assist cylinder's rod | 0.62 in | U | — |
| `steering.layout.cylinder_stroke` | Stroke the linkage needs, lock to lock | 6.2 in | U | — |
| `steering.layout.hose_lower` | Cylinder hose from valve port C to the cylinder's lower port | 9.4375 in | B | S6002 |
| `steering.layout.hose_upper` | Cylinder hose from valve port A to the cylinder's upper port | 9.625 in | B | S6002 |
| `steering.layout.hose_diameter` | Pump hoses, outside; the cylinder hoses are 0.5 in | 0.62 in | U | — |

Where it meets the rest of the car, in the car's own frame (X, Y, Z), left side:

| Point | X | Y | Z |
| --- | --- | --- | --- |
| Front wheel centers | ±29.25 | 0 | 13.0 |
| Lower arm's pivot bolt, in the crossmember | ±9.56 | 0 | 9.5 |
| Upper arm shaft, on the tower's inner wall | ±15.3 | 0 | 18.9 |
| Spring's seat inside the tower's top | ±20.2 | 0 | 30.5 |
| Shock bracket's crown | ±20.2 | 0 | 33.1 |
| Strut rod's bracket, below the rail | ±16.4 | −16.0 | 9.4 |
| Sway bar's brackets, below the rail | ±14.5 | −12.5 | 12.1 |
| Brake hose's block, on the apron | ±17.6 | 8.2 | 17.0 |
| Steering gear's feet, on the left rail | 13.3 | 10.2 | 14.8 |
| Idler bracket, on the right rail | −13.3 | 12.0 | 13.3 |
| Cylinder's rod bracket, under the left rail | 15.8 | 11.3 | 7.9 |
| Steering shaft's lower end | 12.3 | 14.5 | 17.4 |
| Pump's rear, where the two hoses end (accessories section) | 11.6 | −9.4 | 19 |

Clearances to watch: the center link and the right inner tie rod pass under the starter, and the assist cylinder under the oil pan and just ahead of the bellhousing; the idler arm and its bracket sit outboard of the right head pipe, and the Pitman arm swings under the left one; the left tie rod passes a third of an inch ahead of the control valve (Ford warns about this one: the clamps on that sleeve must face forward); the steering box's barrel all but touches the rail.

How it looks, part by part:

| Part | Looks and place |
| --- | --- |
| Wheel | The same styled steel wheel, tire and GT cap as the rear; see the rear axle section. |
| Hub and rotor | One gray casting. From outside: the bright grease cap, a flat round flange with five studs (one at the top), then a deep hat stepping back 2 in to the braking disc, which is two plates joined by 40 straight fins. The wheel hides everything but the disc's edge and the caliper behind the spokes. |
| Hub bearings, from the outside in | Grease cap, cotter pin, stamped slotted nut lock, adjusting nut, flat washer with a tongue, outer bearing, outer cup, (hub), inner cup, inner bearing, grease seal. The nut lock is a thin steel cap over the hex, not a castle nut. |
| Spindle | One forging: the axle stub, an upright with a ball joint eye at the top and bottom, and a steering arm sweeping back and slightly down to the tie rod. |
| Splash shield | A dished black steel disc just inboard of the rotor, cut away at the upper rear for the caliper, three bolts round the stub with a gasket behind. |
| Caliper | Rough gray casting at the **upper rear** of the rotor, hose and bleeder on its inboard side. One big round piston housing inboard, two fingers reaching over the top to press the outer shoe. The anchor plate is a separate ribbed casting inboard of the rotor; two bolts fix it to the spindle. The caliper floats on two headed pins through rubber sleeves in the anchor plate, and a thin flat one-piece stabilizer spring is bolted across the plate by two small bolts. |
| Brake shoes | The inner is short, with an ear at each end resting on the anchor plate under a small spring clip. The outer is longer, hung on the caliper's fingers by two pins and two hairpin clips. |
| Brake hose | Black rubber from a block on the apron behind the tower, down and out in a slack loop to the inboard side of the caliper, where a hollow bolt and two copper washers hold it. |
| Lower arm | A long black pressed channel, wide at the inner pivot and tapering to the ball joint, which is riveted up into its outer end with its stud pointing up. |
| Upper arm | A short A-shaped black pressing. The two legs end in steel bushings screwed onto a cross shaft; the shaft's two bolts go inboard through the tower wall. The ball joint is riveted under the outer end, stud down. |
| Spring seat | A round dished plate on a rubber-bushed pivot across the top of the upper arm, so the plate stays level as the arm swings. |
| Spring and shock | The spring stands between the seat and the top of the tower, almost upright, leaning in slightly at the bottom. The shock runs up its middle: a plate with two studs through the spring seat below, one stud through a three-legged dome bracket on top of the tower. |
| Spring cover | A pressed plate closing most of the tower's open wheel side, with the rubber jounce bumper hung from its lower edge. |
| Strut rod | A straight bare steel bar. The rear end is flattened and bolted on top of the lower arm; the front is threaded and passes through a bracket below the rail, between two rubber bushings like doorknobs. |
| Sway bar | Round black bar across the car ahead of the engine, below the rails, turning back each side to a flat eye above the lower arm. The link is a long bolt with its head up: washer, bushing, **bar eye**, bushing, washer, tube spacer, washer, bushing, **lower arm**, bushing, washer, nut. |
| Steering gear | Gray iron box on the inside of the left rail, behind the shock tower, low beside the back of the engine. A fat barrel slopes down to the front in line with the column, with the round adjuster and big locknut where the shaft comes out; a flat three-bolt lid faces up and forward with a screw and locknut in the middle; the sector shaft comes out of the bottom. |
| Pitman arm | Short forged arm from the bottom of the box, pointing **forward**, with a plain tapered eye (on power steering the stud belongs to the valve). |
| Center link | Straight bar across the car behind the axle, under the oil pan's shallow rear end and the starter. Left end threaded into the valve sleeve; the right end sits on the idler arm, which hangs from its bracket below the link, its stud pointing down through the arm's eye. Tie rods bolt to its front side, the cylinder to its rear. |
| Control valve | A casting the size of a fist on the left end of the link: slender sleeve on the right with the ball stud pointing up out of a slot, squarish housing with four hose ports, domed cap with two screws on the far left. The two cylinder ports are on the same side as the stud. |
| Assist cylinder | A black tube like a thick shock absorber, lying across the car behind the center link. Its right end has a ball stud through the link; a hex block with two ports is near its left end, where the rod comes out and passes through a bracket under the left rail between rubber cushions. |
| Tie rods | Inner joint, threaded sleeve with a clamp at each end, outer joint. The outer stud points up through the spindle's arm. |
| Hoses | Two short ones from the valve to the cylinder, side by side, running right and back. Two long ones rise from the valve inboard of the left rail, clipped once to it, then run forward under the engine mount's bracket and up to the back of the pump: the pressure hose (paint stripe, crimped ends) and the fatter return hose (clamped to the reservoir). |

What moves, for the simulator. `w` is the steering wheel's angle, left positive; the Pitman arm's angle `p` is `w` ÷ 16.

| Moves | Turns about or slides along | How |
| --- | --- | --- |
| `steering.flex_coupling`, `steering.gear.worm` | The worm's axis: through X 12.3, Y 10.16, Z 2.65, direction (0, 0.927, 0.375) | With the wheel. The worm has a right-hand thread. |
| `steering.gear.ball_nut`, `steering.gear.ball_guide`, `steering.gear.ball_guide_clamp`, `steering.gear.balls` | Along the worm's axis | 0.295 in **forward** per turn to the left |
| `steering.gear.sector_shaft`, `steering.pitman_arm` | The sector shaft's axis: through X 11.0, Y 12.31, Z −2.68, direction (0, −0.375, 0.927) | By `p`; on a left turn the arm's front end goes to the car's **right**. Mesh: 16 degrees of wheel to one of arm. |
| `steering.idler.arm` | The same axis, moved to X −12.0 | Exactly as the Pitman arm |
| `steering.center_link`, `steering.control_valve` | Straight, staying parallel to itself | X −4.65 sin `p`; Y +4.31 (1 − cos `p`); Z +1.74 (1 − cos `p`) |
| `steering.tie_rod_{lh,rh}` | Inner ball moves with the link, outer ball with the spindle | Each stays one length: 17.6 in between balls |
| `steering.control_valve.ball_stud` and `stud_nut`; `steering.idler.link_nut` | The sector shaft's axis; the idler's | With their arm: a stud is held in the arm's taper and the socket turns on its ball |
| Tie rods' and cylinder's stud nuts | — | The tie rods' inner nuts and the cylinder's stud nut go with the link; the tie rods' outer nuts with the spindle |
| `faxle.{lh,rh}.spindle`, with the hub and rotor, bearings, caliper and shoes, splash shield and wheel | The steering axis: lower ball joint to upper ball joint | See the next table |
| `faxle.{lh,rh}.wheel`, `faxle.{lh,rh}.hub_rotor` with its bearings, nut, washer and cap | The wheel's own axis | Road speed |
| `steering.assist_cylinder.body` with the ball and seals | Its ball moves with the link; it swings about the rod's end | Length, ball to rod end: 18.5 in straight ahead, 21.5 at full left, 15.3 at full right |
| `steering.assist_cylinder.rod` | Swings about its end at the bracket | Does not slide: the body moves over it |
| `steering.control_valve.spool`, `steering.control_valve.spool_bolt`, `steering.control_valve.ball_stud`, `steering.control_valve.ball_socket` | Along the center link's axis, inside the valve | Up to 0.060 in, only while the driver is pulling on the wheel: toward the car's right on a left turn. Draw it exaggerated. |
| `faxle.{lh,rh}.caliper.piston` | Along X, toward the rotor | Brake on: out until the inner shoe meets the rotor, 0.01 in or less |
| `faxle.{lh,rh}.pad_inner` | Along X | With the piston, outward |
| `faxle.{lh,rh}.caliper.housing`, `faxle.{lh,rh}.pad_outer` | Along X, on the two locating pins | The same amount inboard, until the outer shoe meets the rotor. The anchor plate stays still. |

Road wheel angles against the Pitman arm, from working the linkage above. A right turn is the mirror image.

| `p`, left turn | Steering wheel, turns | Left (inner) wheel | Right (outer) wheel | Center link moves right |
| --- | --- | --- | --- | --- |
| 0° | 0 | 0° | 0° | 0 |
| 10° | 0.44 | 7.9° | 7.8° | 0.81 in |
| 20° | 0.89 | 16.0° | 15.4° | 1.59 in |
| 30° | 1.33 | 24.5° | 22.5° | 2.33 in |
| 40° | 1.78 | 33.7° | 28.9° | 2.99 in |
| 42° | 1.87 | 35.8° | 30.1° | 3.12 in |

Where the fluid goes (S6002):

| Steering | Pressure goes to | Returns from | Result |
| --- | --- | --- | --- |
| Straight ahead | Both sides alike; the valve is open in the middle and the flow circles back to the pump | Both sides | No push |
| Left | The cylinder's **right** (ball) end | Its left (rod) end | The cylinder grows longer and pushes the center link to the car's right |
| Right | The cylinder's left (rod) end | Its right (ball) end | The cylinder shortens and pulls the link to the left |
| Engine stopped | Nothing; a check valve in the housing lets fluid pass from return to pressure side | | Steers by hand, heavily |

### Part tree

```parttree
faxle | Front suspension and brakes | - | asset:mustang_front_end
  faxle.sway_bar | Front sway bar | paint_satin_black
  faxle.sway_bar_bushing_{lh,rh} | {Left,Right} sway bar bushing | rubber_black
  faxle.sway_bar_bracket_{lh,rh} | {Left,Right} sway bar bracket | steel_stamped
  faxle.{lh,rh} | {Left,Right} front wheel end | -
    faxle.{lh,rh}.wheel | {Left,Right} front wheel, tire and GT cap | chrome
    faxle.{lh,rh}.grease_cap | Grease cap | zinc_plated
    faxle.{lh,rh}.spindle_cotter | Spindle cotter pin | steel_machined
    faxle.{lh,rh}.nut_lock | Adjusting nut lock | steel_stamped
    faxle.{lh,rh}.spindle_washer | Outer bearing washer | steel_machined
    faxle.{lh,rh}.outer_bearing | Outer wheel bearing | steel_machined
    faxle.{lh,rh}.outer_cup | Outer wheel bearing cup | steel_machined
    faxle.{lh,rh}.hub_rotor | {Left,Right} hub, rotor and wheel studs | cast_iron_machined
    faxle.{lh,rh}.inner_cup | Inner wheel bearing cup | steel_machined
    faxle.{lh,rh}.inner_bearing | Inner wheel bearing | steel_machined
    faxle.{lh,rh}.grease_seal | Hub grease seal | rubber_black
    faxle.{lh,rh}.caliper | {Left,Right} brake caliper and anchor plate | -
      faxle.{lh,rh}.caliper.housing | Caliper housing | cast_iron
      faxle.{lh,rh}.caliper.piston | Caliper piston | chrome
      faxle.{lh,rh}.caliper.piston_seal | Piston seal | rubber_black
      faxle.{lh,rh}.caliper.piston_boot | Piston dust boot | rubber_black
      faxle.{lh,rh}.caliper.anchor_plate | Anchor plate | cast_iron
      faxle.{lh,rh}.caliper.stabilizer | Caliper stabilizer | zinc_plated
      faxle.{lh,rh}.caliper.insulator | Locating pin insulator | rubber_black | x2
      faxle.{lh,rh}.caliper.shoe_clip_upper | Upper inner shoe hold-down clip | zinc_plated
      faxle.{lh,rh}.caliper.shoe_clip_lower | Lower inner shoe hold-down clip | zinc_plated
      faxle.{lh,rh}.caliper.shoe_pin | Outer shoe pin | steel_machined | x2
      faxle.{lh,rh}.caliper.shoe_pin_clip | Outer shoe pin clip | steel_machined | x2
      faxle.{lh,rh}.pad_inner | Inner brake shoe | friction_lining
      faxle.{lh,rh}.pad_outer | Outer brake shoe | friction_lining
      faxle.{lh,rh}.bleeder_screw | Caliper bleeder screw | zinc_plated | threaded
    faxle.{lh,rh}.brake_hose | {Left,Right} front brake hose | rubber_black | hose
    faxle.{lh,rh}.brake_hose_washer | Brake hose copper washer | copper | x2
    faxle.{lh,rh}.splash_shield | {Left,Right} splash shield | paint_satin_black
    faxle.{lh,rh}.shield_gasket | Splash shield gasket | gasket_paper | gasket
    faxle.{lh,rh}.spindle | {Left,Right} spindle and steering arm | cast_iron
    faxle.{lh,rh}.upper_arm | {Left,Right} upper control arm | -
      faxle.{lh,rh}.upper_arm.arm | Upper arm pressing | paint_chassis_black
      faxle.{lh,rh}.upper_arm.shaft | Upper arm shaft and bolts | steel_machined
      faxle.{lh,rh}.upper_arm.bushing_front | Upper arm front bushing | steel_machined | threaded
      faxle.{lh,rh}.upper_arm.bushing_rear | Upper arm rear bushing | steel_machined | threaded
      faxle.{lh,rh}.upper_arm.bushing_seal | Upper arm bushing O-ring | rubber_black | x2
      faxle.{lh,rh}.upper_ball_joint | Upper ball joint | steel_machined
      faxle.{lh,rh}.spring_seat | Coil spring seat | paint_chassis_black
    faxle.{lh,rh}.lower_arm | {Left,Right} lower control arm | -
      faxle.{lh,rh}.lower_arm.arm | Lower arm pressing | paint_chassis_black
      faxle.{lh,rh}.lower_arm.bushing | Lower arm pivot bushing | rubber_black
      faxle.{lh,rh}.lower_ball_joint | Lower ball joint | steel_machined
    faxle.{lh,rh}.camber_cam | Camber cam, rear | steel_machined
    faxle.{lh,rh}.coil_spring | {Left,Right} front coil spring | paint_satin_black
    faxle.{lh,rh}.spring_insulator | Coil spring upper insulator | rubber_black
    faxle.{lh,rh}.spring_cover | {Left,Right} spring cover and bumper plate | paint_satin_black
    faxle.{lh,rh}.jounce_bumper | Jounce bumper | rubber_black
    faxle.{lh,rh}.shock | {Left,Right} front shock absorber | paint_satin_black | unit
    faxle.{lh,rh}.shock_bracket | {Left,Right} shock absorber upper bracket | paint_satin_black
    faxle.{lh,rh}.shock_upper_bushing | Shock upper bushings and washer (set) | rubber_black
    faxle.{lh,rh}.shock_lower_bushing | Shock lower insulators and washers (set) | rubber_black
    faxle.{lh,rh}.strut | {Left,Right} strut rod | steel_machined
    faxle.{lh,rh}.strut_cotter | Strut rod cotter pin | steel_machined
    faxle.{lh,rh}.strut_bushing_front | Strut rod front bushing, washer and sleeve | rubber_black
    faxle.{lh,rh}.strut_bushing_rear | Strut rod rear bushing, washer and sleeve | rubber_black
    faxle.{lh,rh}.strut_rear_nut | Strut rod rear adjusting nut | steel_machined | threaded
    faxle.{lh,rh}.sway_link | Sway bar link bolt | zinc_plated
    faxle.{lh,rh}.sway_link_spacer | Sway bar link spacer | zinc_plated
    faxle.{lh,rh}.sway_link_bushing | Sway bar link bushing | rubber_black | x4
    faxle.{lh,rh}.sway_link_washer | Sway bar link washer | zinc_plated | x4
```

```parttree
steering | Steering gear, linkage and power assist | - | asset:mustang_front_end
  steering.gear | Steering gear | -
    steering.gear.housing | Steering gear housing | cast_iron
    steering.gear.sector_cover | Sector shaft cover | cast_iron_machined
    steering.gear.cover_gasket | Sector shaft cover gasket | gasket_paper | gasket
    steering.gear.mesh_screw | Sector shaft adjusting screw and shim | steel_machined
    steering.gear.sector_shaft | Sector shaft | steel_machined
    steering.gear.sector_bearing_{upper,lower} | Sector shaft {upper,lower} bearing | steel_machined
    steering.gear.sector_seal | Sector shaft seal | rubber_black
    steering.gear.worm | Worm and input shaft | steel_machined
    steering.gear.ball_nut | Ball nut | steel_machined
    steering.gear.balls | Recirculating balls (set) | steel_machined
    steering.gear.ball_guide | Ball return guide | steel_stamped | x2
    steering.gear.ball_guide_clamp | Ball return guide clamp | steel_stamped
    steering.gear.worm_bearing_{upper,lower} | Worm {upper,lower} bearing and cup | steel_machined
    steering.gear.worm_adjuster | Worm bearing adjuster and seal | steel_machined
    steering.gear.filler_plug | Steering gear filler plug | steel_black_oxide | threaded
  steering.flex_coupling | Flexible coupling | rubber_black
  steering.pitman_arm | Pitman arm | cast_iron
  steering.center_link | Center link | steel_machined
  steering.idler | Idler arm and bracket | -
    steering.idler.arm | Idler arm | cast_iron
    steering.idler.bracket | Idler arm bracket | cast_iron
  steering.tie_rod_{lh,rh} | {Left,Right} tie rod | -
    steering.tie_rod_{lh,rh}.inner | Tie rod inner end | steel_machined
    steering.tie_rod_{lh,rh}.sleeve | Tie rod adjusting sleeve and clamps | steel_black_oxide
    steering.tie_rod_{lh,rh}.end | Tie rod outer end | steel_machined
  steering.control_valve | Power steering control valve | -
    steering.control_valve.sleeve | Valve sleeve | steel_machined
    steering.control_valve.sleeve_clamp | Valve sleeve clamp | steel_stamped
    steering.control_valve.roll_pin | Valve sleeve roll pin | steel_machined
    steering.control_valve.lube_plug | Valve sleeve lube plug | zinc_plated | threaded
    steering.control_valve.dust_shield | Ball stud dust shield and clamp | rubber_black
    steering.control_valve.ball_stud | Ball stud | steel_machined
    steering.control_valve.stud_seat_{inner,outer} | Ball stud {inner,outer} seat | steel_machined
    steering.control_valve.ball_socket | Ball stud socket | steel_machined
    steering.control_valve.bumper | Ball stud bumper and spring | steel_machined
    steering.control_valve.travel_stop | Travel regulator stop | steel_machined
    steering.control_valve.stop_pin | Travel regulator stop pin | steel_machined
    steering.control_valve.spool_bolt | Valve spool bolt | steel_machined
    steering.control_valve.housing | Valve housing | cast_iron_machined
    steering.control_valve.spool | Valve spool | steel_machined
    steering.control_valve.spool_seal | Valve spool seal | rubber_black | x2
    steering.control_valve.spool_bushing | Valve spool seal bushing | steel_machined | x2
    steering.control_valve.adapter | Centering spring adapter | steel_machined
    steering.control_valve.centering_spring | Centering spring, seats and spacer | steel_machined
    steering.control_valve.spring_cap | Centering spring cap | steel_stamped
    steering.control_valve.reaction_valve | Reaction limiting valve, spring and plug | steel_machined
    steering.control_valve.relief_valve | Return port relief valve and hose seat | brass
  steering.assist_cylinder | Power steering assist cylinder | -
    steering.assist_cylinder.body | Cylinder body and ball stud | paint_satin_black
    steering.assist_cylinder.rod | Cylinder rod and piston | steel_machined
    steering.assist_cylinder.seal_inner | Rod inner seal | rubber_black
    steering.assist_cylinder.seal_insert | Rod seal insert | steel_machined
    steering.assist_cylinder.seal_outer | Rod outer seal | rubber_black
    steering.assist_cylinder.seal_retainer | Rod seal retainer | steel_stamped
    steering.assist_cylinder.wiper | Rod wiper | rubber_black
    steering.assist_cylinder.scraper | Rod scraper | brass
    steering.assist_cylinder.snap_ring | Cylinder snap ring | steel_black_oxide
    steering.assist_cylinder.tube_seat | Cylinder hose seat | brass | x2
  steering.cylinder_insulator_inner | Cylinder rod inner insulator, washer and sleeve | rubber_black
  steering.cylinder_insulator_outer | Cylinder rod outer insulator and washer | rubber_black
  steering.cylinder_bracket | Assist cylinder bracket | paint_satin_black
  steering.cylinder_hose_lower | Valve to cylinder hose, lower | rubber_black | hose
  steering.cylinder_hose_upper | Valve to cylinder hose, upper | rubber_black | hose
  steering.pressure_hose | Power steering pressure hose | rubber_black | hose
  steering.return_hose | Power steering return hose | rubber_black | hose
  steering.hose_retainer | Hose retainer and insulator, frame rail | zinc_plated
  steering.hose_clamp | Hose clamp at the valve | zinc_plated
```

### Fasteners

Wheels, hubs and brakes:

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `faxle.{lh,rh}.wheel.lug_nut` | {Left,Right} front wheel lug nuts | 5 | 1/2 in stud | 70–115 ft-lb | sequence | A | S6001 S6005 | |
| `faxle.{lh,rh}.hub_rotor.bearing_nut` | {Left,Right} wheel bearing adjusting nut | 1 | 3/4-16 | 17–25 ft-lb turning the rotor, back off half a turn, then 10–15 in-lb | single | A | S6001 S6003 S6005 | Fit the nut lock so its slots meet the cotter hole, without moving the nut. |
| `faxle.{lh,rh}.caliper.upper_bolt` | {Left,Right} caliper upper mounting bolt | 1 | Not published | 100–140 ft-lb | single | A | S6001 | Through the anchor plate into the spindle. Tighten this one first. Both bolts take safety wire. |
| `faxle.{lh,rh}.caliper.lower_bolt` | {Left,Right} caliper lower mounting bolt | 1 | Not published | 55–75 ft-lb | single | A | S6001 | Smaller than the upper. |
| `faxle.{lh,rh}.caliper.anchor_plate.locating_pin` | {Left,Right} caliper locating pins | 2 | Not published | 25–35 ft-lb | any | A | S6001 | The caliper slides on them. Fit dry; final tightening after the caliper is on the car and the pedal pressed. |
| `faxle.{lh,rh}.caliper.stabilizer.bolt` | {Left,Right} stabilizer to anchor plate bolts | 2 | Not published | 8–11 ft-lb | any | A | S6001 | |
| `faxle.{lh,rh}.caliper.shoe_clip_upper.screw` | {Left,Right} upper shoe clip screw | 1 | Not published | 6–10 ft-lb | single | A | S6001 | |
| `faxle.{lh,rh}.caliper.shoe_clip_lower.screw` | {Left,Right} lower shoe clip screw | 1 | Not published | 6–10 ft-lb | single | A | S6001 | |
| `faxle.{lh,rh}.brake_hose.bolt` | {Left,Right} brake hose to caliper bolt | 1 | Not published | 17–25 ft-lb | single | A | S6001 | Hollow bolt, a copper washer each side of the hose end. |
| `faxle.{lh,rh}.brake_hose.bracket_bolt` | {Left,Right} brake hose block to apron bolt | 1 | Not published | Standard Grade 5/8 fastener torque by diameter | single | A | S6001 | |
| `faxle.{lh,rh}.splash_shield.bolt` | {Left,Right} splash shield bolts | 3 | Not published | 9–14 ft-lb | any | A | S6001 | With lock washers. |

```seq
group: faxle.{lh,rh}.wheel.lug_nut
positions: numbered clockwise from the top stud
tighten: 1, 3, 5, 2, 4
steps: Snug in this star order | Final torque in the same order with the wheel on the ground
```

Suspension:

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `faxle.{lh,rh}.spindle.upper_ball_joint_nut` | {Left,Right} upper ball joint stud nut | 1 | Not published | 60–90 ft-lb | single | B | S6002 | Castellated: tighten to the lower figure, then on to the next cotter slot. Stud points down. |
| `faxle.{lh,rh}.spindle.lower_ball_joint_nut` | {Left,Right} lower ball joint stud nut | 1 | Not published | 60–90 ft-lb | single | B | S6002 | As the upper. Stud points up. |
| `faxle.{lh,rh}.upper_arm.shaft_nut` | {Left,Right} upper arm shaft nuts | 2 | 1/2 in stud (3/4 in wrench) | 75–100 ft-lb | any | B | S6002 S6013 | In the engine bay, on the tower's inner wall. The size is a forum's. |
| `faxle.{lh,rh}.upper_ball_joint.rivet` | {Left,Right} upper ball joint rivets | 3 | Rivet; a new joint brings three bolts and nuts | No published torque | any | B | S6002 | Drilled out only to replace the joint. |
| `faxle.{lh,rh}.lower_ball_joint.rivet` | {Left,Right} lower ball joint rivets | TBD | Rivet | No published torque | any | U | — | Riveted for good: Ford replaces the arm. The count was not found. |
| `faxle.{lh,rh}.spring_seat.nut` | {Left,Right} spring seat to upper arm nuts | 2 | Not published | 30–40 ft-lb | any | B | S6002 | One on each ear of the seat's pivot. |
| `faxle.{lh,rh}.lower_arm.pivot_bolt` | {Left,Right} lower arm pivot bolt, cam and nut | 1 | Not published | 75–100 ft-lb | single | B | S6002 | Sets camber: the bolt's head carries one cam and the loose cam sits under the nut, at the rear. Best tightened with the weight on the wheels, as any rubber bushing is. |
| `faxle.{lh,rh}.strut.arm_bolt` | {Left,Right} strut rod to lower arm bolts | 2 | Not published | 75–105 ft-lb | any | B | S6002 S6017 | |
| `faxle.{lh,rh}.strut.adjusting_nut` | {Left,Right} strut rod front adjusting nut | 1 | Not published | 60–80 ft-lb | single | B | S6002 | Sets caster together with the rear nut. |
| `faxle.{lh,rh}.strut.slotted_nut` | {Left,Right} strut rod slotted nut | 1 | Not published | 50–70 ft-lb | single | B | S6002 | In front of the adjusting nut; cotter pin. |
| `faxle.{lh,rh}.shock_bracket.nut` | {Left,Right} shock bracket to tower nuts | 3 | Not published | 18–30 ft-lb | any | B | S6002 S6014 | On three carriage bolts up through the tower's top. |
| `faxle.{lh,rh}.shock.upper_nut` | {Left,Right} shock upper nut | 1 | Not published | 10–15 ft-lb | single | B | S6002 | |
| `faxle.{lh,rh}.shock.lower_nut` | {Left,Right} shock lower nuts | 2 | Not published | 8–12 ft-lb | any | B | S6002 S6014 | Under the spring seat, reached from below the upper arm. |
| `faxle.{lh,rh}.spring_cover.screw` | {Left,Right} spring cover screws | 6 | Not published | No published torque | any | C | S6002 | Counted from the holes in the manual's exploded drawing. |
| `faxle.{lh,rh}.jounce_bumper.nut` | {Left,Right} jounce bumper nut | 1 | Not published | 12–17 ft-lb | single | B | S6002 | |
| `faxle.{lh,rh}.sway_link.nut` | {Left,Right} sway bar link nut | 1 | Not published | 5–10 ft-lb | single | B | S6002 | Only enough to squeeze the bushings. |
| `faxle.sway_bar_bracket_{lh,rh}.bolt` | {Left,Right} sway bar bracket bolts | 2 | Not published | 17–25 ft-lb | any | B | S6002 | |

Steering:

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `steering.gear.bolt` | Steering gear to frame rail bolts | 3 | Not published | 50–65 ft-lb | any | B | S6002 | From the wheel side, through the rail. |
| `steering.gear.sector_cover.bolt` | Sector shaft cover bolts | 3 | Not published | 15–22 ft-lb | any | B | S6002 | |
| `steering.gear.mesh_screw.lock_nut` | Sector adjusting screw locknut | 1 | Not published | 32–40 ft-lb | single | B | S6002 | Hold the screw still while tightening. |
| `steering.gear.worm_adjuster.lock_nut` | Worm bearing adjuster locknut | 1 | Not published | 45–60 ft-lb | single | B | S6002 | Big ring nut round the input shaft. |
| `steering.gear.ball_guide_clamp.screw` | Ball return guide clamp screw | 1 | Not published | 18–42 in-lb | single | C | S6002 | Count read off the exploded drawing. |
| `steering.flex_coupling.shaft_bolt` | Flexible coupling to steering shaft bolt | 1 | Not published | 25–35 ft-lb | single | B | S6002 | |
| `steering.flex_coupling.gear_bolt` | Flexible coupling to gear input shaft bolt | 1 | Not published | 25–35 ft-lb | single | B | S6002 | |
| `steering.pitman_arm.nut` | Pitman arm nut | 1 | Not published | 150–225 ft-lb | single | B | S6002 S6016 | With a lock washer. The arm needs a puller. |
| `steering.idler.bolt` | Idler bracket to frame rail bolts | 2 | Not published | 28–35 ft-lb | any | C | S6002 | Count read off the exploded drawing; the torque is Ford's. |
| `steering.idler.link_nut` | Idler arm to center link nut | 1 | Not published | 60–80 ft-lb | single | B | S6002 | Castellated: lower figure, then on to the next slot. |
| `steering.tie_rod_{lh,rh}.inner_nut` | {Left,Right} tie rod to center link nut | 1 | Not published | 30–40 ft-lb | single | B | S6002 | Castellated. |
| `steering.tie_rod_{lh,rh}.outer_nut` | {Left,Right} tie rod to spindle arm nut | 1 | Not published | 30–40 ft-lb | single | B | S6002 | Castellated. |
| `steering.tie_rod_{lh,rh}.sleeve.clamp_bolt` | {Left,Right} tie rod sleeve clamp bolts | 2 | Not published | 10–14 ft-lb | any | B | S6002 | On the left sleeve both clamps must face forward, nothing behind the sleeve, to clear the valve. |
| `steering.control_valve.stud_nut` | Control valve ball stud to Pitman arm nut | 1 | Not published | 35–47 ft-lb | single | B | S6002 | Castellated. |
| `steering.control_valve.sleeve_clamp.bolt` | Control valve sleeve clamp bolt | 1 | Not published | No published torque | single | B | S6002 | The manual says only "to specification". |
| `steering.control_valve.spring_cap.screw` | Valve spring cap screws | 2 | Not published | 72–100 in-lb | any | B | S6002 | |
| `steering.control_valve.centering_spring.nut` | Valve centering spring nut | 1 | Not published | 90–100 in-lb, then back off a quarter turn | single | B | S6002 | On the end of the spool bolt. |
| `steering.control_valve.housing.bolt` | Valve housing to sleeve bolts | 2 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S6002 | |
| `steering.assist_cylinder.stud_nut` | Assist cylinder to center link nut | 1 | Not published | Standard Grade 5/8 fastener torque by diameter | single | B | S6002 | Castellated; Ford's table leaves it out. |
| `steering.assist_cylinder.rod_nut` | Assist cylinder rod to bracket nut | 1 | Not published | 18–24 ft-lb | single | B | S6002 | |
| `steering.assist_cylinder.rod_lock_nut` | Assist cylinder rod locknut | 1 | Not published | 3–5 ft-lb | single | B | S6002 | A pressed-steel nut over the first. |
| `steering.cylinder_bracket.side_bolt` | Cylinder bracket bolt, side of the rail | 1 | Not published | 28–35 ft-lb | single | C | S6002 | The count is from the wording of Ford's torque table, one "side hole" and one "bottom hole". |
| `steering.cylinder_bracket.bottom_bolt` | Cylinder bracket bolt, underside of the rail | 1 | Not published | 35–43 ft-lb | single | C | S6002 | As above. |
| `steering.pressure_hose.pump_nut` | Pressure hose tube nut at the pump | 1 | Not published | 20–30 ft-lb | single | B | S6002 | |
| `steering.pressure_hose.valve_nut` | Pressure hose tube nut at the valve | 1 | Not published | No published torque | single | B | S6002 | |
| `steering.return_hose.valve_nut` | Return hose tube nut at the valve | 1 | Not published | No published torque | single | B | S6002 | |
| `steering.return_hose.clamp` | Return hose clamp at the reservoir | 1 | Hose clamp | No published torque | single | B | S6002 | |
| `steering.cylinder_hose_lower.valve_nut` | Lower cylinder hose tube nut at valve port C | 1 | Not published | No published torque | single | B | S6002 | |
| `steering.cylinder_hose_lower.cylinder_nut` | Lower cylinder hose tube nut at the cylinder | 1 | Not published | No published torque | single | B | S6002 | |
| `steering.cylinder_hose_upper.valve_nut` | Upper cylinder hose tube nut at valve port A | 1 | Not published | No published torque | single | B | S6002 | |
| `steering.cylinder_hose_upper.cylinder_nut` | Upper cylinder hose tube nut at the cylinder | 1 | Not published | No published torque | single | B | S6002 | |
| `steering.hose_retainer.bolt` | Hose retainer to frame rail bolt | 1 | Not published | Standard Grade 5/8 fastener torque by diameter | single | B | S6002 | |

Threaded parts:

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `faxle.{lh,rh}.bleeder_screw` | Not published | 6–15 ft-lb | A | S6001 | |
| `faxle.{lh,rh}.upper_arm.bushing_{front,rear}` | Not published | No published torque | B | S6002 | Screwed onto the shaft and into the arm, both at once, evenly, with the arm held at 6-15/16 in. |
| `faxle.{lh,rh}.strut_rear_nut` | Not published | 60–80 ft-lb | B | S6002 | Stays on the rod; its place sets caster. |
| `steering.gear.filler_plug` | Not published | No published torque | B | S6002 | |
| `steering.control_valve.lube_plug` | Not published | No published torque | B | S6002 | |

### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `faxle.{lh,rh}.grease_cap` | `faxle.{lh,rh}.wheel` | — | Behind the wheel's center cap | A | S6001 |
| `faxle.{lh,rh}.spindle_cotter` | `faxle.{lh,rh}.grease_cap` | — | Under the grease cap | A | S6001 |
| `faxle.{lh,rh}.nut_lock` | `faxle.{lh,rh}.spindle_cotter` | — | The cotter pin goes through it | A | S6001 |
| `faxle.{lh,rh}.hub_rotor.bearing_nut` | `faxle.{lh,rh}.nut_lock` | — | Under the nut lock | A | S6001 |
| `faxle.{lh,rh}.spindle_washer` | `faxle.{lh,rh}.hub_rotor.bearing_nut` | — | Behind the nut | A | S6001 |
| `faxle.{lh,rh}.outer_bearing` | `faxle.{lh,rh}.spindle_washer` | — | Behind the washer | A | S6001 |
| `faxle.{lh,rh}.hub_rotor` | `faxle.{lh,rh}.wheel faxle.{lh,rh}.caliper faxle.{lh,rh}.outer_bearing` | — | Hub and rotor: the caliper is straddling the rotor. Hang it on a wire with its hose on. | A | S6001 |
| `faxle.{lh,rh}.outer_cup` | `faxle.{lh,rh}.hub_rotor` | — | Pressed in the hub: driven out on the bench | A | S6001 |
| `faxle.{lh,rh}.grease_seal` | `faxle.{lh,rh}.hub_rotor` | — | On the back of the hub | A | S6001 |
| `faxle.{lh,rh}.inner_bearing` | `faxle.{lh,rh}.grease_seal` | — | Behind the seal | A | S6001 |
| `faxle.{lh,rh}.inner_cup` | `faxle.{lh,rh}.inner_bearing` | — | Behind the bearing | A | S6001 |
| `faxle.{lh,rh}.caliper` | `faxle.{lh,rh}.wheel` | — | Caliper: wheel off | A | S6001 |
| `faxle.{lh,rh}.caliper.lower_bolt` | `faxle.{lh,rh}.wheel` | — | Behind the wheel | A | S6001 |
| `faxle.{lh,rh}.caliper.upper_bolt` | `faxle.{lh,rh}.caliper.lower_bolt` | — | The upper bolt goes in first, so it comes out last | A | S6001 |
| `faxle.{lh,rh}.caliper.anchor_plate` | `in the truck: faxle.{lh,rh}.caliper.upper_bolt faxle.{lh,rh}.caliper.lower_bolt` | `faxle.{lh,rh}.caliper.stabilizer` | The anchor plate is bolted to the spindle: caliper off the car first | A | S6001 |
| `faxle.{lh,rh}.caliper.insulator` | `faxle.{lh,rh}.caliper.anchor_plate` | — | Pushed through the anchor plate's holes, round the pins | A | S6001 |
| `faxle.{lh,rh}.pad_inner` | `faxle.{lh,rh}.caliper.anchor_plate` | — | Brake shoes: the caliper and anchor plate come apart first | A | S6001 |
| `faxle.{lh,rh}.caliper.shoe_clip_{upper,lower}` | `faxle.{lh,rh}.pad_inner` | — | The shoe's ear sits under it | A | S6001 |
| `faxle.{lh,rh}.caliper.shoe_pin_clip` | `faxle.{lh,rh}.caliper.anchor_plate` | — | Brake shoes: the caliper and anchor plate come apart first | A | S6001 |
| `faxle.{lh,rh}.caliper.shoe_pin` | `faxle.{lh,rh}.caliper.shoe_pin_clip` | — | The clip locks the pin | A | S6001 |
| `faxle.{lh,rh}.pad_outer` | `faxle.{lh,rh}.caliper.shoe_pin` | — | The two pins hold the outer shoe | A | S6001 |
| `faxle.{lh,rh}.caliper.piston` | `faxle.{lh,rh}.pad_inner faxle.{lh,rh}.pad_outer` | — | Behind the shoes | A | S6001 |
| `faxle.{lh,rh}.caliper.piston_boot` | `faxle.{lh,rh}.caliper.piston` | — | Round the piston | A | S6001 |
| `faxle.{lh,rh}.caliper.piston_seal` | `faxle.{lh,rh}.caliper.piston` | — | In the bore, round the piston | A | S6001 |
| `faxle.{lh,rh}.caliper.housing` | `faxle.{lh,rh}.caliper.anchor_plate in the truck: faxle.{lh,rh}.brake_hose` | — | The hose is bolted to it | A | S6001 |
| `faxle.{lh,rh}.brake_hose.bolt` | `in the truck: faxle.{lh,rh}.wheel` | — | Behind the wheel | A | S6001 |
| `faxle.{lh,rh}.brake_hose_washer` | `faxle.{lh,rh}.brake_hose` | — | On the hose's hollow bolt | A | S6001 |
| `faxle.{lh,rh}.splash_shield.bolt` | `faxle.{lh,rh}.hub_rotor` | — | Behind the rotor | A | S6001 |
| `faxle.{lh,rh}.splash_shield` | `faxle.{lh,rh}.hub_rotor faxle.{lh,rh}.caliper` | — | Behind the rotor | A | S6001 |
| `faxle.{lh,rh}.shield_gasket` | `faxle.{lh,rh}.splash_shield` | — | Behind the shield | A | S6001 |
| `faxle.{lh,rh}.spindle.upper_ball_joint_nut` | `faxle.{lh,rh}.wheel` | — | Block the upper arm or compress the spring first: the spindle holds the spring down | B | S6002 |
| `faxle.{lh,rh}.spindle.lower_ball_joint_nut` | `faxle.{lh,rh}.wheel` | — | Block the upper arm or compress the spring first: the spindle holds the spring down | B | S6002 |
| `faxle.{lh,rh}.spindle` | `faxle.{lh,rh}.hub_rotor faxle.{lh,rh}.shield_gasket in the truck: steering.tie_rod_{lh,rh}.outer_nut` | — | Spindle: hub, caliper, splash shield and tie rod off first | B | S6002 |
| `faxle.{lh,rh}.shock.lower_nut` | `faxle.{lh,rh}.wheel` | — | Reached through the wheel opening, under the spring seat | U | — |
| `faxle.{lh,rh}.shock_upper_bushing` | `faxle.{lh,rh}.shock.upper_nut` | — | Under the nut | B | S6002 |
| `faxle.{lh,rh}.shock_bracket` | `faxle.{lh,rh}.shock_upper_bushing` | — | The shock's top stud passes through it | B | S6002 |
| `faxle.{lh,rh}.shock` | `faxle.{lh,rh}.shock_bracket` | — | Shock absorber: bracket off, then the shock lifts out through the top of the tower | B | S6002 |
| `faxle.{lh,rh}.shock_lower_bushing` | `faxle.{lh,rh}.shock` | — | On the shock's lower studs, against the spring seat | B | S6002 |
| `faxle.{lh,rh}.spring_cover` | `faxle.{lh,rh}.wheel faxle.{lh,rh}.jounce_bumper` | — | Behind the wheel; it carries the bumper | B | S6002 |
| `faxle.{lh,rh}.jounce_bumper.nut` | `faxle.{lh,rh}.wheel` | — | Behind the wheel | B | S6002 |
| `faxle.{lh,rh}.upper_arm.shaft_nut` | `faxle.{lh,rh}.shock` | — | The spring compressor goes in where the shock was; compress the spring before these nuts come off | B | S6002 |
| `faxle.{lh,rh}.coil_spring` | `faxle.{lh,rh}.wheel faxle.{lh,rh}.shock_lower_bushing faxle.{lh,rh}.upper_arm.shaft_nut` | — | Coil spring: shock out, spring compressed, upper arm freed from the tower and swung out | B | S6002 |
| `faxle.{lh,rh}.spring_insulator` | `faxle.{lh,rh}.coil_spring` | — | On top of the spring | B | S6002 |
| `faxle.{lh,rh}.spring_seat` | `faxle.{lh,rh}.coil_spring` | — | The spring stands on it | B | S6002 |
| `faxle.{lh,rh}.spring_seat.nut` | `faxle.{lh,rh}.coil_spring` | — | The spring stands on the seat | B | S6002 |
| `faxle.{lh,rh}.upper_arm` | `faxle.{lh,rh}.coil_spring faxle.{lh,rh}.spindle.upper_ball_joint_nut` | — | Upper arm: the spring stands on it | B | S6002 |
| `faxle.{lh,rh}.upper_arm.bushing_{front,rear}` | `in the truck: faxle.{lh,rh}.upper_arm.shaft_nut` | — | Screwed out with the arm swung away from the tower | B | S6002 |
| `faxle.{lh,rh}.upper_arm.shaft` | `faxle.{lh,rh}.upper_arm.bushing_{front,rear}` | — | The two bushings hold it in the arm | B | S6002 |
| `faxle.{lh,rh}.upper_arm.bushing_seal` | `faxle.{lh,rh}.upper_arm.bushing_{front,rear}` | — | Behind the bushings | B | S6002 |
| `faxle.{lh,rh}.upper_ball_joint` | `in the truck: faxle.{lh,rh}.spindle.upper_ball_joint_nut` | — | Its stud is in the spindle | B | S6002 |
| `faxle.{lh,rh}.lower_arm` | `faxle.{lh,rh}.wheel faxle.{lh,rh}.spindle.lower_ball_joint_nut faxle.{lh,rh}.strut.arm_bolt faxle.{lh,rh}.sway_link` | — | Lower arm: upper arm blocked, strut rod and sway bar link off, ball joint out of the spindle | B | S6002 |
| `faxle.{lh,rh}.camber_cam` | `faxle.{lh,rh}.lower_arm.pivot_bolt` | — | Under the pivot bolt's nut | B | S6002 |
| `faxle.{lh,rh}.strut.slotted_nut` | `faxle.{lh,rh}.strut_cotter` | — | The cotter pin locks it | B | S6002 |
| `faxle.{lh,rh}.strut.adjusting_nut` | `faxle.{lh,rh}.strut.slotted_nut` | — | Behind the slotted nut | B | S6002 |
| `faxle.{lh,rh}.strut_bushing_front` | `faxle.{lh,rh}.strut.adjusting_nut` | — | Behind the adjusting nut | B | S6002 |
| `faxle.{lh,rh}.strut` | `faxle.{lh,rh}.strut_bushing_front` | — | Strut rod: front nuts and bushing off, then the two bolts at the arm | B | S6002 |
| `faxle.{lh,rh}.strut_bushing_rear` | `faxle.{lh,rh}.strut` | — | On the rod, behind the body bracket | B | S6002 |
| `faxle.{lh,rh}.strut_rear_nut` | `faxle.{lh,rh}.strut_bushing_rear` | — | On the rod, behind the rear bushing | B | S6002 |
| `faxle.{lh,rh}.sway_link` | — | `faxle.{lh,rh}.sway_link_spacer faxle.{lh,rh}.sway_link_bushing faxle.{lh,rh}.sway_link_washer` | Sway bar link: the stack comes off the bolt as it is drawn up | B | S6002 |
| `faxle.sway_bar_bushing_{lh,rh}` | `faxle.sway_bar_bracket_{lh,rh}` | — | Inside the bracket | B | S6002 |
| `faxle.sway_bar` | `faxle.lh.sway_link faxle.rh.sway_link faxle.sway_bar_bushing_lh faxle.sway_bar_bushing_rh` | — | Sway bar: both links and both brackets off | B | S6002 |
| `steering.tie_rod_{lh,rh}` | — | — | Tie rod: both stud nuts off, then both studs broken loose | B | S6002 |
| `steering.tie_rod_{lh,rh}.end` | `steering.tie_rod_{lh,rh}.sleeve.clamp_bolt in the truck: steering.tie_rod_{lh,rh}.outer_nut` | — | Stud out of the spindle's arm, clamps loose, then it unscrews | B | S6002 |
| `steering.tie_rod_{lh,rh}.sleeve` | `steering.tie_rod_{lh,rh}.end` | — | Screwed on between the two ends | B | S6002 |
| `steering.tie_rod_{lh,rh}.inner` | `steering.tie_rod_{lh,rh}.sleeve in the truck: steering.tie_rod_{lh,rh}.inner_nut` | — | Its stud is in the center link | B | S6002 |
| `steering.idler` | — | — | Idler arm: stud nut and two bracket bolts | B | S6002 |
| `steering.center_link` | `steering.tie_rod_lh.inner_nut steering.tie_rod_rh.inner_nut steering.idler.link_nut steering.assist_cylinder.stud_nut steering.control_valve` | — | Center link: everything bolted to it off, and the valve unscrewed from its left end | B | S6002 |
| `steering.control_valve` | `steering.pressure_hose.valve_nut steering.return_hose.valve_nut steering.cylinder_hose_lower.valve_nut steering.cylinder_hose_upper.valve_nut steering.control_valve.sleeve_clamp.bolt steering.control_valve.roll_pin` | — | Control valve: four hoses off, clamp loose, roll pin out, stud out of the Pitman arm, then it unscrews from the link | B | S6002 |
| `steering.control_valve.centering_spring.nut` | `steering.control_valve.spring_cap` | — | Under the cap | B | S6002 |
| `steering.control_valve.centering_spring` | `steering.control_valve.spring_cap` | — | Under the cap | B | S6002 |
| `steering.control_valve.adapter` | `steering.control_valve.centering_spring` | — | Behind the centering spring | B | S6002 |
| `steering.control_valve.housing` | `steering.control_valve.adapter` | — | Control valve: cap, centering spring and adapter off, then housing from sleeve | B | S6002 |
| `steering.control_valve.spool` | `steering.control_valve.housing` | — | Pushed out of the housing from the sleeve side | B | S6002 |
| `steering.control_valve.spool_seal` | `steering.control_valve.spool` | — | On the spool, one at each end | B | S6002 |
| `steering.control_valve.spool_bushing` | `steering.control_valve.housing` | — | In the housing, one at each end | B | S6002 |
| `steering.control_valve.relief_valve` | `in the truck: steering.return_hose.valve_nut` | — | In the return hose's port, under the seat | B | S6002 |
| `steering.control_valve.stop_pin` | `steering.control_valve.housing steering.control_valve.lube_plug` | — | In the sleeve's open end; the lube plug is in the way | B | S6002 |
| `steering.control_valve.travel_stop` | `steering.control_valve.stop_pin` | — | The pin stops it turning | B | S6002 |
| `steering.control_valve.spool_bolt` | `steering.control_valve.travel_stop` | — | Its head is behind the stop | B | S6002 |
| `steering.control_valve.bumper` | `steering.control_valve.travel_stop` | — | Behind the stop | B | S6002 |
| `steering.control_valve.stud_seat_outer` | `steering.control_valve.bumper` | — | Behind the bumper and its spring | B | S6002 |
| `steering.control_valve.ball_stud` | `steering.control_valve.stud_seat_outer steering.control_valve.dust_shield` | — | Held between its seats; the shield closes the sleeve's slot | B | S6002 |
| `steering.control_valve.ball_socket` | `steering.control_valve.ball_stud` | — | The stud goes through it | B | S6002 |
| `steering.control_valve.stud_seat_inner` | `steering.control_valve.ball_stud` | — | Behind the ball | B | S6002 |
| `steering.pitman_arm` | `steering.control_valve.stud_nut` | — | Pitman arm: the valve's ball stud out of it first | B | S6002 |
| `steering.gear` | `steering.pitman_arm steering.flex_coupling.shaft_bolt in the truck: eng.mount.insulator_lh.bolt` | `steering.flex_coupling` | Steering gear: Pitman arm off, coupling undone, and the engine lifted half an inch off its left mount to let the gear out (the small V8 procedure) | B | S6002 |
| `steering.gear.sector_cover` | `steering.gear.mesh_screw.lock_nut in the truck: steering.pitman_arm` | — | Steering gear: the cover comes off with the sector shaft, so the Pitman arm has to be off | B | S6002 |
| `steering.gear.cover_gasket` | `steering.gear.sector_cover` | — | Under the cover | B | S6002 |
| `steering.gear.mesh_screw` | `steering.gear.sector_cover` | — | In the top of the sector shaft, under the cover | B | S6002 |
| `steering.gear.sector_shaft` | `steering.gear.sector_cover` | — | Under the cover | B | S6002 |
| `steering.gear.sector_bearing_{upper,lower}` | `steering.gear.sector_shaft` | — | Round the sector shaft | B | S6002 |
| `steering.gear.sector_seal` | `steering.pitman_arm` | — | Round the sector shaft, behind the Pitman arm | B | S6002 |
| `steering.gear.worm_adjuster` | `steering.gear.sector_shaft in the truck: steering.flex_coupling` | — | Steering gear: the coupling sits on the input shaft in front of it | B | S6002 |
| `steering.gear.worm_bearing_upper` | `steering.gear.worm_adjuster` | — | Behind the adjuster | B | S6002 |
| `steering.gear.worm` | `steering.gear.worm_bearing_upper` | — | Steering gear: worm and ball nut slide out of the top together | B | S6002 |
| `steering.gear.worm_bearing_lower` | `steering.gear.worm` | — | At the bottom of the housing | B | S6002 |
| `steering.gear.ball_guide_clamp` | `steering.gear.worm` | — | On the ball nut, inside the housing | B | S6002 |
| `steering.gear.ball_guide` | `steering.gear.ball_guide_clamp` | — | Under the clamp | B | S6002 |
| `steering.gear.balls` | `steering.gear.ball_guide` | — | They drop out through the guide holes | B | S6002 |
| `steering.gear.ball_nut` | `steering.gear.balls` | — | It cannot slide off the worm until the balls are out | B | S6002 |
| `steering.assist_cylinder.rod_nut` | `steering.assist_cylinder.rod_lock_nut` | — | The locknut is screwed on over it | B | S6002 |
| `steering.cylinder_insulator_outer` | `steering.assist_cylinder.rod_nut` | — | Under the nut | B | S6002 |
| `steering.assist_cylinder` | `steering.cylinder_hose_lower.cylinder_nut steering.cylinder_hose_upper.cylinder_nut steering.cylinder_insulator_outer` | — | Assist cylinder: two hoses, the rod's nuts, and the ball stud's nut | B | S6002 |
| `steering.cylinder_insulator_inner` | `steering.assist_cylinder` | — | On the rod, inside the bracket | B | S6002 |
| `steering.cylinder_bracket` | `steering.cylinder_insulator_outer` | — | The rod passes through it | B | S6002 |
| `steering.assist_cylinder.snap_ring` | `in the truck: steering.assist_cylinder.rod_nut` | — | The new seals go on over the rod's threaded end, so the rod has to be out of its bracket | B | S6002 |
| `steering.assist_cylinder.scraper` | `steering.assist_cylinder.snap_ring` | — | Behind the snap ring | B | S6002 |
| `steering.assist_cylinder.wiper` | `steering.assist_cylinder.scraper` | — | Behind the scraper | B | S6002 |
| `steering.assist_cylinder.seal_retainer` | `steering.assist_cylinder.wiper` | — | Behind the wiper | B | S6002 |
| `steering.assist_cylinder.seal_outer` | `steering.assist_cylinder.seal_retainer` | — | Behind the retainer | B | S6002 |
| `steering.assist_cylinder.seal_insert` | `steering.assist_cylinder.seal_outer` | — | Between the two seals | B | S6002 |
| `steering.assist_cylinder.seal_inner` | `steering.assist_cylinder.seal_insert` | — | Behind the insert | B | S6002 |
| `steering.assist_cylinder.rod` | `steering.assist_cylinder.seal_inner` | — | Not taken out in service: Ford renews the seals only | B | S6002 |
| `steering.assist_cylinder.tube_seat` | `in the truck: steering.cylinder_hose_lower.cylinder_nut steering.cylinder_hose_upper.cylinder_nut` | — | Inside the ports, under the hose nuts | B | S6002 |
| `steering.pressure_hose` | `steering.hose_retainer steering.hose_clamp` | — | The retainer and clamp hold both pump hoses | B | S6002 |
| `steering.return_hose` | `steering.hose_retainer steering.hose_clamp` | — | The retainer and clamp hold both pump hoses | B | S6002 |

### Supplies

| Supply ID | When | Kind | Item | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `wheel_bearing_grease_front` | `faxle.{lh,rh}.outer_bearing faxle.{lh,rh}.inner_bearing` | fluid | Wheel bearing grease, worked into the rollers by hand or packer | A | S6001 |
| `grease_seal_front` | `faxle.{lh,rh}.grease_seal` | part | Hub grease seal | A | S6001 |
| `cotter_spindle_front` | `faxle.{lh,rh}.spindle_cotter` | part | Cotter pin, its ends bent round the nut lock clear of the radio static collector in the cap | A | S6001 |
| `inch_pound_wrench_front` | `faxle.{lh,rh}.hub_rotor.bearing_nut steering.gear.mesh_screw.lock_nut` | tool | Inch-pound torque wrench | A | S6001 |
| `brake_shoes_front` | `faxle.{lh,rh}.pad_inner faxle.{lh,rh}.pad_outer` | part | Front brake shoes, all four | A | S6001 |
| `caliper_hardware_front` | `faxle.{lh,rh}.caliper.anchor_plate` | part | Locating pin insulators and caliper stabilizer, new each time the shoes are changed | A | S6001 |
| `caliper_kit_front` | `faxle.{lh,rh}.caliper.piston` | part | Piston seal and dust boot | A | S6001 |
| `alcohol_front` | `faxle.{lh,rh}.caliper.piston` | fluid | Isopropyl alcohol, for washing the caliper. No mineral oil near it. | A | S6001 |
| `brake_fluid_front` | `faxle.{lh,rh}.caliper.piston faxle.{lh,rh}.brake_hose faxle.{lh,rh}.bleeder_screw` | fluid | Brake fluid C6AZ-19542-A; bleed the front brakes afterward | A | S6001 |
| `copper_washers_front` | `faxle.{lh,rh}.brake_hose.bolt` | part | Two copper washers for the hose's hollow bolt | A | S6001 |
| `safety_wire_front` | `faxle.{lh,rh}.caliper.upper_bolt` | part | Safety wire for the two caliper bolts | A | S6001 |
| `shield_gasket_front` | `faxle.{lh,rh}.splash_shield` | part | Splash shield gasket | A | S6001 |
| `spring_compressor_front` | `faxle.{lh,rh}.coil_spring` | tool | Coil spring compressor that works inside the spring from the top of the tower (Ford T63P-5310-A) | B | S6002 |
| `upper_arm_block_front` | `faxle.{lh,rh}.spindle faxle.{lh,rh}.lower_arm` | tool | Block to wedge between the upper arm and the body, to hold the spring | B | S6002 |
| `ball_joint_press_front` | `faxle.{lh,rh}.spindle.upper_ball_joint_nut faxle.{lh,rh}.spindle.lower_ball_joint_nut` | tool | Ball joint press (Ford T57P-3006-A), worked between the two studs | B | S6002 |
| `upper_arm_spacer_front` | `faxle.{lh,rh}.upper_arm.bushing_{front,rear}` | tool | Spacer 6-15/16 in long, to hold the arm's legs apart | B | S6002 |
| `tie_rod_puller_front` | `steering.tie_rod_{lh,rh}.inner_nut steering.tie_rod_{lh,rh}.outer_nut steering.control_valve.stud_nut steering.assist_cylinder.stud_nut steering.idler.link_nut` | tool | Ball stud puller (Ford 3290-C) | B | S6002 |
| `pitman_puller_front` | `steering.pitman_arm` | tool | Pitman arm puller (Ford T64P-3590-F) | B | S6002 |
| `cotters_steering` | `steering.tie_rod_{lh,rh} steering.control_valve steering.center_link steering.assist_cylinder` | part | New cotter pins | B | S6002 |
| `steering_gear_lube` | `steering.gear.sector_cover` | fluid | Steering gear lubricant, Ford ESW-M1C87-A (C3AZ-19578-A), 0.55 lb | A | S6005 S6002 |
| `steering_gear_gasket` | `steering.gear.sector_cover` | part | Sector shaft cover gasket | B | S6002 |
| `ps_fluid_front` | `steering.control_valve steering.assist_cylinder steering.pressure_hose steering.return_hose steering.cylinder_hose_lower steering.cylinder_hose_upper` | fluid | Power steering fluid, Ford M2C33-F automatic transmission fluid | A | S6005 S6002 |
| `ps_seals_front` | `steering.control_valve.housing steering.assist_cylinder.snap_ring` | part | Control valve and cylinder seal kits | B | S6002 |
| `ps_seal_lube_front` | `steering.control_valve.housing steering.assist_cylinder.snap_ring` | fluid | Seal lubricant, Ford C0AZ-19553-A | B | S6002 |
| `alignment_front` | `faxle.{lh,rh}.lower_arm.pivot_bolt faxle.{lh,rh}.strut steering.tie_rod_{lh,rh}.end steering.control_valve` | tool | Front wheel alignment afterward | B | S6002 |

### Procedures

**Front wheel bearings** (S6001):

1. Wheel off. Take out the two caliper bolts and lift the caliper and anchor plate off the rotor; hang it from the body by wire with the hose on. Do not let it hang by the hose.
2. Grease cap, cotter pin, nut lock, nut, washer, outer bearing; then pull hub and rotor off.
3. Pry the grease seal out of the back of the hub and lift out the inner bearing. Wash everything; change any pitted bearing with its cup.
4. Pack the bearings, put a film of grease in the hub, inner bearing in, drive a new seal in, wipe the spindle and refit the hub without dragging the seal on the threads.
5. Adjust: **turning the rotor, 17–25 ft-lb. Back the nut off half a turn. Tighten again to 10–15 in-lb.** Fit the nut lock over the nut in whichever position lines its slots up with the hole, without moving the nut, then a new cotter pin, its ends bent round the lock.
6. Caliper back, upper bolt first, 100–140 ft-lb, then the lower, 55–75. Safety wire. Wheel, 70–115 ft-lb.

**Front brake shoes** (S6001). Do both sides; change all four shoes.

1. Draw some fluid out of the master cylinder. Wheel off. Safety wire off, lower bolt out, then the upper; lift caliper and anchor plate off the spindle together. The hose stays on; do not strain it.
2. Push the piston all the way back by hand or with a clamp, taking at least a minute over it.
3. Take out the two locating pins and lift the anchor plate off the caliper. Slide the inner shoe out from under its two clips. Take the two clips off the outer shoe's pins, pull the pins and lift the outer shoe out.
4. Replace the shoes at 0.230 in, shoe and lining together, or with more than 1/8 in of taper. Check the rotor: 0.003 in of runout, 0.0007 in of thickness variation.
5. New rubber insulators and stabilizer every time. Lubricate only with water or alcohol: the pins go in dry.
6. Inner shoe's ears onto the anchor plate's bosses, under the clips. Outer shoe, pins and clips. Caliper onto the anchor plate; start both pins about four threads.
7. Assembly onto the spindle, upper bolt first. 100–140 and 55–75 ft-lb. Safety wire.
8. Press the pedal moderately hard so the caliper finds its center, and with it still pressed tighten the stabilizer bolts 8–11 ft-lb and the locating pins 25–35.
9. Top up the fluid. Pump the pedal hard before moving the car.

**Caliper rebuild** (S6001):

1. Shoes out as above, hose off. Wrap the caliper in a cloth and blow the piston out with air at the hose's port. **Keep fingers clear.**
2. Boot and seal out. Wash everything in isopropyl alcohol. The piston is chrome plated: any pitting or worn plating and it is scrap. Light marks in the bore can be polished out.
3. New seal, wet with brake fluid, into the groove in the bore. New boot's flange into the outer groove, then spread the boot over the piston and push the piston home.
4. Rebuild and refit as for the shoes, with new copper washers at the hose, 17–25 ft-lb.
5. Bleed, bleeder to the rear and up. Center the pressure differential valve if the brake lamp stays on.

**Shock absorber** (S6002):

1. Hood open. Take the nut, washer and bushing off the top stud, then the bracket's three nuts, and lift the bracket off.
2. From under the upper arm, the two lower nuts. Lift the shock out through the top of the tower.
3. New bushings. Lower nuts 8–12 ft-lb, bracket 18–30, top nut 10–15.

**Coil spring and upper arm** (S6002):

1. Raise the car by the body, wheel off. Shock and bracket out. Hub and rotor off if the arm is to be changed.
2. Put the compressor down through the tower into the spring and compress it. **A loaded spring will kill: check the hooks before going on.**
3. Take off the upper arm shaft's two nuts in the engine bay and swing the arm out of the tower.
4. Let the compressor off slowly; take out the spring and its insulator.
5. Arm only: split the upper ball joint as below, and take the arm away.
6. Upper bushings: drive out the shaft's bolts, unscrew both bushings; the new ones screw on evenly with the spacer holding the arm's legs 6-15/16 in apart, the shaft centered.
7. Going back: spring's lower end in the pocket of its seat. Nuts 75–100 ft-lb. Check alignment.

**Ball joints, spindle and lower arm** (S6002):

1. Wedge a block between the upper arm and the body so that the spring stays loaded. Wheel off, then caliper, hub and shield if the spindle is to come out.
2. Cotter pins out, both stud nuts loosened a turn or two. Put the press between the studs, put it under load, then tap the spindle beside the stud until it breaks loose. Do not hammer the press.
3. Upper joint: drill out three rivets; the new one is bolted on. Lower joint: change the arm. Sway bar link and strut rod off the arm, pivot bolt out, **marking where the cam stood**.
4. Stud nuts to 60 ft-lb and on to the next cotter slot, 90 at most. Pivot bolt 75–100 with the weight on the wheels.
5. Alignment.

**Strut rod** (S6002): cotter, slotted nut, front adjusting nut (leave the rear one where it is, to keep caster), front bushing; two bolts at the arm; draw it out to the rear. Arm bolts 75–105 ft-lb, adjusting nut 60–80, slotted nut 50–70 and a new cotter.

**Alignment** (S6002): caster, then camber, then toe.

1. Ride-height spacers in for caster and camber.
2. **Caster**, +1/4°: to increase it, loosen the rear nut on the strut rod and tighten the front; to lessen it, the other way.
3. **Camber**, +1°: loosen the lower arm's pivot nut and turn the bolt's head. The cam moves the arm in and out.
4. **Toe-in**, 3/16 in: spacers out, engine idling, wheels ahead. Loosen both clamps on each sleeve and turn the sleeves equally: the left sleeve lengthens turned downward, the right one turned upward. If the wheel's spokes are off level, turn both sleeves the same way.
5. Clamps 10–14 ft-lb. **Left sleeve: both clamps turned to the front**, clear of the control valve.

**Steering gear, lubricant and adjustment** (S6002):

1. Level: with the wheel centered, take out the filler plug and the cover's uppermost bolt. Turn slowly to the left stop and back to the right one: lubricant should rise in the bolt hole one way and in the plug hole the other.
2. To adjust, unhook the load first: the valve's stud out of the Pitman arm.
3. Worm bearings: loosen the big locknut, turn the adjuster until it takes 3–4 in-lb to turn the shaft near a stop, locknut 45–60 ft-lb.
4. Mesh: count the turns, center the gear, then turn the cover's screw until it takes 8–9 in-lb over center, at least 2 more than off it. Locknut 32–40 ft-lb. **Never swing the gear hard against its stops with the linkage off: the ball guides bend.**

**Steering gear, out and in** (S6002, the small V8 steps):

1. Wheels straight. Coupling bolt out at the steering shaft.
2. Pitman arm nut and washer off; pull the arm.
3. Take the two bolts out of the left engine mount at the block, raise the engine half an inch and wedge it.
4. Three bolts, and the gear comes out with the coupling on it.
5. Reverse. Gear bolts 50–65 ft-lb, coupling 25–35, Pitman arm 150–225, wheels and gear both centered.

**Steering gear, on the bench** (S6002): turn the shaft to mid-travel. Locknut and three cover bolts off, lift out cover and sector shaft together, then wind the cover off the screw and keep its shim. Big locknut and adjuster out with the upper bearing. Draw out shaft and ball nut together, **not letting the nut run to either end**. Only if it feels rough: clamp and guides off, turn it over, catch all 58 to 62 balls. Seal and sector bearings come out only if worn.

**Control valve, out and in** (S6002):

1. Four hoses off at the valve; turn the wheels from side to side to pump the fluid out.
2. Loosen the clamp at the sleeve's right end; push the roll pin out through the sleeve's slot.
3. Stud nut off; pull the stud out of the Pitman arm. Wheels full left; unscrew the valve from the link.
4. Back on until about four threads of the link still show. **Set 4-7/8 in from the center of the sleeve's lube plug to the center of the left tie rod's inner stud.** Line the link's hole up with the slot, roll pin in, clamp.
5. Stud nut 35–47 ft-lb and a new cotter. Hoses on: shorter cylinder hose (9-7/16 in) from port C to the cylinder's lower port, the longer (9-5/8) from port A, the two parallel and not touching. Do not overtighten.
6. Fill and bleed, then check toe-in.

**Control valve rebuild** (S6002):

1. Wipe it clean. Two screws and the cap off. Nut off the spool bolt; take off washers, spacer, centering spring, adapter and bushing.
2. Two bolts; part the housing from the sleeve. Push the spool out of the housing's centering-spring end, then the spacer, bushing and seal out of the sleeve end.
3. Sleeve: lube plug out. Pull the spool bolt's head hard against the travel stop, drive out the stop pin, unscrew the stop counterclockwise. Out come bolt, washers, bumper, spring, seat, socket and ball stud.
4. Housing: return port's seat and relief valve; plug, O-ring, spring and reaction valve.
5. Everything oiled with transmission fluid, seals with seal lubricant. The stop is tightened fully, then backed off only as far as the nearest hole.
6. **Ball stud on the same side as the two cylinder ports.** Spool in while turning it, seals eased on over its ends without a nick; it must slide freely.
7. Centering spring nut 90–100 in-lb, then back a quarter turn. Cap screws 72–100 in-lb.

**Assist cylinder** (S6002): two hoses; locknut, nut, washer and insulator at the bracket; cotter and nut at the center link, stud pulled. Seals on the bench: snap ring, scraper, wiper, retainer, seal, insert, seal; new ones in the reverse order. Refitting: inner washer, sleeve and insulator on the rod, pull the rod out to reach the bracket, stud into the link, then outer insulator, washer, nut 18–24 ft-lb, locknut 3–5.

**Filling and bleeding the power steering** (S6002):

1. Fill the reservoir to the cross-hatched part of the dipstick.
2. Idle for about two minutes. Turn slowly from stop to stop several times. Do not hold it against a stop.
3. Again at about 1,000 rpm. Stop, look at all eight connections for leaks, top up.
4. Engine idling, check that the wheel returns from both sides and the pull at the rim is the same each way, 12 lb at most.
5. To flush: return hose into a can, about 2 qt through it.

### Check on the car

- **Everything rated U in the layout**, above all: wheel mounting face and hat depth, upper arm shaft to tower wall, the steering box's place on the rail, the Pitman arm's length, and the cylinder's two ends. A tape measure under the car settles each.
- **The front GT cap over the grease cap.** They only just fit as drawn.
- **Lower arm's true length.** The chart and the owner's measurement cannot both be right.
- **Sway bar.** Ford's GT bar for the 351 was not found; 0.85 in is the Boss 302's.
- **Spring.** The 351W GT's rate, wire and free length, with air conditioning.
- **Counts read from weak evidence:** the spring cover's six screws, the idler bracket's two bolts, the cylinder bracket's two, the ball guide clamp's one.
- **Counts not found:** the lower ball joint's rivets.
- **Thread and wrench sizes:** nearly all.
- **Torque not found:** cylinder stud to center link, valve housing to sleeve, valve sleeve clamp, hose nuts.
- **Export brace.** Whether it shares the shock bracket's three bolts, as some say, or has its own.
- **Which side the idler bracket's bolts enter,** and whether the idler's stud points up or down.

### Sources

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S6001 | Ford car shop manual, volume 1 (chassis), group 2: brakes and front hubs, read from a publisher's sample | Ford publication | 1969 | https://www.forelpublishing.com/demo/Demo10006.pdf |
| S6002 | Ford shop manual, Cougar, Fairlane, Falcon, Montego and Mustang: groups 2 and 3, read page by page from the scan | Ford publication | 1968 | https://www.slideshare.net/slideshow/1968-cougarfairlanefalconmontegomustangshopmanual/38781985 |
| S6003 | Ford car shop manual, volume 1, brake pages, read from a publisher's sample | Ford publication | 1970 | https://www.forelpublishing.com/demo/Demo10007.pdf |
| S6004 | FIA homologation form 1562, Mustang Boss 302, group 2 | Homologation papers supplied by Ford | 1969 | https://historicdb.fia.com/sites/default/files/car_attachment/1589589001/homologation_form_number_1562_group_2.pdf |
| S6005 | AMA specifications, Mustang Boss 302, 1969-1/2, pages 18 to 21 (wheels, brakes, steering, suspension) | Ford publication | 1969 | https://over-drive-magazine.com/wp-content/uploads/2023/11/1969-FORD-Mustang-Boss-302-1-29.pdf |
| S6006 | FIA homologation form 5249, 1969 Mustang 351 fastback, group 1 | Homologation papers supplied by Ford | 1969 | https://historicdb.fia.com/sites/default/files/car_attachment/1649336401/homologation_form_number_5249_group_1.pdf |
| S6007 | Body frame chart, 1970 Mustang | Collision repair chart | 1970 | https://www.boss302.com/framed.php |
| S6008 | Muscle Car Reunion, 1969 Boss 429 | Enthusiast site | 1969 | https://www.musclecarreunion.com/articles/1969-boss-429.html |
| S6010 | Over-Drive magazine, 1969 Ford Mustang fact sheet | Magazine | 1969 | https://over-drive-magazine.com/2023/11/10/1969-ford-mustang-fact-sheet |
| S6011 | FYI Ford forum, front wheel bearing numbers | Forum | 1968–1973 | https://fyi.boardhost.com/viewtopic.php?pid=81947 |
| S6012 | Stangnet, front suspension measurements of a 1970 Mustang | Forum | 1970 | https://stangnet.com/mustang-forums/threads/70-slantroof-question-about-your-mustang-ii-conversion.460377/ |
| S6013 | Daze Cars, upper arm drop and adjustable strut rod pages | Enthusiast site | 1965–1973 | https://dazecars.com/dazed/drop.html |
| S6014 | CJ Pony Parts, AMK front shock and shock tower hardware sets | Retailer catalog | 1967–1970 | https://www.cjponyparts.com/amk-mounting-bolts-front-shock-set-1967-1970/p/F809/ |
| S6015 | Walmart listing, 11/16 in front sway bar bushings | Retailer | 1967–1973 | https://www.walmart.com/ip/967124858 |
| S6016 | 67 Fastback Project, steering system installation | Enthusiast site | 1967 | http://67fastbackproject.blogspot.com/2016/05/steering-system-installation.html |
| S6017 | The Autopian, how the original Mustang's suspension worked | Magazine | 1965–1973 | https://www.theautopian.com/how-the-original-ford-mustangs-suspension-worked-suspension-secrets/ |
