## Fuel, exhaust, brakes, clutch linkage and speed control

What runs under and behind the engine: the fuel tank and its line, the dual exhaust from the manifolds back, the power brake hydraulics and the parking brake, the clutch pedal linkage, and the factory speed control. All of it is drawn in the car's own frame in one model, `mustang_chassis`.

Worth knowing first:

- **There is one muffler, and it lies across the car.** Two pipes joined by an H run back to a resonator each, climb over the axle and meet in a single wide muffler between the axle and the fuel tank. Two pipes leave it, and each ends in a pair of tips.
- **The tank is the trunk floor.** It drops into a hole from above and is held by eleven screws round its rim. There are no straps.
- **The master cylinder's front chamber works the rear brakes**, and the rear chamber the front ones. The brass valve on the left apron keeps the two apart.
- **The speed control's bellows is inside the car**, beside the gas pedal. It pulls on the pedal, not on the carburetor. What sits under the hood is the speed sensor, driven by the speedometer cable.

Not here: the pedals and their bracket (`75-interior.md`); the brake light switch and all wiring (`85-electrical.md`); the hoses at the wheels, the rear parking brake cables and the tubes on the axle (`50-rear-axle.md`, `60-front-end.md`); the exhaust manifolds, fuel pump and carburetor (`20-induction-ignition.md`); the clutch fork (`40-transmission.md`); the gas cap (`70-body.md`).

### Where the sources disagree with the brief

| Subject | Brief | Sources | Drawn |
| --- | --- | --- | --- |
| Exhaust layout | Dual exhaust, muffler arrangement left open | One transverse muffler, H-pipe, two resonators. Ford's sheet for the 1969½ Boss 302 counts three mufflers, the resonators being two of them (S8003); Ford's 1968 drawing shows every piece (S8002); two sellers list it for the 351W (S8020 S8024) | One transverse muffler |
| Exhaust with staggered shocks | Both on the car | The 351W exhaust is sold "without staggered shocks" (S8020). The version that clears them is sold only for the 428 and the Boss (S8021) | Both. The muffler is drawn short (28 in over its necks, where a reproduction's box is 34.9 in, S8031) so that the left shock clears |
| Exhaust tips | Dual tips | A GT has four: a pair each side (S8002 S8005) | Two each side |
| Tank straps | Strap fasteners wanted | No straps before 1971. Eleven screws (S8011) | Eleven screws |
| Speed control with a 4-speed | Fitted | Sold only with a V8 and the automatic (S8005). No stick car was found with it | Fitted. A stick car needs a clutch switch as well as the brake switch, or the engine races when the clutch goes down; nobody fitted one |
| Speed control servo | Firewall or fender | Inside the car, on the toe board beside the gas pedal. The regulator (speed sensor and vacuum valve together) is on the right apron behind the shock tower (S8070) | As the sources |
| Speed sensor in the cable | A separate sensor | The regulator is the sensor: one cable comes in from the transmission, another goes on to the speedometer (S8070 S8073) | As the sources |
| Vacuum dump valve at the brake pedal | Fitted | None in 1969. The brake light circuit opens a relay (S8074; the electrical section agrees). The pedal valve is later Ford practice | Drawn because the brief asks, all of it rated U |
| Linkage to the carburetor | Servo to carburetor | None. The bellows turns a bell crank that pushes the gas pedal's arm; the ordinary throttle cable does the rest (S8070) | As the sources |

### Specifications

| Dim ID | Dimension | Value | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `fuel.capacity` | Fuel tank capacity | 20 gal | A | S8003 S8010 | |
| `fuel.line_diameter` | Fuel line, outside diameter | 0.375 in | B | S8015 | Steel, in two pieces |
| `fuel.hose_diameter` | Fuel hose, inside diameter | 0.375 in | B | S8016 | 5/16 in beyond the pump |
| `fuel.filler_diameter` | Filler pipe and hose, across | 2.25 in | U | — | The clamps open to 2.6 in (S8013) |
| `exhaust.inlet_diameter` | H-pipe diameter | 2.25 in | B | S8022 | 2.5 in on a 1969½ Boss 302 |
| `exhaust.rear_diameter` | Pipes from the resonators back | 2.0 in | B | S8023 | Their front ends are opened out to 2.25 in to slip over the H-pipe |
| `exhaust.stud_projection` | Manifold stud showing below the manifold's flange | 1.69 in | B | S8002 | 1-5/8 to 1-11/16 in, 1968 |
| `exhaust.stud_thread` | Manifold stud, 7/16-14, length overall | 2.25 in | B | S8025 | |
| `exhaust.gap_extension` | Crossover below the transmission extension | 3.0 in | B | S8002 | 2-15/16 to 3-3/16 in, 1968 302 |
| `exhaust.gap_floor` | Over-axle pipe below the floor | 0.75 in | B | S8002 | 1/2 to 1-3/64 in |
| `exhaust.gap_tank` | Tail pipe clamp to the tank's side | 0.94 in | B | S8002 | |
| `exhaust.gap_spring` | Tail pipe clamp to the leaf spring | 0.75 in | B | S8002 | 17/32 to 1-3/64 in |
| `exhaust.gap_valance` | Tips to the valance, even all round | 0.5 in | B | S8002 | 3/8 to 5/8 in; tips level |
| `exhaust.joint_overlap` | Clamp from the end of the pipe | 0.6 in | B | S8002 | 1/2 to 3/4 in |
| `brakes.bore` | Master cylinder bore | 1.0 in | A | S8001 S8003 | |
| `brakes.split` | Fluid displaced to the front brakes, the rest to the rear | 65 percent | A | S8003 | |
| `brakes.line_pressure` | Line pressure at 100 lb on the pedal, 20 in of vacuum | 1000 psi | A | S8003 | |
| `brakes.pedal_ratio` | Brake pedal ratio | 3.0 | A | S8003 | |
| `brakes.push_rod_height` | Booster push rod beyond the master cylinder's seat | 0.99 in | B | S8002 | 0.980–0.995 in; no more than 0.015 in of push on the piston |
| `brakes.fluid_level` | Fluid below the top of the reservoirs | 0.25 in | A | S8001 | |
| `brakes.park.first_notch` | Parking brake pedal for adjusting | First notch | A | S8001 | |
| `brakes.park.breakaway` | Torque to turn a rear wheel with the pedal there | 100 ft-lb | A | S8001 | |
| `brakes.park.hold_notch` | Notch that should hold the car | Third notch | A | S8001 | |
| `clutch.free_travel` | Clutch pedal free travel | 0.94 in | B | S8002 | 3/4 to 1-1/8 in, engine idling; at least 1/2 in at 3000 rpm |
| `clutch.feeler` | Gap set at the release rod's adapter | 0.136 in | B | S8002 | 1968, every engine but the 390 |
| `clutch.upper_rod_length` | Pedal to equalizer bar rod, not adjustable | 12.5 in | B | S8060 | |
| `clutch.lower_rod_length` | Release rod, overall | 7.125 in | B | S8065 | 3/8 in rod |
| `cruise.cable_length` | Throttle cable | 22.71 in | B | S8075 | |
| `cruise.muffler` | Plastic vacuum muffler, long by across | 1.25 x 0.75 in | C | S8072 | In the supply hose, 42.75 in from the intake |

### Layout the model is built on

**Datum: the car's frame.** X = 0 on the centerline, + to the car's left; Y = 0 at the front wheels, + to the rear; Z = 0 on the ground. Almost no position of these parts is published. U rows are estimates fitted to the body, axle and interior sections; C rows are read off Ford's drawings or owners' photographs.

#### Fuel

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `fuel.layout.flange` | Tank rim: X either side; Y front and rear; Z | 16.2; 122.5, 143.8; 17.6 in | U | — |
| `fuel.layout.body` | Tank below the rim: X either side; Y front and rear at the bottom; Z bottom | 14.5; 125.5, 142.0; 9.6 in | U | — |
| `fuel.layout.top` | Ribbed top, highest, Z | 18.6 in | U | — |
| `fuel.layout.sender` | Sender, middle, on the sloping front face, just right of center | -3.0, 123.4, 14.2 in | C | S8002 |
| `fuel.layout.lock_ring` | Lock ring, across | 2.9 in | U | — |
| `fuel.layout.neck` | Filler neck on the tank's top, upright, rear of center | 0, 138.5, 19.2 in | C | S8002 |
| `fuel.layout.filler` | Filler at the tail panel, square to it | 0, 147.3, 26.0 in | U | — |
| `fuel.layout.drain` | Drain plug, bottom of the tank, right front | -10.0, 126.5, 9.6 in | C | S8002 |
| `fuel.layout.pump_inlet` | Fuel pump inlet, left front of the engine (`eng.fuel_pump.layout.inlet`) | 6.8, -9.7, 18.1 in | U | — |

*Tank*: dull gray terne-plated steel, a flat tray with a wide rim seam. Its top is the trunk floor and is stiffened by about a dozen ribs running fore and aft. The lower half has rounded corners and a front face that slopes back as it goes down; the round sender is in that face with one metal pipe and one terminal. A bead of black cord seals the rim to the floor. *Screws*: spaced round the rim, heads up, seen from the trunk. Where each of the eleven goes was not found; space them evenly. *Filler*: a plain pipe from the tail panel curves forward and down through the trunk's rear to a short black rubber hose on the tank's neck. Its flange sits behind the pop-open GT cap on the tail panel, a black gasket between; the cap's four screws go through both. *Line*: bare steel, down the left side the whole way, beside the rear brake tube.

#### Exhaust

Left side; the right is its mirror image, but for the front of the H-pipe.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `exhaust.layout.manifold` | Manifold outlet, left, facing down (`eng.exh.layout.outlet_lh`) | 11.0, 4.6, 16.9 in | U | — |
| `exhaust.layout.crossover` | Crossover of the H: Y, Z; a straight tube from pipe to pipe | 36.0, 6.2 in | U | — |
| `exhaust.layout.joint_front` | H-pipe's rear end and clamp: X, Y, Z | 7.4, 45.0, 6.5 in | U | — |
| `exhaust.layout.resonator` | Resonator: center X; Y front and rear; center Z | 12.0; 59.0, 74.0; 6.2 in | U | — |
| `exhaust.layout.resonator_diameter` | Resonator, across | 3.5 in | U | — |
| `exhaust.layout.hanger_mid` | Hanger behind the resonator, on the inner side of the pipe, clear of the parking brake cable: X, Y; top (the floor's underside) and bottom Z | 10.4, 80.0; 13.15, 7.2 in | U | — |
| `exhaust.layout.muffler_x` | Muffler case, X either side | 11.0 in | U | — |
| `exhaust.layout.muffler_y` | Muffler case, Y front and rear | 114.6, 122.2 in | U | — |
| `exhaust.layout.muffler_z` | Muffler case, center Z; thickness | 12.0; 4.2 in | U | — |
| `exhaust.layout.neck_in` | Inlet neck, the front one on each end of the muffler: X either side, Y, Z | 14.0, 116.6, 12.0 in | U | — |
| `exhaust.layout.neck_out` | Outlet neck, the rear one on each end: X either side, Y, Z | 14.0, 120.2, 12.0 in | U | — |
| `exhaust.layout.joint_tip` | Tail pipe to tip joint and clamp: X, Y, Z | 18.1, 136.5, 13.6 in | U | — |
| `exhaust.layout.tips` | Tip ends: two on each side, X; Y; Z (`70-body.md` has the cut-outs) | 17.0 and 19.4; 147.0; 13.8 in | U | — |
| `exhaust.layout.tip_diameter` | Each tip, across | 2.0 in | U | — |
| `exhaust.layout.hook` | Rear hanger, J-hook on the pipe: X, Y, Z | 18.1, 138.5, 15.4 in | U | — |
| `exhaust.layout.bracket_rear` | Rear bracket, on the inner face of the rail, ahead of the spring's shackle: X, Y, Z | 20.0, 135.0, 17.0 in | U | — |

*H-pipe*: one welded piece, dull aluminum-gray steel. Each side has a two-hole cast flange, loose on the pipe behind a flared end that seats on a ring gasket. **The two sides differ at the front.** The left pipe drops between the block and the steering gear and passes over the center link and the Pitman arm, then between the bellhousing and the gear's sector shaft; the right one stays high beside the starter, over the idler arm's bracket, and drops behind the starter. Both then run under the transmission crossmember and close in on either side of the transmission's tail. *Resonators*: plain long cans, hardly fatter than the pipe, welded into it; the hanger tab is welded on just behind. *Muffler*: an oval can lying crosswise, seams at its ends, two short necks out of each end: front ones in, rear ones out. *Tips*: each side a short Y with two straight outlets side by side, bright chrome, cut square, level, showing about 3 in past the valance. *Mid hanger*: a metal plate on the floor under the rear seat, a loop of rubber and fabric, a metal tail with two holes. *Rear hanger*: an angle bracket on the rail, a square rubber block under it with the hook of a J-shaped strap through it; the strap's other end is a ring clamp round the tip's neck. *Clamps*: a U-bolt and a stamped saddle, two nuts, legs pointing down; those at the muffler's necks lie on their sides so the nuts face forward and back.

#### Brakes

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `brakes.layout.booster_axis` | Booster and master cylinder axis, parallel to Y: X, Z | 12.8, 25.2 in | U | — |
| `brakes.layout.booster_y` | Booster shell, Y front and rear; its bracket reaches the firewall at 18.2 | 12.0, 16.8 in | U | — |
| `brakes.layout.booster_diameter` | Booster shell, across | 7.5 in | C | S8040 |
| `brakes.layout.booster_plate` | Booster bracket's plate at the firewall: wide, tall | 6.0, 6.5 in | U | — |
| `brakes.layout.cylinder_y` | Master cylinder, Y front and rear | 4.5, 12.0 in | U | — |
| `brakes.layout.cylinder_size` | Master cylinder: reservoir wide, long, tall above the axis | 2.9, 6.0, 2.6 in | U | — |
| `brakes.layout.port_front` | Front outlet (rear brakes), left side of the cylinder | 14.2, 6.2, 24.9 in | C | S8001 |
| `brakes.layout.port_rear` | Rear outlet (front brakes), left side of the cylinder | 14.2, 9.4, 24.9 in | C | S8001 |
| `brakes.layout.check_valve` | Check valve, front face of the booster, high and toward the fender | 14.6, 12.8, 27.9 in | C | S8001 |
| `brakes.layout.push_rod` | Push rod: firewall end; pedal pin (`cabin.layout.brake_pin`) | 12.8, 18.2, 25.2; 12.3, 24.9, 23.6 in | U | — |
| `brakes.layout.block` | Pressure differential valve, middle; its length lies along Y | 18.6, 13.0, 21.2 in | U | — |
| `brakes.layout.block_length` | Valve body: long; bar across; each boss, tall | 4.2; 0.75; 1.1 in | U | — |
| `brakes.layout.block_bosses` | Bosses, Y, front to rear: front brakes, switch, from the proportioning valve, to it | 11.4, 12.4, 13.4, 14.6 in | C | S8001 |
| `brakes.layout.prop_valve` | Proportioning valve, upper front end; lower rear end; 0.9 in across | 17.7, 11.9, 19.8; 17.7, 13.5, 18.2 in | C | S8001 |
| `brakes.layout.tube_diameter` | Brake tubes, outside diameter | 0.1875 in | U | — |
| `brakes.layout.hose_front` | Front hoses' blocks under the aprons (`faxle.layout.hose_block_*`, `60-front-end.md`), X either side; the tube comes down into the top | 17.6, 8.2, 17.0 in | U | — |
| `brakes.layout.hose_rear` | Rear hose's body end (`50-rear-axle.md`) | 10.0, 100.0, 21.0 in | U | — |

*Booster*: a Bendix with two diaphragms in tandem, so it is long for its width: a smooth round can with a crimped seam round the middle and a vacuum nipple in a rubber grommet on its front face. Semi-gloss black as drawn. Three bent legs carry it off a flat triangular plate on the firewall. *Master cylinder*: gray cast iron, one casting. Two reservoirs in line under one steel lid held by a single wire bail that swings over it; the rear reservoir, for the front discs, is the larger. Both tubes come out of the left (fender) side low down. *Valve on the apron*: a square brass bar with three bosses up and three down, a hex plug in its rear end and a fat hex valve (the pressure impulse valve) at its front inlet; a white plastic switch stands in the middle. It sits on a stamped bracket with two studs that go out through the apron; the nuts are on the wheel side. The proportioning valve, a small brass cylinder, hangs at a slant under it in a loop of the same bracket.

Which tube goes where, all from Ford's 1969 drawings (S8001):

| Port | Tube | Goes to |
| --- | --- | --- |
| Master cylinder, **rear** outlet | `brakes.line_mc_2` | Valve, front boss, top, through the impulse valve |
| Master cylinder, **front** outlet | `brakes.line_mc_1` | Valve, rear boss, top |
| Valve, front end | `brakes.line_front_lh` | Left front hose |
| Valve, front boss, bottom | `brakes.line_front_rh` | Right front hose |
| Valve, rear boss, bottom | `brakes.line_prop_in` | Proportioning valve, lower end |
| Proportioning valve, upper end | `brakes.line_prop_out` | Valve, third boss, top |
| Valve, third boss, bottom | `brakes.line_rear` | Rear hose |

Inside the valve a loose piston floats between the two circuits. Lose pressure in one and the other pushes the piston over: a ramp on it lifts the switch's plunger, and the BRAKE lamp lights. With the front circuit lost the piston also lets the rear brakes past the proportioning valve.

#### Parking brake

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `brakes.layout.park_pivot` | Pedal pivot, along X; low enough for the wiring that comes down the kick panel to pass over the control | 24.5, 22.6, 25.2 in | U | — |
| `brakes.layout.park_pad` | Pad, released | 22.6, 27.0, 18.5 in | U | — |
| `brakes.layout.park_swing` | Pedal, released to fully on, about +X | -36 deg | U | — |
| `brakes.layout.park_cable` | Front cable travel, fully on | 2.4 in | U | — |
| `brakes.layout.park_bracket` | Body bracket where the front cable's housing ends, behind the transmission crossmember's end | 11.6, 34.3, 7.75 in | C | S8001 |
| `brakes.layout.park_equalizer` | Equalizer, released | 9.6, 41.0, 8.0 in | C | S8001 |
| `brakes.layout.park_connector` | Connector where the two rear cables join | 0, 41.2, 8.0 in | C | S8001 |
| `brakes.layout.park_link` | Link on the right: floor end; hooked end | -10.0, 32.5, 8.6; -9.4, 41.5, 8.0 in | C | S8001 |
| `brakes.layout.park_rail_bracket` | Rear cables' brackets, X either side (`50-rear-axle.md`) | 14.0, 84.0, 8.4 in | U | — |

*Control*: a stamped steel box on the left kick panel with a curved arm, a small ribbed rubber pad and a pull handle on its rear edge. *How the cables run*: the front cable drops from the box through the floor into the hollow of the body's side member, comes out of holes in its inner wall **under the fuel line**, and ends at a bracket, a long return spring and the **equalizer**. The left rear cable comes forward to the equalizer, goes round its groove, and crosses the car under the transmission, centered in the gap behind the H-pipe's crossover. There a small channel-shaped **connector** joins its ball end to the right cable's, which turns back round the **link**'s hook and runs to the right wheel. One pull therefore tightens both. The rear axle section draws both rear cables, as far as the equalizer and the connector.

#### Clutch linkage

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `clutch.layout.pedal_pin` | Pedal pin (`cabin.layout.clutch_pin`) | 16.8, 25.4, 24.3 in | U | — |
| `clutch.layout.firewall` | Where the upper rod goes through the firewall | 16.6, 18.2, 23.2 in | U | — |
| `clutch.layout.arm_top` | Upper rod's lower end, the hole in the long arm | 16.4, 12.72, 22.39 in | U | — |
| `clutch.layout.bar_axis` | Equalizer bar's axis, along X: Y, Z. Between the steering gear's cover below, the block's deck and head bolts above, the sector adjuster in front | 10.1, 18.5 in | U | — |
| `clutch.layout.bar_inner` | Bar's inner end, on the stud in the side of the block's deck, X | 8.9 in | U | — |
| `clutch.layout.bar_outer` | Bar's outer end, on the bracket on top of the rail, X | 13.5 in | U | — |
| `clutch.layout.bar_diameter` | Bar, across | 1.0 in | U | — |
| `clutch.layout.arm_long` | Long arm, along its curve | 8.4 in | C | S8061 |
| `clutch.layout.arm_long_square` | Long arm, hole to the bar's axis, measured square to it | 4.69 in | U | — |
| `clutch.layout.arm_short` | Short arm, hole to the bar's axis | 3.42 in | U | — |
| `clutch.layout.trunnion` | Short arm's hole, 10 degrees behind straight down from the bar, between the block's rear corner and the steering gear, where the release rod's trunnion sits (on the arm's inner side). Placed so that the swivel keeps pace with the fork's end over the stroke | 8.97, 10.69, 15.13 in | U | — |
| `clutch.layout.fork_end` | Outer end of the clutch fork (`40-transmission.md`, turned into the car's frame) | 10.0, 16.4, 14.5 in | U | — |

*Equalizer bar*: a short thick black tube lying across the car behind the left exhaust manifold, just above the steering gear, between the block and a bracket on the left rail. The short arm is welded near its inner end and hangs straight down; the long one starts outboard of it and sweeps up, back and outward over the rail, to clear the brake booster. *Upper rod*: a plain rod with both ends bent square, through a rubber boot in the firewall; a hairpin clip and plastic bushing at each end. *Release rod*: threaded, through a swivel block (the trunnion) in the short arm, two nuts on it, a rounded adapter on its rear end in the fork's pocket. *Springs*: a small one pulls the fork forward to the short arm; another pulls the long arm's top back.

#### Speed control

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `cruise.layout.regulator` | Regulator, middle, on the right apron behind the tower | -19.0, 10.8, 25.5 in | C | S8070 |
| `cruise.layout.regulator_size` | Regulator: long, wide, tall | 5.0, 3.0, 4.0 in | C | S8070 |
| `cruise.layout.bellows` | Bellows: middle of its base | 3.2, 21.6, 20.5 in | C | S8070 |
| `cruise.layout.bellows_size` | Bellows: across; tall when relaxed | 4.0; 4.5 in | U | — |
| `cruise.layout.bellows_stroke` | Bellows, shortens by | 1.3 in | U | — |
| `cruise.layout.crank_axis` | Bell crank's pivot, along X from 3.2 to 6.5: Y, Z | 19.9, 26.4 in | U | — |
| `cruise.layout.crank_arm` | Crank's driven arm, toward the rear; its loop arm, up | 1.7; 1.6 in | U | — |
| `cruise.layout.crank_swing` | Crank, idle to full pull, about +X | -50 deg | U | — |
| `cruise.layout.gas_arm` | Top of the gas pedal's arm, above its pivot, where the throttle cable hooks on | 7.0, 20.2, 28.5 in | U | — |
| `cruise.layout.cable_wall` | Throttle cable through the firewall | 7.0, 18.2, 28.6 in | U | — |
| `cruise.layout.cable_carb` | Throttle cable's carburetor end (`eng.carb.layout.throttle_stud`) | 3.2, 1.5, 30.4 in | U | — |
| `cruise.layout.hose_wall` | Servo hose through the firewall | 0.5, 18.2, 25.0 in | U | — |
| `cruise.layout.speedo_wall` | Upper speedometer cable through the firewall | -2.5, 18.2, 29.9 in | U | — |
| `cruise.layout.dump_valve` | Dump valve, middle: behind the brake arm, on a strap from the pedal support's right plate, plunger forward against the arm | 11.85, 26.8, 24.6 in | U | — |

*Regulator*: a gray die-cast box the size of a fist. Two speedometer cable fittings side by side on its rear face, one hex and one knurled; a foam filter under a gold cap; two small relays on the bracket beside it; two vacuum hoses and a wire plug. *Bellows*: a ribbed black rubber cylinder standing on end, hose into its base, a thin rod clipped to its top. *Crank*: a bent wire U in a two-eared bracket on the firewall; one end is pulled down by the rod, the other, a loop, leans on the front of the gas pedal's arm near its top. The pedal can always be pressed further than the crank pushes it.

How it runs, for the simulator: above about 25 mph the driver pulls the dash switch on and taps the button. The regulator's governor, turned by the speedometer cable, opens or bleeds a vacuum valve. More vacuum: the bellows shortens, the rod comes down, the crank turns, the pedal arm's top goes back, the cable opens the throttle. Brake: the relay drops out and the regulator lets air in; with the dump valve drawn, the pedal leaves its plunger and air rushes in there too. The bellows springs back in under half a second.

#### Routes

Points in order along each tube, cable or pipe's center line; join them with smooth bends (3 in radius for pipes, 0.75 in for tubes). X, Y, Z in inches. All U except where the text above cites a drawing.

| Route | X | Y | Z |
| --- | --- | --- | --- |
| `exhaust.inlet_pipe`, left half | 11 | 4.6 | 16.9 |
| `exhaust.inlet_pipe`, left half | 11 | 4.6 | 14.8 |
| `exhaust.inlet_pipe`, left half | 10 | 5.9 | 13.6 |
| `exhaust.inlet_pipe`, left half | 8.5 | 7.4 | 12.9 |
| `exhaust.inlet_pipe`, left half, between the oil pan and the steering gear, over the center link | 7.9 | 9.2 | 12.7 |
| `exhaust.inlet_pipe`, left half, over the Pitman arm, which swings under it | 8.1 | 10.3 | 12.7 |
| `exhaust.inlet_pipe`, left half | 8.8 | 11.2 | 12.4 |
| `exhaust.inlet_pipe`, left half, between the bellhousing and the steering gear's sector shaft | 9.05 | 12.5 | 12.3 |
| `exhaust.inlet_pipe`, left half | 9.4 | 13.4 | 11.7 |
| `exhaust.inlet_pipe`, left half | 9.5 | 15 | 10.6 |
| `exhaust.inlet_pipe`, left half | 9.4 | 16.8 | 9.4 |
| `exhaust.inlet_pipe`, left half | 9.3 | 19.5 | 7.8 |
| `exhaust.inlet_pipe`, left half | 8.2 | 23.5 | 6.6 |
| `exhaust.inlet_pipe`, left half, under the transmission crossmember's arch | 5.4 | 28.5 | 6.3 |
| `exhaust.inlet_pipe`, left half | 5.4 | 34 | 6.3 |
| `exhaust.inlet_pipe`, left half | 6.6 | 39 | 6.4 |
| `exhaust.inlet_pipe`, left half | 7.4 | 45 | 6.5 |
| `exhaust.inlet_pipe`, right half | -11 | 4.6 | 16.9 |
| `exhaust.inlet_pipe`, right half | -11 | 4.6 | 15.1 |
| `exhaust.inlet_pipe`, right half | -10.4 | 6.3 | 14.5 |
| `exhaust.inlet_pipe`, right half, between the starter and the idler arm's bracket, above the idler arm and center link | -10.2 | 9.5 | 14.6 |
| `exhaust.inlet_pipe`, right half, over the idler bracket | -10.2 | 12.2 | 14.8 |
| `exhaust.inlet_pipe`, right half | -10.2 | 14.6 | 14.2 |
| `exhaust.inlet_pipe`, right half, down behind the starter, under the toe board | -10.2 | 17.5 | 12 |
| `exhaust.inlet_pipe`, right half | -10 | 20.5 | 9 |
| `exhaust.inlet_pipe`, right half | -9.2 | 23.5 | 7 |
| `exhaust.inlet_pipe`, right half | -7 | 26.5 | 6.4 |
| `exhaust.inlet_pipe`, right half | -5.4 | 28.5 | 6.3 |
| `exhaust.inlet_pipe`, right half | -5.4 | 34 | 6.3 |
| `exhaust.inlet_pipe`, right half | -6.6 | 39 | 6.4 |
| `exhaust.inlet_pipe`, right half | -7.4 | 45 | 6.5 |
| `exhaust.resonator_lh` | 7.4 | 45.0 | 6.5 |
| `exhaust.resonator_lh` | 9.2 | 51.0 | 6.4 |
| `exhaust.resonator_lh` | 12.0 | 58.0 | 6.2 |
| `exhaust.resonator_lh` | 12.0 | 75.0 | 6.2 |
| `exhaust.resonator_lh` | 12.0 | 86.0 | 9.0 |
| `exhaust.resonator_lh` | 13.0 | 95.0 | 14.0 |
| `exhaust.resonator_lh` | 14.0 | 102.0 | 18.4 |
| `exhaust.resonator_lh` | 14.5 | 109.0 | 19.0 |
| `exhaust.resonator_lh` | 15.2 | 112.8 | 16.2 |
| `exhaust.resonator_lh` | 16.0 | 116.6 | 12.0 |
| `exhaust.resonator_lh` | 14.0 | 116.6 | 12.0 |
| `exhaust.outlet_pipe_lh` | 14.0 | 120.2 | 12.0 |
| `exhaust.outlet_pipe_lh` | 16.4 | 120.4 | 12.0 |
| `exhaust.outlet_pipe_lh` | 18.0 | 124.5 | 12.8 |
| `exhaust.outlet_pipe_lh` | 18.1 | 136.5 | 13.6 |
| `fuel.tank_hose` | -2.8 | 123.2 | 14.9 |
| `fuel.tank_hose` | -1.4 | 122.4 | 16.1 |
| `fuel.tank_hose` | 1.2 | 122.0 | 16.2 |
| `fuel.line_rear` | 0.4 | 122.0 | 16.2 |
| `fuel.line_rear` | 12.0 | 121.6 | 16.6 |
| `fuel.line_rear` | 15.2 | 118.0 | 18.3 |
| `fuel.line_rear` | 15.6 | 113.0 | 20.3 |
| `fuel.line_rear` | 16.9 | 108.0 | 20.0 |
| `fuel.line_rear` | 16.9 | 103.0 | 18.4 |
| `fuel.line_rear` | 16.8 | 96.0 | 14.6 |
| `fuel.line_rear` | 16.7 | 88.0 | 9.9 |
| `fuel.line_rear` | 16.7 | 80.0 | 8.1 |
| `fuel.line_rear` | 16.2 | 72.0 | 7.9 |
| `fuel.line_rear` | 14.4 | 56.0 | 7.9 |
| `fuel.line_rear` | 13.6 | 50.0 | 7.9 |
| `fuel.line_front` | 13.6 | 50.0 | 7.9 |
| `fuel.line_front` | 13.1 | 42.0 | 7.9 |
| `fuel.line_front`, on the inner wall of the rail | 12.9 | 36.0 | 8.0 |
| `fuel.line_front` | 12.9 | 27.0 | 8.0 |
| `fuel.line_front` | 12.9 | 22.0 | 9.2 |
| `fuel.line_front` | 12.9 | 18.6 | 10.6 |
| `fuel.line_front`, under the rail, to the wheel's side of it, behind the steering cylinder's bracket | 13.1 | 16.0 | 11.0 |
| `fuel.line_front` | 15.2 | 14.4 | 11.2 |
| `fuel.line_front` | 17.3 | 12.8 | 11.8 |
| `fuel.line_front` | 17.3 | 11.0 | 11.95 |
| `fuel.line_front` | 17.2 | -5.5 | 12.5 |
| `fuel.line_front`, back under the rail, behind the sway bar | 16.4 | -7.6 | 12.4 |
| `fuel.line_front` | 13.0 | -8.2 | 12.4 |
| `fuel.line_front` | 12.4 | -8.4 | 13.4 |
| `fuel.line_front` | 12.4 | -8.5 | 14.8 |
| `fuel.pump_hose` | 12.4 | -8.5 | 14.0 |
| `fuel.pump_hose` | 12.4 | -8.6 | 15.0 |
| `fuel.pump_hose`, ahead of the oil filter, under the power steering pump | 12.0 | -10.0 | 15.9 |
| `fuel.pump_hose` | 10.4 | -11.1 | 16.6 |
| `fuel.pump_hose` | 8.4 | -10.9 | 17.6 |
| `fuel.pump_hose` | 7.6 | -10.0 | 18.15 |
| `fuel.pump_hose`, onto the pump's inlet, which points to the left | 6.95 | -9.7 | 18.2 |
| `brakes.line_mc_1` | 14.2 | 6.2 | 24.9 |
| `brakes.line_mc_1` | 15.6 | 6.2 | 24.9 |
| `brakes.line_mc_1` | 16.6 | 8.6 | 24.5 |
| `brakes.line_mc_1` | 17.9 | 11.2 | 24.2 |
| `brakes.line_mc_1` | 18.5 | 13.8 | 23.9 |
| `brakes.line_mc_1` | 18.6 | 14.6 | 23.4 |
| `brakes.line_mc_1` | 18.6 | 14.6 | 22.0 |
| `brakes.line_mc_2` | 14.2 | 9.4 | 24.9 |
| `brakes.line_mc_2` | 15.2 | 9.4 | 24.9 |
| `brakes.line_mc_2` | 16.6 | 9.6 | 24.9 |
| `brakes.line_mc_2` | 18.3 | 10.6 | 24.8 |
| `brakes.line_mc_2` | 18.6 | 11.4 | 24.4 |
| `brakes.line_mc_2` | 18.6 | 11.4 | 22.9 |
| `brakes.line_prop_in` | 18.6 | 14.6 | 20.4 |
| `brakes.line_prop_in` | 18.5 | 14.7 | 19.8 |
| `brakes.line_prop_in` | 17.9 | 14.9 | 19.2 |
| `brakes.line_prop_in` | 17.7 | 14.9 | 17.5 |
| `brakes.line_prop_in` | 17.7 | 14.4 | 17.3 |
| `brakes.line_prop_in` | 17.7 | 13.5 | 18.2 |
| `brakes.line_prop_out` | 17.7 | 11.9 | 19.8 |
| `brakes.line_prop_out` | 17.7 | 11.2 | 20.5 |
| `brakes.line_prop_out` | 17.6 | 10.9 | 21.2 |
| `brakes.line_prop_out` | 17.7 | 11.4 | 22.4 |
| `brakes.line_prop_out` | 18.2 | 12.9 | 22.9 |
| `brakes.line_prop_out` | 18.6 | 13.4 | 22.8 |
| `brakes.line_prop_out` | 18.6 | 13.4 | 22.0 |
| `brakes.line_front_lh` | 18.6 | 10.9 | 21.2 |
| `brakes.line_front_lh` | 18.6 | 9.9 | 21.2 |
| `brakes.line_front_lh`, clip, by the valve | 18 | 9.3 | 20.15 |
| `brakes.line_front_lh` | 16.83 | 8.2 | 18.61 |
| `brakes.line_front_lh`, out through the apron in a grommet | 17.2 | 8.2 | 18.39 |
| `brakes.line_front_lh` | 17.6 | 8.2 | 18.15 |
| `brakes.line_front_lh`, down into the hose's block under the apron | 17.6 | 8.2 | 17.45 |
| `brakes.line_front_rh` | 18.6 | 11.4 | 20.4 |
| `brakes.line_front_rh` | 18.6 | 11.4 | 19.4 |
| `brakes.line_front_rh` | 18.5 | 13.0 | 18.8 |
| `brakes.line_front_rh` | 18.6 | 15.4 | 19.0 |
| `brakes.line_front_rh` | 18.4 | 17.3 | 20.0 |
| `brakes.line_front_rh` | 18.3 | 17.85 | 21.5 |
| `brakes.line_front_rh`, up the firewall | 18.3 | 17.85 | 29.6 |
| `brakes.line_front_rh`, across the firewall under the cowl: one clip at X 12, one at X -17.5 | 17.6 | 18.0 | 30.8 |
| `brakes.line_front_rh` | -18.5 | 18.0 | 30.8 |
| `brakes.line_front_rh` | -20.1 | 17.55 | 30.5 |
| `brakes.line_front_rh`, down the firewall between the heater blower and the A/C vacuum tank, outboard of the speed control wiring | -20.1 | 17.55 | 21.6 |
| `brakes.line_front_rh`, under the A/C vacuum hose | -20.4 | 16.6 | 21.15 |
| `brakes.line_front_rh`, forward over the apron | -21.0 | 15.1 | 21.15 |
| `brakes.line_front_rh`, clip | -20.4 | 13.0 | 21.25 |
| `brakes.line_front_rh`, under the speed control regulator | -19.5 | 11.0 | 21.5 |
| `brakes.line_front_rh`, clip | -18.6 | 9.6 | 21.5 |
| `brakes.line_front_rh` | -16.83 | 8.2 | 18.61 |
| `brakes.line_front_rh`, out through the apron in a grommet | -17.2 | 8.2 | 18.39 |
| `brakes.line_front_rh` | -17.6 | 8.2 | 18.15 |
| `brakes.line_front_rh`, down into the hose's block under the apron | -17.6 | 8.2 | 17.45 |
| `brakes.line_rear` | 18.6 | 13.4 | 20.4 |
| `brakes.line_rear` | 18.5 | 13.5 | 19.9 |
| `brakes.line_rear` | 16.6 | 14.0 | 19.9 |
| `brakes.line_rear` | 16.4 | 15.4 | 18.2 |
| `brakes.line_rear`, over the rail | 16.0 | 16.6 | 16.9 |
| `brakes.line_rear` | 14.4 | 17.3 | 16.3 |
| `brakes.line_rear`, clip on the rail's inner wall | 12.8 | 17.5 | 14.9 |
| `brakes.line_rear` | 12.4 | 18.4 | 11.6 |
| `brakes.line_rear` | 12.4 | 22.0 | 9.2 |
| `brakes.line_rear` | 12.4 | 27.0 | 8.0 |
| `brakes.line_rear`, clipped to the fuel line at Y 34, 48, 62 and 90 | 12.4 | 36.0 | 8.0 |
| `brakes.line_rear` | 12.6 | 42.0 | 7.9 |
| `brakes.line_rear` | 13.1 | 50.0 | 7.9 |
| `brakes.line_rear` | 13.9 | 56.0 | 7.9 |
| `brakes.line_rear` | 15.7 | 72.0 | 7.9 |
| `brakes.line_rear` | 16.2 | 80.0 | 8.1 |
| `brakes.line_rear` | 16.2 | 88.0 | 10.0 |
| `brakes.line_rear` | 15.6 | 95.0 | 15.2 |
| `brakes.line_rear` | 13.5 | 99.0 | 20.8 |
| `brakes.line_rear` | 10.4 | 100.0 | 22.0 |
| `brakes.line_rear` | 10.0 | 100.0 | 21.1 |
| `brakes.vacuum_hose`, from the left outlet of the fitting at the rear of the intake | 1.35 | 9.2 | 27.85 |
| `brakes.vacuum_hose` | 2.4 | 9.4 | 28.1 |
| `brakes.vacuum_hose` | 3.4 | 11.0 | 29.2 |
| `brakes.vacuum_hose` | 5.0 | 12.8 | 29.9 |
| `brakes.vacuum_hose` | 8.0 | 13.4 | 30.0 |
| `brakes.vacuum_hose` | 13.0 | 11.4 | 30.0 |
| `brakes.vacuum_hose` | 14.6 | 9.8 | 29.3 |
| `brakes.vacuum_hose`, check valve | 14.6 | 11.6 | 28.5 |
| `brakes.park.cable_front` | 24.0 | 21.2 | 23.2 |
| `brakes.park.cable_front`, behind the flashers' wires | 23.95 | 21.1 | 20.5 |
| `brakes.park.cable_front` | 23.4 | 21.2 | 17.2 |
| `brakes.park.cable_front` | 22.75 | 21.3 | 15 |
| `brakes.park.cable_front`, straight down through the carpet and the floor, in a grommet | 22.6 | 21.3 | 13.4 |
| `brakes.park.cable_front` | 22.3 | 21.4 | 11.6 |
| `brakes.park.cable_front` | 20.5 | 21.8 | 10.4 |
| `brakes.park.cable_front`, into the side member | 18.2 | 24.0 | 7.9 |
| `brakes.park.cable_front`, out of its inner wall, under the fuel line | 13.2 | 28.4 | 7.4 |
| `brakes.park.cable_front`, past the end of the transmission crossmember | 11.7 | 31.0 | 7.45 |
| `brakes.park.cable_front`, housing ends at the bracket | 11.6 | 34.3 | 7.75 |
| `brakes.park.cable_front`, equalizer | 9.6 | 41.0 | 8.0 |
| `cruise.speedo_cable_lower`, from the transmission's left side | 3.05 | 29.6 | 12.2 |
| `cruise.speedo_cable_lower` | 4.0 | 29.6 | 12.25 |
| `cruise.speedo_cable_lower`, forward along the tunnel's wall, under the shift rods | 5.6 | 28.8 | 12.35 |
| `cruise.speedo_cable_lower` | 5.9 | 26.0 | 12.5 |
| `cruise.speedo_cable_lower` | 6.2 | 23.0 | 13.0 |
| `cruise.speedo_cable_lower` | 6.9 | 20.5 | 14.2 |
| `cruise.speedo_cable_lower`, out of the tunnel, over the clutch fork | 7.2 | 18.6 | 15.6 |
| `cruise.speedo_cable_lower` | 7.3 | 17.75 | 17.6 |
| `cruise.speedo_cable_lower`, up the firewall | 7.3 | 17.6 | 20.5 |
| `cruise.speedo_cable_lower` | 5.5 | 17.1 | 24.4 |
| `cruise.speedo_cable_lower`, across the firewall | 3.0 | 16.9 | 25.0 |
| `cruise.speedo_cable_lower` | -6.0 | 16.9 | 25.0 |
| `cruise.speedo_cable_lower` | -11.5 | 16.9 | 25.0 |
| `cruise.speedo_cable_lower`, inboard of the heater blower | -12.8 | 15.5 | 24.9 |
| `cruise.speedo_cable_lower` | -13.5 | 12.8 | 24.8 |
| `cruise.speedo_cable_lower` | -15.5 | 10.0 | 24.7 |
| `cruise.speedo_cable_lower`, into the regulator's inner face | -16.8 | 9.4 | 24.6 |
| `cruise.speedo_cable_upper`, from the regulator's inner face | -16.8 | 9.4 | 26.2 |
| `cruise.speedo_cable_upper` | -15.0 | 11.6 | 29.4 |
| `cruise.speedo_cable_upper`, over the heater hoses | -12.0 | 13.6 | 30.4 |
| `cruise.speedo_cable_upper` | -7.0 | 14.2 | 30.45 |
| `cruise.speedo_cable_upper` | -4.6 | 15.2 | 30.35 |
| `cruise.speedo_cable_upper` | -3.2 | 16.6 | 30.15 |
| `cruise.speedo_cable_upper` | -2.5 | 17.9 | 29.95 |
| `cruise.speedo_cable_upper`, through the firewall | -2.5 | 18.2 | 29.9 |
| `cruise.speedo_cable_upper`, over an A/C vacuum hose | -2.2 | 19.2 | 30 |
| `cruise.speedo_cable_upper`, under the gauge feed wiring | -1 | 22.5 | 28.9 |
| `cruise.speedo_cable_upper` | 3 | 25.4 | 29.3 |
| `cruise.speedo_cable_upper`, behind the wiper motor | 6.2 | 26.1 | 29.65 |
| `cruise.speedo_cable_upper` | 8.2 | 26.5 | 29.85 |
| `cruise.speedo_cable_upper`, under the cowl's floor, over the pedal support | 10.2 | 26.9 | 29.95 |
| `cruise.speedo_cable_upper` | 12 | 27.5 | 29.95 |
| `cruise.speedo_cable_upper`, ahead of the pedal support's brace | 16.7 | 28.4 | 29.95 |
| `cruise.speedo_cable_upper` | 17.85 | 30.4 | 30.05 |
| `cruise.speedo_cable_upper`, up over the dash wiring | 18.05 | 31.5 | 30.65 |
| `cruise.speedo_cable_upper` | 18.05 | 33.4 | 31.5 |
| `cruise.speedo_cable_upper`, behind the speedometer | 18.05 | 35.0 | 31.6 |
| `cruise.throttle_cable`, its housing's end, in a clip behind the carburetor | 3.5 | 4.6 | 30.25 |
| `cruise.throttle_cable` | 3.9 | 6.6 | 30.2 |
| `cruise.throttle_cable` | 5.2 | 10.0 | 30.5 |
| `cruise.throttle_cable` | 6.6 | 13.6 | 29.8 |
| `cruise.throttle_cable` | 7.0 | 16.0 | 28.65 |
| `cruise.throttle_cable`, through the firewall | 7.0 | 18.9 | 28.55 |
| `cruise.hose_supply_1`, from a tee in the booster's vacuum hose | 2.4 | 9.75 | 28.1 |
| `cruise.hose_supply_1` | 2.1 | 10.9 | 27.6 |
| `cruise.hose_supply_1`, under the A/C vacuum hose | 0.0 | 11.7 | 27.4 |
| `cruise.hose_supply_1` | -4.0 | 12.6 | 27.4 |
| `cruise.hose_supply_1`, behind the valve cover, under the heater hoses | -8.0 | 12.75 | 27.5 |
| `cruise.hose_supply_1`, ends at the vacuum muffler | -12.0 | 12.85 | 27.5 |
| `cruise.hose_supply_2` | -13.3 | 12.85 | 27.5 |
| `cruise.hose_supply_2` | -15.8 | 12.6 | 27.3 |
| `cruise.hose_supply_2`, into the regulator's inner face | -16.8 | 12.2 | 26.9 |
| `cruise.hose_servo`, from the regulator's inner face | -16.8 | 12.9 | 26.0 |
| `cruise.hose_servo` | -15.5 | 13.4 | 26.2 |
| `cruise.hose_servo` | -11.0 | 13.5 | 26.4 |
| `cruise.hose_servo` | -4.0 | 14.2 | 26.5 |
| `cruise.hose_servo` | -0.8 | 16.2 | 25.9 |
| `cruise.hose_servo`, through the firewall | 0.5 | 18.2 | 25.0 |
| `cruise.hose_servo` | 1.6 | 19.4 | 21.4 |
| `cruise.hose_servo` | 2.0 | 21.4 | 20.15 |
| `cruise.hose_servo`, into the bellows' base | 3.2 | 21.6 | 20.5 |
| `cruise.hose_dump`, teed into the servo hose under the bellows | 2.0 | 21.4 | 20.15 |
| `cruise.hose_dump`, out under the edge of the bellows' shelf | 3.4 | 23.9 | 20.15 |
| `cruise.hose_dump` | 5.0 | 24.4 | 20.6 |
| `cruise.hose_dump` | 9.6 | 22.4 | 22.3 |
| `cruise.hose_dump`, beside the brake arm, inboard of the pedal support | 10.7 | 23.8 | 22.8 |
| `cruise.hose_dump` | 10.75 | 26.3 | 23 |
| `cruise.hose_dump`, under the stop lamp wires | 10.9 | 27.8 | 23.15 |
| `cruise.hose_dump` | 11.25 | 28.9 | 23.8 |
| `cruise.hose_dump` | 11.85 | 28.75 | 24.6 |
| `cruise.hose_dump`, onto the valve's back | 11.85 | 27.95 | 24.6 |

#### What moves

| Moves | About or along | How | Conf |
| --- | --- | --- | --- |
| `brakes.push_rod` | Follows the pedal pin | The pedal's -8.5 degrees moves the pin 0.45 in forward. Rod, and both master cylinder pistons, go with it | U |
| `brakes.park.pedal.arm` | `brakes.layout.park_pivot`, X axis | 0 to -36 degrees. First notch near -4, third near -12 | U |
| `brakes.park.pedal.release` | Straight back, +Y | 0.8 in | U |
| `brakes.park.equalizer`, spring seat | Along the front cable, forward | 2.4 in with the pedal down, squeezing the return spring between seat and bracket | U |
| `brakes.park.connector`, `brakes.park.link` | Toward the equalizer, +X | 0.6 in; the link's hooked end swings with it | U |
| `clutch.upper_rod` | Follows the clutch pin | 1.4 in forward for the pedal's -25 degrees | U |
| `clutch.equalizer` | `clutch.layout.bar_axis` | +20.5 degrees about +X at full pedal, set by the upper rod: top forward, short arm to the rear | U |
| `clutch.lower_rod`, trunnion, adapter | To the rear, +Y | With the fork's end, 1.1 in back at full pedal; the swivel keeps within 0.05 in of the rod's nuts over the stroke | U |
| `cruise.servo` | Along Z | Shortens from the top: 1.2 in at the crank's stop, 0.7 in holding the speed control's throttle | U |
| `cruise.servo_rod` | Along Z | Down with the bellows' top, leaning to follow the crank's arm | U |
| `cruise.crank` | `cruise.layout.crank_axis` | 0 to -50 degrees about +X; about -24 holding the speed control's throttle | U |
| Gas pedal (`cabin`) | `cabin.layout.gas_pivot` | Crank's full pull turns it -9 of its -14 degrees: about two thirds throttle | U |
| `cruise.throttle_core_pedal`, `cruise.throttle_core_carb` | Along the cable, toward the cabin | 1.9 in at the pedal, 1.5 in at the carburetor, with the pedal down | U |
| `cruise.dump_plunger` | -Y, out after the brake arm | Held in by the arm at rest; follows it out, 0.29 in at full pedal | U |
| `clutch.bar_spring`, `clutch.fork_spring` | Between their ends | Turn and stretch as the bar and the fork turn | U |

### Part tree

```parttree
fuel | Fuel tank and lines | - | asset:mustang_chassis
  fuel.tank | Fuel tank, 20 gal | steel_stamped
  fuel.tank_seal | Tank rim sealing cord | rubber_black | gasket
  fuel.drain_plug | Tank drain plug | zinc_plated | threaded
  fuel.sender | Fuel gauge sender and pickup | zinc_plated | unit
  fuel.sender_gasket | Sender gasket | rubber_black | gasket
  fuel.lock_ring | Sender lock ring | zinc_plated
  fuel.filler | Filler pipe | steel_stamped
  fuel.filler_gasket | Filler gasket, tail panel | rubber_black | gasket
  fuel.filler_hose | Filler hose | rubber_black | hose
  fuel.tank_hose | Hose, sender to fuel line | rubber_black | hose
  fuel.line_rear | Fuel line, rear half | steel_machined
  fuel.line_front | Fuel line, front half | steel_machined
  fuel.line_clip_{1..5} | Fuel line clamp {1..5}, rear to front | zinc_plated
  fuel.pump_hose | Hose, fuel line to pump | rubber_black | hose

exhaust | Exhaust system | - | asset:mustang_chassis
  exhaust.flange_gasket_{lh,rh} | {Left,Right} manifold gasket ring | gasket_composite | gasket
  exhaust.inlet_pipe | H-pipe | steel_stamped
  exhaust.clamp_inlet_{lh,rh} | {Left,Right} clamp, H-pipe to resonator pipe | zinc_plated
  exhaust.resonator_{lh,rh} | {Left,Right} resonator and pipe | steel_stamped
  exhaust.hanger_retainer_{lh,rh} | {Left,Right} hanger stud plate, in the floor | steel_stamped
  exhaust.hanger_mid_{lh,rh} | {Left,Right} resonator hanger | steel_black_oxide
  exhaust.clamp_muffler_in_{lh,rh} | {Left,Right} clamp, muffler inlet | zinc_plated
  exhaust.muffler | Transverse muffler | steel_stamped | unit
  exhaust.clamp_muffler_out_{lh,rh} | {Left,Right} clamp, muffler outlet | zinc_plated
  exhaust.outlet_pipe_{lh,rh} | {Left,Right} outlet pipe | steel_stamped
  exhaust.clamp_tip_{lh,rh} | {Left,Right} clamp, outlet pipe to tips | zinc_plated
  exhaust.tip_{lh,rh} | {Left,Right} twin tips | chrome
  exhaust.hook_{lh,rh} | {Left,Right} J-hook and strap | steel_black_oxide
  exhaust.insulator_rear_{lh,rh} | {Left,Right} rear hanger rubber | rubber_black
  exhaust.bracket_rear_{lh,rh} | {Left,Right} rear hanger bracket | steel_black_oxide

brakes | Brake hydraulics and parking brake | - | asset:mustang_chassis
  brakes.master_cylinder | Master cylinder, dual reservoir | cast_iron
    brakes.master_cover | Reservoir lid, gasket and bail | zinc_dichromate
  brakes.booster | Vacuum brake booster | paint_satin_black | unit
  brakes.booster_gasket | Booster to firewall gasket | gasket_composite | gasket
  brakes.check_valve | Booster check valve and grommet | plastic_black
  brakes.vacuum_hose | Booster vacuum hose | rubber_black | hose
  brakes.push_rod | Push rod, pedal to booster | steel_machined
  brakes.push_rod_bushing | Push rod bushing, at the pedal pin | plastic_natural
  brakes.pin_spacer_{inner,outer} | Nylon washer on the pedal pin, {inner,outer} | plastic_natural
  brakes.dist_block | Pressure differential valve | brass
  brakes.warning_switch | Brake warning switch | plastic_natural | threaded
  brakes.impulse_valve | Pressure impulse valve | brass | threaded
  brakes.dist_block_bracket | Valve bracket | steel_stamped
  brakes.prop_valve | Proportioning valve | brass | unit
  brakes.line_prop_{in,out} | Tube, {valve to proportioning valve,proportioning valve to valve} | steel_machined
  brakes.line_mc_{1,2} | Tube, master cylinder to valve, {rear brakes,front brakes} | steel_machined
  brakes.line_front_{lh,rh} | Tube, valve to {left,right} front brake | steel_machined
  brakes.line_rear | Tube, valve to rear brakes | steel_machined
  brakes.tube_tie | Clip joining the two master cylinder tubes | zinc_plated
  brakes.tube_clip_{1..6} | Brake tube clip, {firewall left,firewall right,right apron front,right apron rear,by the valve,body crossmember} | zinc_plated
  brakes.tube_clip_rear_{1..4} | Clip {1..4}, rear brake tube to fuel line | zinc_plated
  brakes.hose_clip_rear | Rear brake hose clip | zinc_plated
  brakes.park | Parking brake | -
    brakes.park.pedal | Parking brake control | paint_satin_black
      brakes.park.pedal.arm | Parking brake pedal | paint_satin_black
      brakes.park.pedal.release | Release handle | plastic_black
    brakes.park.ball_clip | Cable ball clip, at the control | zinc_plated
    brakes.park.cable_front | Front parking brake cable | rubber_black
    brakes.park.return_spring | Return spring | steel_machined
    brakes.park.spring_seat | Return spring seat | zinc_plated
    brakes.park.equalizer | Equalizer | zinc_plated
    brakes.park.connector | Rear cable connector | zinc_plated
    brakes.park.link | Right cable link | zinc_plated
    brakes.park.cable_bracket_{lh,rh} | {Left,Right} rear cable bracket | steel_stamped

clutch | Clutch pedal linkage | - | asset:mustang_chassis
  clutch.upper_rod | Pedal to equalizer bar rod | zinc_plated
  clutch.rod_seal | Rod boot, firewall | rubber_black | gasket
  clutch.rod_bushing_{upper,lower} | Rod bushing, {pedal end,bar end} | plastic_natural
  clutch.equalizer | Equalizer bar | steel_black_oxide
  clutch.pivot_stud | Equalizer pivot stud, in the block | zinc_plated | threaded
  clutch.frame_bracket | Equalizer bracket, on the rail | steel_black_oxide
  clutch.bar_bushing_{inner,outer} | Equalizer bushing, {inner,outer} | plastic_natural
  clutch.bar_felt_{inner,outer} | Equalizer felt washer, {inner,outer} | gasket_composite
  clutch.bar_clip_{inner,outer} | Equalizer bushing clip, {inner,outer} | steel_machined
  clutch.lower_rod | Release rod | zinc_plated
  clutch.trunnion | Release rod trunnion | steel_machined
  clutch.adapter | Release rod adapter | steel_machined
  clutch.bar_spring | Equalizer bar return spring | steel_machined
  clutch.fork_spring | Clutch fork return spring | steel_machined

cruise | Speed control | - | asset:mustang_chassis
  cruise.regulator | Speed control regulator | aluminum_cast | unit
  cruise.regulator_bracket | Regulator bracket and relays | steel_stamped
  cruise.filter | Regulator air filter and cap | zinc_dichromate
  cruise.speedo_cable_lower | Speedometer cable, transmission to regulator | rubber_black
  cruise.speedo_cable_upper | Speedometer cable, regulator to speedometer | rubber_black
  cruise.vacuum_muffler | Vacuum muffler, in the supply hose | plastic_black
  cruise.hose_supply_{1,2} | Supply hose, {intake to muffler,muffler to regulator} | rubber_black | hose
  cruise.hose_servo | Vacuum hose, regulator to bellows | rubber_black | hose
  cruise.servo | Servo bellows | rubber_black
  cruise.servo_rod | Servo rod | zinc_plated
  cruise.crank | Servo bell crank | zinc_plated
  cruise.crank_bracket | Bell crank bracket | steel_stamped
  cruise.throttle_cable | Throttle cable | rubber_black
  cruise.throttle_core_pedal | Throttle cable's end at the gas pedal | steel_machined
  cruise.throttle_core_carb | Throttle cable's end at the carburetor | steel_machined
  cruise.dump_valve | Vacuum dump valve | plastic_black
    cruise.dump_plunger | Dump valve plunger | plastic_natural
  cruise.hose_dump | Vacuum hose, bellows to dump valve | rubber_black | hose
```

If two sections draw the same part, keep one: the throttle cable may also be part of `eng.carb`. The brake light switch (`elec.brake_switch`) goes on the pedal pin between this section's two nylon washers; it is not drawn here. The exhaust manifold studs belong to the manifolds.

Three things for whoever joins the models:

- **Front hose blocks.** The front end section has one bolt in each. Ford's drawing shows one screw but two holes, and the bolt kit has four for the car (S8001 S8017), so two a side.
- **Fuel sender's wire.** The electrical section ends it at (-4.0, 119.5, 12.5), inside the muffler. It should end at `fuel.layout.sender`.
- **Steering gear and equalizer bar.** They share the space between block and left rail. The bar's height is a guess made to clear the gear; move it if the gear moves.

### Fasteners

Quantities on `{lh,rh}`, `{1,2}` and other braced rows are for each one.

#### Fuel

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `fuel.tank.screw` | Tank rim screws, from the trunk | 11 | Tapping screw, hex washer head; size not published | No published torque | any | B | S8011 S8002 | Count is the kit's. Snug them round in turn so the cord squeezes evenly. |
| `fuel.filler.screw` | Filler and gas cap screws, at the tail panel | 4 | Phillips, countersunk, tapping; size not published | No published torque | any | B | S8012 | The GT pop-open cap's kit. They hold cap and pipe together. |
| `fuel.filler.nut` | Filler flange nut, inside the trunk | 1 | Flange nut; thread not published | No published torque | single | B | S8012 S8002 | |
| `fuel.filler_hose.clamp` | Filler hose clamps | 2 | Wire clamp, 2.6 in, #10-32 x 1-1/2 in screw | No published torque | any | B | S8013 | Screws turned to the rear, where a screwdriver reaches (S8002). |
| `fuel.tank_hose.clamp` | Hose clamps, at the sender | 2 | Pinch clamp, for 3/8 in hose | No published torque | any | C | S8016 | One each end. |
| `fuel.pump_hose.clamp` | Hose clamps, at the pump hose | 2 | Pinch clamp, for 3/8 in hose | No published torque | any | C | S8016 | One each end. |
| `fuel.line_clip_{1..5}.bolt` | Fuel line clamp {1..5} bolt | 1 | Ford 381877-S, hex; thread not published | No published torque | single | B | S8017 | Five for the car. |

#### Exhaust

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `exhaust.inlet_pipe.flange_nut_{lh,rh}` | {Left,Right} pipe to manifold nuts | 2 | 7/16-14 | 17–25 ft-lb | sequence | B | S8002 S8025 | Turn them by turns, a little each, so the flange draws up square. |
| `exhaust.clamp_inlet_{lh,rh}.nut` | {Left,Right} clamp nuts, H-pipe to resonator pipe | 2 | 3/8 in U-bolt; thread not published | 20–28 ft-lb | any | B | S8002 S8029 | |
| `exhaust.clamp_muffler_in_{lh,rh}.nut` | {Left,Right} clamp nuts, muffler inlet | 2 | 3/8 in U-bolt; thread not published | 20–28 ft-lb | any | B | S8002 S8029 | |
| `exhaust.clamp_muffler_out_{lh,rh}.nut` | {Left,Right} clamp nuts, muffler outlet | 2 | 3/8 in U-bolt; thread not published | 20–28 ft-lb | any | B | S8002 S8029 | |
| `exhaust.clamp_tip_{lh,rh}.nut` | {Left,Right} clamp nuts, outlet pipe to tips | 2 | 3/8 in U-bolt; thread not published | 20–28 ft-lb | any | C | S8002 S8030 | Ford's 1968 drawing shows a saddle clamp with two nuts; one seller lists a band clamp with a single bolt here. |
| `exhaust.hanger_retainer_{lh,rh}.screw` | {Left,Right} hanger stud plate screw | 1 | Ford 55907-S2, small tapping screw | No published torque | single | B | S8002 S8026 | Keeps the plate from dropping into the floor. |
| `exhaust.hanger_mid_{lh,rh}.nut` | {Left,Right} resonator hanger nuts, at the floor | 2 | Ford 376424-S7, flange nut; thread not published | 14–22 ft-lb | any | B | S8002 S8026 | |
| `exhaust.hanger_mid_{lh,rh}.screw` | {Left,Right} resonator hanger screws, at the pipe | 2 | Ford 40169-S8, hex washer head; thread not published | 14–22 ft-lb | any | B | S8002 S8026 | |
| `exhaust.bracket_rear_{lh,rh}.nut` | {Left,Right} rear bracket to body rail | 2 | 3/8 in carriage bolt and flange nut, through a crush tube in the rail | Standard Grade 5/8 fastener torque by diameter | any | B | S8026 S8027 | |
| `exhaust.insulator_rear_{lh,rh}.screw` | {Left,Right} rear hanger rubber screw | 1 | Ford 381877-S2, hex; thread not published | 20–28 ft-lb | single | B | S8002 S8026 | |
| `exhaust.hook_{lh,rh}.screw` | {Left,Right} J-hook strap screw | 1 | Ford 378836-S2, hex; thread not published | 20–28 ft-lb | single | B | S8002 | |

The hanger kit for the car is twenty pieces: four carriage bolts, eight flange nuts, six hex washer screws and two small screws (S8026). The rows above use all of them, shared out as Ford's 1968 drawing shows.

```seq
group: exhaust.inlet_pipe.flange_nut_{lh,rh}
positions: 1 is the front nut, 2 the rear
tighten: 1, 2
steps: Snug, with the pipe square on its gasket | Half a turn each, by turns, to 17–25 ft-lb, before any clamp behind it
```

#### Brakes

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `brakes.master_cylinder.nut` | Master cylinder to booster nuts | 2 | Flange nut or nut and lockwasher; thread not published | 13–20 ft-lb | any | A | S8001 S8042 | |
| `brakes.booster.nut` | Booster to firewall nuts, inside the car | 4 | Flange nut; thread not published | 13–20 ft-lb | any | B | S8001 S8041 | They hold the pedal bracket too. Count from the kit for 1969–70; the torque is Ford's. |
| `brakes.booster.bolt` | Booster to firewall bolt, engine side | 1 | Hex with lockwasher; thread not published | 13–20 ft-lb | single | B | S8001 S8041 | The kit has one and Ford's 1969 drawing shows one; the same manual's text speaks of two. |
| `brakes.push_rod.clip` | Push rod hairpin clip, on the pedal pin | 1 | Ford 380699-S2 hairpin | No published torque | single | A | S8001 | Holds push rod, washers and brake light switch. |
| `brakes.dist_block.nut` | Valve to left apron nuts | 2 | Flange nut; thread not published | 7–11 ft-lb | any | B | S8001 S8044 S8004 | On the wheel side of the apron. |
| `brakes.prop_valve.bolt` | Proportioning valve clamp bolt and nut | 1 | Not published | No published torque | single | A | S8001 | Pinches the bracket's loop. |
| `brakes.line_mc_1.tube_nut` | Tube nuts, master cylinder to valve, rear brakes | 2 | 7/16-24 at the cylinder; valve end not published | 10–15 ft-lb | any | B | S8001 S8042 | |
| `brakes.line_mc_2.tube_nut` | Tube nuts, master cylinder to valve, front brakes | 2 | 3/8-24 at the cylinder; valve end not published | 10–15 ft-lb | any | B | S8001 S8042 | |
| `brakes.line_prop_{in,out}.tube_nut` | Tube nuts, {to,from} the proportioning valve | 2 | Not published | 10–15 ft-lb | any | B | S8001 S8002 | At the proportioning valve Ford's 1968 manual allows only 70 in-lb. |
| `brakes.line_front_{lh,rh}.tube_nut` | Tube nuts, {left,right} front brake | 2 | 3/8-24 as drawn; not published | 10–15 ft-lb | any | B | S8001 | One at the valve, one at the hose. |
| `brakes.line_rear.tube_nut` | Tube nuts, rear brakes | 2 | 7/16-24 at the hose; valve end not published | 10–15 ft-lb | any | B | S8001 S8047 | |
| `brakes.tube_clip_{1..6}.screw` | Brake tube clip screw, {firewall left,firewall right,right apron front,right apron rear,by the valve,body crossmember} | 1 | Hex washer head tapping screw | No published torque | single | A | S8001 S8046 | Four like clips, one at the valve and one at the crossmember in Ford's drawing; the clip kit also has six. |
| `brakes.vacuum_hose.clamp` | Booster hose clamps | 2 | Spring clamp | No published torque | any | B | S8049 | |
| `brakes.park.pedal.screw` | Parking brake control screws | 3 | Hex washer head; thread not published | 12–25 ft-lb | any | A | S8001 S8052 | Two low on the left, one high on the right. |
| `brakes.park.cable_front.clip` | Front cable hairpin clips | 2 | Ford 74277-S hairpin | No published torque | any | A | S8001 S8053 | One at the control, one at the body bracket. |
| `brakes.park.cable_bracket_{lh,rh}.clip` | {Left,Right} rear cable hairpin clip | 1 | Ford 74277-S hairpin | No published torque | single | A | S8001 S8053 | Holds `raxle.{lh,rh}.parking_cable`. |
| `brakes.park.equalizer.nut` | Equalizer adjusting nut and jam nut | 2 | Not published | 7–10 ft-lb (jam nut) | sequence | A | S8001 S8053 | The inner nut sets the brake; the outer locks it. |

```seq
group: brakes.park.equalizer.nut
positions: 1 is the adjusting nut, against the equalizer; 2 is the jam nut behind it
tighten: 1, 2
steps: Adjusting nut forward until a rear wheel needs 100 ft-lb to turn, pedal in its first notch | Hold it and tighten the jam nut to 7–10 ft-lb
```

#### Clutch linkage

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `clutch.frame_bracket.bolt` | Equalizer bracket to rail bolts | 2 | Hex; thread not published | 25–30 ft-lb | any | B | S8002 S8062 | In slots: push the bracket inward until the bar has no end play but turns freely. |
| `clutch.upper_rod.clip` | Upper rod hairpin clips | 2 | Hairpin | No published torque | any | B | S8002 S8001 | One at the pedal, one at the bar. |
| `clutch.trunnion.clip` | Release rod trunnion clip, at the short arm | 1 | Hook clip | No published torque | single | C | S8002 | Read off the drawing. |
| `clutch.lower_rod.nut` | Release rod adjusting nut and lock nut | 2 | 3/8 in; sellers list both 3/8-16 and 3/8-24 | 17–25 ft-lb (lock nut) | sequence | B | S8002 S8065 | |

```seq
group: clutch.lower_rod.nut
positions: 1 is the adjusting nut, 2 the lock nut
tighten: 1, 2
steps: Adjusting nut finger tight against a 0.136 in feeler | Hold it and tighten the lock nut to 17–25 ft-lb
```

#### Speed control

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `cruise.regulator.screw` | Regulator to bracket screws | TBD | Not published | No published torque | any | U | — | |
| `cruise.regulator_bracket.screw` | Regulator bracket to apron screws | TBD | Not published | No published torque | any | U | — | |
| `cruise.speedo_cable_lower.nut` | Cable nut, transmission cable at the regulator | 1 | Hex sleeve nut | No published torque | single | C | S8070 | |
| `cruise.speedo_cable_upper.nut` | Cable nut, speedometer cable at the regulator | 1 | Knurled sleeve nut | No published torque | single | C | S8070 | Finger tight. |
| `cruise.crank_bracket.screw` | Bell crank bracket to firewall screws | TBD | Not published | No published torque | any | U | — | |
| `cruise.servo.nut` | Bellows to toe board nuts | TBD | Not published | No published torque | any | U | — | |
| `cruise.servo_rod.clip` | Servo rod clip | 1 | Spring clip | No published torque | single | C | S8070 | |
| `cruise.throttle_cable.screw` | Throttle cable to firewall screws | TBD | Not published | No published torque | any | U | — | |
| `cruise.dump_valve.nut` | Dump valve nut | TBD | Not published | No published torque | any | U | — | Not on a 1969 car. |

#### Threaded parts

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `fuel.drain_plug` | Not published | No published torque | B | S8002 S8010 | Ford sealer 85A-19554-Z on the threads. |
| `brakes.warning_switch` | 3/8-24 | No published torque | B | S8043 | Takes the BRAKE lamp's wire. |
| `brakes.impulse_valve` | Not published | No published torque | A | S8001 | Stops fluid surging back to the reservoir. |
| `clutch.pivot_stud` | Hex in the middle, threaded into the block; size not published | No published torque | B | S8063 S8002 | |

### Vacuum hoses

| Vac ID | From | To | Inside diameter | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `brakes.vacuum_hose` | Intake manifold, rear fitting | Booster check valve | Not published | A | S8001 |
| `cruise.hose_supply_1` | Tee in the booster's vacuum hose, at the rear of the intake manifold | Vacuum muffler | Not published | C | S8072 |
| `cruise.hose_supply_2` | Vacuum muffler | Speed control regulator, supply | Not published | C | S8072 |
| `cruise.hose_servo` | Speed control regulator, output | Servo bellows | Not published | C | S8070 |
| `cruise.hose_dump` | Servo bellows | Dump valve at the brake pedal | Not published | U | — |

### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `fuel.tank` | `fuel.filler fuel.tank_hose in the truck: elec.c29` | `fuel.sender fuel.sender_gasket fuel.lock_ring fuel.drain_plug` | Drained, sender's wire off, filler neck out, then the rim screws. It lifts up into the trunk | B | S8002 S8011 |
| `fuel.tank_seal` | `fuel.tank` | — | Under the tank's rim | B | S8002 |
| `fuel.filler` | `fuel.filler_hose.clamp` | `fuel.filler_gasket body.gas_cap` | Screws off at the tail panel, hose loose, then the pipe turns and pulls out | B | S8002 |
| `fuel.filler_hose` | `fuel.filler` | — | Between pipe and tank | B | S8002 |
| `fuel.lock_ring` | `fuel.tank_hose` | — | The hose's pipe comes out through it | B | S8002 |
| `fuel.sender` | `fuel.lock_ring in the truck: elec.c29` | `fuel.sender_gasket` | The ring turns counterclockwise to unlock. Tank drained and the wire off first | B | S8002 |
| `fuel.line_rear` | `fuel.tank_hose.clamp fuel.line_clip_1 fuel.line_clip_2 fuel.line_clip_3 brakes.tube_clip_rear_{1..4}` | — | Clamped to the body, with the rear brake tube clipped to it | B | S8017 S8001 |
| `fuel.line_front` | `fuel.pump_hose.clamp fuel.line_clip_4 fuel.line_clip_5 brakes.tube_clip_rear_{1..4}` | — | Clamped to the body, with the rear brake tube clipped to it | B | S8017 S8001 |
| `exhaust.inlet_pipe` | `exhaust.clamp_inlet_lh.nut exhaust.clamp_inlet_rh.nut` | `exhaust.flange_gasket_lh exhaust.flange_gasket_rh` | Clamps loose at its rear ends, nuts off the manifolds | B | S8002 |
| `exhaust.resonator_{lh,rh}` | `exhaust.clamp_inlet_{lh,rh} exhaust.clamp_muffler_in_{lh,rh} exhaust.hanger_mid_{lh,rh}.screw` | — | Clamped at both ends and hung in the middle | B | S8002 |
| `exhaust.hanger_mid_{lh,rh}` | `exhaust.hanger_mid_{lh,rh}.screw` | — | Off the pipe, then off the floor | B | S8002 |
| `exhaust.hanger_retainer_{lh,rh}` | `exhaust.hanger_mid_{lh,rh}` | — | Its studs hold the hanger | B | S8002 |
| `exhaust.muffler` | `exhaust.clamp_muffler_in_lh exhaust.clamp_muffler_in_rh exhaust.clamp_muffler_out_lh exhaust.clamp_muffler_out_rh` | — | Four joints; wire the pipes up first | B | S8002 |
| `exhaust.outlet_pipe_{lh,rh}` | `exhaust.clamp_muffler_out_{lh,rh} exhaust.clamp_tip_{lh,rh}` | — | Muffler joint, then the tips' joint | B | S8002 |
| `exhaust.tip_{lh,rh}` | `exhaust.clamp_tip_{lh,rh} exhaust.hook_{lh,rh}` | — | Joint and hanger | B | S8002 |
| `exhaust.hook_{lh,rh}` | `exhaust.hook_{lh,rh}.screw` | — | Slides out of the rubber once its strap is open | B | S8002 |
| `exhaust.bracket_rear_{lh,rh}` | `exhaust.insulator_rear_{lh,rh}` | — | The rubber hangs from it | B | S8002 |
| `exhaust.insulator_rear_{lh,rh}` | `exhaust.hook_{lh,rh}` | — | The hook goes through it | B | S8002 |
| `brakes.master_cylinder` | `brakes.line_mc_1 brakes.line_mc_2` | `brakes.master_cover` | Tubes off, two nuts, forward and up | A | S8001 |
| `brakes.booster` | `brakes.master_cylinder brakes.vacuum_hose brakes.push_rod.clip elec.brake_switch` | `brakes.check_valve brakes.push_rod brakes.push_rod_bushing` | Push rod off the pedal inside; master cylinder and hose off. The manual ties the cylinder aside with its tubes on | A | S8001 |
| `brakes.booster_gasket` | `brakes.booster` | — | Behind it | B | S8041 |
| `brakes.check_valve` | `brakes.vacuum_hose` | — | The hose pushes on it | A | S8001 |
| `brakes.push_rod` | `elec.brake_switch` | — | The switch straddles it on the pin | A | S8001 |
| `brakes.dist_block` | `brakes.line_mc_1 brakes.line_mc_2 brakes.line_front_lh brakes.line_front_rh brakes.line_rear` | `brakes.dist_block_bracket brakes.prop_valve brakes.line_prop_in brakes.line_prop_out brakes.warning_switch brakes.impulse_valve` | Five tubes off, then the valve leaves with its bracket. Open the lamp wire's plastic lugs; do not pull | A | S8001 |
| `brakes.prop_valve` | `brakes.master_cylinder.nut brakes.line_prop_in brakes.line_prop_out` | — | The manual moves the master cylinder for room | A | S8001 |
| `brakes.line_rear` | `brakes.tube_clip_rear_{1..4} brakes.tube_clip_6 brakes.hose_clip_rear` | — | Clipped along the fuel line | A | S8001 |
| `brakes.line_front_rh` | `brakes.tube_clip_1 brakes.tube_clip_2 brakes.tube_clip_3 brakes.tube_clip_4` | — | Clipped along the firewall and on the right apron | A | S8001 |
| `brakes.line_front_lh` | `brakes.tube_clip_5` | — | Clipped by the valve | A | S8001 |
| `brakes.park.pedal` | `in the truck: cabin.kick_panel_lh brakes.park.cable_front.clip brakes.park.ball_clip` | `brakes.park.pedal.arm brakes.park.pedal.release` | On the cowl side behind the kick panel | B | S8001 |
| `brakes.park.cable_front` | `brakes.park.equalizer.nut brakes.park.ball_clip` | `brakes.park.return_spring brakes.park.spring_seat` | Equalizer, seat and spring off its end; then up through the floor | A | S8001 |
| `brakes.park.return_spring` | `brakes.park.spring_seat` | — | Behind the seat | A | S8001 |
| `brakes.park.spring_seat` | `brakes.park.equalizer` | — | Behind the equalizer | A | S8001 |
| `brakes.park.connector` | `brakes.park.equalizer.nut` | — | Slack the cables first | A | S8001 |
| `clutch.upper_rod` | `clutch.bar_spring` | `clutch.rod_bushing_upper clutch.rod_bushing_lower` | The spring holds it taut | C | S8002 |
| `clutch.equalizer` | `clutch.upper_rod clutch.fork_spring clutch.trunnion.clip clutch.frame_bracket` | `clutch.bar_bushing_inner clutch.bar_felt_inner clutch.bar_clip_inner` | Rods and spring off, rail bracket out, then the bar slides off its stud | B | S8002 |
| `clutch.frame_bracket` | `clutch.upper_rod clutch.fork_spring clutch.trunnion.clip` | `clutch.bar_bushing_outer clutch.bar_felt_outer clutch.bar_clip_outer` | It is the bar's outer bearing | B | S8002 |
| `clutch.pivot_stud` | `clutch.equalizer` | — | Inside the bar's inner end | B | S8002 |
| `clutch.lower_rod` | `clutch.fork_spring clutch.trunnion.clip` | `clutch.trunnion clutch.adapter` | Held by the spring and the clip | B | S8002 |
| `cruise.regulator` | `cruise.speedo_cable_lower.nut cruise.speedo_cable_upper.nut cruise.hose_supply_2 cruise.hose_servo elec.c21` | `cruise.filter` | Two cables, two hoses and a plug | C | S8070 |
| `cruise.servo` | `cruise.servo_rod.clip cruise.hose_servo cruise.hose_dump` | `cruise.servo_rod` | Rod and two hoses | C | S8070 |
| `cruise.crank` | `cruise.servo_rod.clip cruise.crank_bracket` | — | It turns in the bracket's ears | C | S8070 |
| `cruise.dump_valve` | `cruise.hose_dump` | `cruise.dump_plunger` | Hose first | U | — |

### Supplies

| Supply ID | When | Kind | Item | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `chassis_gas_can` | `fuel.tank fuel.sender fuel.drain_plug` | tool | Approved container for 20 gal of gasoline, and a fire extinguisher within reach | B | S8002 |
| `chassis_tank_cord` | `fuel.tank` | sealant | Caulking cord for the tank's rim; scrape off every trace of the old | B | S8002 |
| `chassis_plug_sealer` | `fuel.drain_plug` | sealant | Ford sealer 85A-19554-Z on the drain plug | B | S8002 |
| `chassis_sender_gasket` | `fuel.sender` | part | New sender gasket | B | S8002 S8014 |
| `chassis_fuel_hose` | `fuel.tank_hose fuel.pump_hose` | part | New 3/8 in fuel hose and clamps | B | S8016 |
| `chassis_exhaust_gaskets` | `exhaust.inlet_pipe` | part | Two new manifold gasket rings | B | S8002 S8025 |
| `chassis_exhaust_wire` | `exhaust.inlet_pipe exhaust.resonator_lh exhaust.resonator_rh exhaust.muffler` | tool | Soft wire, to hold the pipes up | B | S8002 |
| `chassis_brake_fluid` | `brakes.master_cylinder brakes.dist_block brakes.prop_valve brakes.line_mc_1 brakes.line_mc_2 brakes.line_front_lh brakes.line_front_rh brakes.line_rear` | fluid | Heavy-duty brake fluid (Ford C6AZ-19542-A then; DOT 3 or better now). Bleed and center the valve afterward | A | S8001 |
| `chassis_flare_wrench` | `brakes.line_mc_1 brakes.line_mc_2 brakes.line_prop_in brakes.line_prop_out brakes.line_front_lh brakes.line_front_rh brakes.line_rear` | tool | Flare-nut wrenches | U | — |
| `chassis_push_rod_gauge` | `brakes.booster` | tool | Push rod gauge, cut from sheet steel to Ford's drawing | A | S8001 |
| `chassis_bleeder_hose` | `brakes.master_cylinder` | tool | Bleeder hose, jar, and a 3/8 in box wrench | A | S8001 |
| `chassis_wheel_torque` | `brakes.park.equalizer.nut` | tool | Torque wrench on the rear wheel's center line, to read 100 ft-lb | A | S8001 |
| `chassis_clutch_feeler` | `clutch.lower_rod.nut` | tool | 0.136 in feeler gauge | B | S8002 |
| `chassis_clutch_grease` | `clutch.equalizer clutch.upper_rod` | fluid | Chassis grease on the bushings | U | — |

### Procedures

**Fuel tank.** The car's rear must be up on stands, the battery off, no flame or hot lamp near.

1. Take out the drain plug and drain the tank.
2. Pull the sender's wire. Slide the hose clamp forward and take the hose off the sender.
3. Empty the trunk: spare wheel, mat. Remove the filler's four screws and nut, loosen the hose clamps, and take out filler, gasket and hose.
4. Remove the eleven screws round the rim. Break the sealing cord's grip and lift the tank up into the trunk.
5. To refit: clean the old cord off both faces, lay a new one, set the tank down, and start every screw before tightening any.
6. Filler in, hose onto the neck, screws, then clamps. Drain plug with sealer. Hose and wire on the sender. Fill and look for leaks.

**Fuel sender.** Drain the tank. Wire and hose off. Turn the lock ring counterclockwise with a brass drift: steel sparks. Draw the sender out, float first past the rim. Clean the old gasket off, fit a new one, sender, ring.

**Exhaust, whole system.** Cold, car on stands at all four corners.

1. Soak every nut the day before. Support the pipes with soft wire.
2. Take the pipes' screws out of the hangers behind the resonators.
3. Loosen all eight clamps. Remove the J-hooks' strap screws and draw each tip off with its hook.
4. Outlet pipes out of the muffler, muffler off the inlet pipes, then each resonator pipe forward off the axle's top. Let the axle hang for room.
5. Nuts off the manifold studs, by turns; lower the H-pipe. Scrape off the old gasket rings.
6. To refit, hang everything loose with new gaskets. Set the clearances in the specifications, the tips level and even in the valance.
7. **Tighten from the front to the back**: manifold nuts 17–25 ft-lb, then each clamp 20–28, then the hangers.
8. Run it and feel for leaks at each joint.

**Muffler alone.** Wire up the four pipes, slack the four clamps, work the pipes out one end at a time.

**Master cylinder.** Rags under it: brake fluid strips paint. Undo both tubes at the cylinder, then its two nuts and lockwashers, and lift it forward and up. Fit the new one over the push rod (it must move the piston no more than 0.015 in), nuts 13–20 ft-lb, tubes 10–15. Fill to 1/4 in from the top. Bleed, center the valve.

**Booster.** Inside: wires off the brake light switch, hairpin out, slide the switch off until its outer hole clears the pin and lift it away without bending it, then push rod and washers off. Outside: master cylinder off and tied aside, vacuum hose off, engine-side bolt out. Inside again: four nuts. Draw booster and bracket forward. Reverse to refit; check the push rod with the gauge before the cylinder goes on.

**Bleeding.** The two circuits are bled separately, the longer tube of each first: right rear, left rear, then right front, left front. Pedal down slowly, close the bleeder, then let it up. Never let a reservoir empty. Never use the stop screw under the cylinder as a bleeder.

**Centering the warning valve.** The BRAKE lamp usually stays lit after work on the brakes, because the valve's piston has been pushed over. Key to ACC or ON. Loosen a tube nut on the valve's outlet for the circuit *not* bled last, press the pedal slowly until the lamp goes out, and tighten the nut. Check the fluid.

**Parking brake adjustment.**

1. Release fully. Press the pedal to its first notch.
2. Car raised, transmission in neutral. Turn the adjusting nut forward against the equalizer until a rear wheel takes 100 ft-lb to turn forward.
3. Release: the wheels must turn freely. Press to the third notch: it should hold the car.
4. Tighten the jam nut, 7–10 ft-lb.

**Parking brake front cable.** Nuts, equalizer, seat and spring off its end. Hairpin out of the bracket. Inside, kick panel off, ball clip and hairpin off at the control. Tie a wire to the cable, draw it up through the floor, and use the wire to pull the new one down: through the side member's holes, *under* the fuel line.

**Clutch free travel.**

1. Unhook the fork's return spring. Back both nuts off the trunnion.
2. Pull the fork to the rear until the release bearing just touches the clutch's fingers. Seat the rod's adapter in the fork.
3. Slip a 0.136 in feeler against the trunnion and run the adjusting nut up to it, finger tight. Pull the feeler out.
4. Hold that nut and tighten the lock nut, 17–25 ft-lb. Spring back on.
5. Work the pedal five times. Free travel 3/4 to 1-1/8 in with the engine idling, and at least 1/2 in at 3000 rpm. Too little burns the clutch; too much grinds the gears.

**Equalizer bar.** Upper rod off the bar. Car up: return spring off, release rod off the short arm. Two bolts and the rail bracket with its bushing. Slide the bar off the stud. Grease new bushings, felt washer outside each, clip on. Bracket bolts 25–30 ft-lb with the bar just free of end play. Adjust the free travel.

**Speed control check.** Engine idling, key on, dash switch pulled: vacuum at the regulator's supply hose. Push the bellows down by hand, put a thumb over its hose: it should stay down. The gas pedal must follow the crank and come back freely. Pedal on the brake: the bellows must let go at once. Never drive with a sticking crank.

### Check on the car

- **Fasteners still TBD**: the regulator's, its bracket's, the bellows', the bell crank bracket's, the throttle cable's and the dump valve's.
- **Impulse valve**: the Mustang drawing seems to put it on top of the valve's front boss; Ford's cut-away of the same valve puts it on the front end, and the left front tube on top.
- **Booster bolts**: one or two on the engine side.
- **Muffler**: case size, and how far its necks reach toward the left staggered shock.
- **Tip joint**: saddle clamp or band clamp.
- **Fuel line**: where its two halves join, and with what. A clip kit has twelve push-in clips nobody has placed.
- **Right front brake tube**: one piece or two joined in the middle. Ford's drawing shows what may be a union.
- **Equalizer bar**: the lengths of its arms, and the thread of the release rod.

### Sources

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S8001 | Ford car shop manual, volume one, group 2 (brakes, parking brake), publisher's sample pages | Ford shop manual | 1969 | https://www.forelpublishing.com/demo/Demo10006.pdf |
| S8002 | Ford car shop manual: Fairlane, Falcon, Mustang, Cougar (groups 2, 5, 10, 12), scan | Ford shop manual | 1968 | https://archive.org/details/emta-books-mustang-books |
| S8003 | AMA specifications, Mustang Boss 302 SportsRoof | Ford specification sheet | 1969½ | https://over-drive-magazine.com/wp-content/uploads/2023/11/1969-FORD-Mustang-Boss-302-1-29.pdf |
| S8004 | Haynes, Mustang | Repair manual | 1964–73 | https://archive.org/details/emta-books-mustang-books |
| S8005 | 1969 Mustang fact sheet: GT equipment, options and prices | Magazine | 1969 | https://over-drive-magazine.com/2023/11/10/1969-ford-mustang-fact-sheet/ |
| S8010 | National Parts Depot, fuel tank, 20 gal | Retailer catalog | 1969 | https://www.npdlink.com/product/fuel-tank-20-gallon-has-drain-plug/106637/209712 |
| S8011 | National Parts Depot, AMK F-357 tank screws | Kit contents | 1969 | https://www.npdlink.com/product/fuel-tank-mounting-kit/106638/209712 |
| S8012 | National Parts Depot, filler kit for the pop-open cap, photograph | Kit contents | 1969 | https://www.npdlink.com/product/fuel-filler-neck-mounting-kit/147207/202851 |
| S8013 | National Parts Depot, filler hose clamps | Kit contents | 1969 | https://www.npdlink.com/product/fuel-filler-neck-hose-clamp-kit/106700/202851 |
| S8014 | National Parts Depot, fuel sender, lock ring and seal | Retailer catalog | 1969 | https://www.npdlink.com/product/fuel-tank-sending-unit/106856/200403 |
| S8015 | National Parts Depot, fuel line, two pieces | Retailer catalog | 1969 | https://www.npdlink.com/product/fuel-tank-to-fuel-pump-fuel-lines-38-2-piece-carbon-steel/106975/203250 |
| S8016 | National Parts Depot, fuel hose and clamp kit | Kit contents | 1969 | https://www.npdlink.com/product/fuel-hose-kit-gas-ssnn-marked-516-and-38-hose/106894/203250 |
| S8017 | National Parts Depot, brake hose bracket and fuel line clamp bolts | Kit contents | 1969 | https://www.npdlink.com/product/brake-hose-bracket-and-fuel-line-clamp-mounting-kit/208586/203250 |
| S8020 | National Parts Depot, transverse dual exhaust, 351W, without staggered shocks | Retailer catalog | 1969 | https://www.npdlink.com/product/dual-transverse-exhaust-kit-2-pipes-concourse/215783/209477 |
| S8021 | National Parts Depot, the same for cars with staggered shocks | Retailer catalog | 1969 | https://www.npdlink.com/product/dual-transverse-exhaust-kit-2-pipes-concourse/215784/209476 |
| S8022 | National Parts Depot, H-pipe C9ZZ-5246-A | Retailer catalog | 1969 | https://www.npdlink.com/product/h-pipe-exhaust-inlet-2-14-inch/104479/209477 |
| S8023 | National Parts Depot, intermediate pipe and resonator | Retailer catalog | 1969 | https://www.npdlink.com/product/intermediate-pipe-dual-exhaust-transverse-rh-2-inch/205578/209477 |
| S8024 | National Parts Depot, transverse muffler C9ZZ-5230-E | Retailer catalog | 1969 | https://www.npdlink.com/product/muffler-dual-exhaust-transverse-2-pipes/205458/209477 |
| S8025 | National Parts Depot, AMK F-523 manifold studs and nuts, photograph | Kit contents | 1969 | https://www.npdlink.com/product/exhaust-manifold-h-or-y-pipe-stud-set/107144/203261 |
| S8026 | National Parts Depot, AMK F-1454 exhaust hanger kit, photograph | Kit contents | 1969–70 | https://www.npdlink.com/product/exhaust-hanger-mounting-kit/104530/209477 |
| S8027 | National Parts Depot, rear hanger bracket drilling template | Parts maker instructions | 1967–70 | https://www.npdlink.com/attachments/5277-2B_instructions.pdf |
| S8029 | National Parts Depot, exhaust U-bolt clamp | Retailer catalog | 1969–73 | https://www.npdlink.com/product/exhaust-pipe-clamp-2-late-tall-shoulder-style-concours/141866/202857 |
| S8030 | National Parts Depot, exhaust band clamp | Retailer catalog | 1967–70 | https://www.npdlink.com/product/clamp-exhaust-band-style/104870/202857 |
| S8031 | Scott Drake transverse muffler, box size, read in search results | Retailer catalog | 1969 | https://www.topflightautomotive.com/products/scott-drake-1969-ford-mustang-dual-in-dual-out-exhaust-transverse-muffler |
| S8040 | National Parts Depot, replacement booster | Retailer catalog | 1968–70 | https://www.npdlink.com/product/booster-assy-new-replacement-style/103485/203210 |
| S8041 | National Parts Depot, booster mounting kit, photograph | Kit contents | 1969–70 | https://www.npdlink.com/product/power-brake-booster-mounting-kit/103508/203210 |
| S8042 | National Parts Depot, master cylinder for power discs, and its nuts (AMK F-1475) | Retailer catalog | 1969–70 | https://www.npdlink.com/product/master-cylinder-assy/213184/203214 |
| S8043 | National Parts Depot, distribution block with proportioning valve, photograph | Retailer catalog | 1968–69 | https://www.npdlink.com/product/disc-brake-proportioning-valve/186693/209752 |
| S8044 | National Parts Depot, AMK F-798 valve nuts | Kit contents | 1967–70 | https://www.npdlink.com/product/brake-pressure-differential-valve-mounting-kit/212235/209752 |
| S8046 | National Parts Depot, front brake tube clips and grommets | Kit contents | 1969 | https://www.npdlink.com/product/clip-and-grommet-set-front-brake-line/104090/202797 |
| S8047 | National Parts Depot, rear brake tube | Retailer catalog | 1969 | https://www.npdlink.com/product/front-to-rear-long-brake-line-carbon-steel/104015/202795 |
| S8049 | National Parts Depot, booster vacuum hose and clamps | Retailer catalog | 1969 | https://www.npdlink.com/product/power-brake-booster-vacuum-hose-concours/169841/203211 |
| S8052 | National Parts Depot, parking brake control (AMK F-1333 screws) | Retailer catalog | 1969–73 | https://www.npdlink.com/product/parking-brake-control-assembly/104451/203213 |
| S8053 | National Parts Depot, AMK F-575 parking brake cable clips and nuts | Kit contents | 1969–70 | https://www.npdlink.com/product/parking-brake-cable-mounting-kit/211604/203213 |
| S8060 | National Parts Depot, upper clutch rod | Retailer catalog | 1969–70 | https://www.npdlink.com/product/clutch-release-lever-rod-upper/105781/200932 |
| S8061 | National Parts Depot, equalizer bar C9ZZ-7528-A, photograph | Retailer catalog | 1969 | https://www.npdlink.com/product/clutch-equalizer-bar-aka-z-bar/105804/200932 |
| S8062 | National Parts Depot, equalizer rail bracket and AMK F-474 bolts | Kit contents | 1965–70 | https://www.npdlink.com/product/clutch-release-equalizer-bar-bracket/105753/200932 |
| S8063 | National Parts Depot, equalizer pivot stud C6OZ-7A531-A | Retailer catalog | 1966–73 | https://www.npdlink.com/product/clutch-equalizer-bar-mounting-bracket-engine-side/105996/200932 |
| S8065 | National Parts Depot, clutch release rod | Retailer catalog | 1969–70 | https://www.npdlink.com/product/clutch-release-lever-rod-lower/105784/200932 |
| S8070 | Classic Cougar Community, 1969 speed control as the factory fitted it, photographs | Forum | 1969 | https://forum.classiccougarcommunity.com/t/1969-speed-control-factory-installation-photos/15240 |
| S8072 | Classic Cougar Community, the vacuum muffler | Forum | 1969 | https://forum.classiccougarcommunity.com/t/need-part-number-name-and-function-for-this-1969-speed-control-part/11737 |
| S8073 | Classic Cougar Community, speed control and its two cables | Forum | 1969 | https://forum.classiccougarcommunity.com/t/speed-control-and-cable/2812 |
| S8074 | Concours Mustang forum, how the brake releases the speed control | Forum | 1968 | https://www.concoursmustang.com/forum/index.php?topic=9748.0 |
| S8075 | National Parts Depot, throttle cable C9ZZ-9A758-A | Retailer catalog | 1969 | https://www.npdlink.com/product/accelerator-pedal-throttle-cable-assembly/107481/203258 |
