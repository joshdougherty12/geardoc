## Service jobs

### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `raxle.{lh,rh}` | `in the truck: raxle.{lh,rh}.axle_shaft raxle.{lh,rh}.backing_plate raxle.{lh,rh}.leaf_spring raxle.{lh,rh}.shock raxle.{lh,rh}.axle_bumper` | — | In the car it comes apart a piece at a time; on the bench it is set aside whole, to leave the third member | U | — |
| `faxle.{lh,rh}.brake_hose` | `in the truck: brakes.line_front_{lh,rh}.tube_nut` | — | The tube from the valve screws into its block | A | S8001 |
| `steering.flex_coupling` | `in the truck: steering.gear.bolt` | — | Trapped between the gear and the steering shaft: the gear has to move for it to slide off | U | — |
| `cruise.speedo_cable_lower` | `in the truck: trans.case.speedo_retainer` | — | The retainer holds its end in the transmission | B | S4001 |

### Jobs: clutch and transmission

```job
id: clutch
title: Clutch
search: clutch, clutch replacement, replace clutch, clutch disc, pressure plate, clutch cover, clutch kit, slipping clutch
src: S4001
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Clutch
- remove elec.harness.start_cable_ground | battery ground cable
- after transmission | transmission
- remove clutch.fork_spring clutch.trunnion.clip clutch.lower_rod.nut clutch.lower_rod | release rod and spring | Set the rod's gap to 0.136 in.
- remove elec.harness.start_cable_starter eng.acc.starter.bolt eng.acc.starter | starter
- remove trans.clutch.housing.plate_bolt trans.clutch.housing.engine_bolt trans.clutch.housing | bellhousing, with the fork
- note | Mark the clutch cover and the flywheel.
- remove trans.clutch.pressure_plate.bolt trans.clutch.pressure_plate | clutch cover and disc | Center the disc with an arbor; line up the marks.
```

```job
id: throwout_bearing
title: Throwout bearing and clutch fork
search: throwout bearing, release bearing, clutch fork, clutch noise, squealing clutch, clutch fork boot
src: S4001
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Clutch
- after transmission | transmission
- remove clutch.fork_spring clutch.trunnion.clip clutch.lower_rod.nut clutch.lower_rod | release rod and spring | Set the rod's gap to 0.136 in.
- remove trans.clutch.release_bearing | throwout bearing | A thin film of lithium grease where it slides.
- remove trans.clutch.dust_shield trans.clutch.release_lever | boot and clutch fork
```

```job
id: transmission
title: Remove the Toploader
search: remove transmission, transmission removal, pull transmission, trans, tranny, drop transmission, toploader removal, remove toploader, 4 speed, gearbox out
src: S4001 S8002
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Transmission out; Transmission in
- note | - | Set the shift rods and clutch free travel. Fill: 4 US pints.
- after driveshaft | driveshaft
- remove trans.case.speedo_retainer.bolt trans.case.speedo_retainer trans.case.speedo_driven | speedometer cable retainer and gear
- note | Unplug the back-up lamp switch. | Plug in the back-up lamp switch.
- remove trans.shifter.rod_clip_{34,12,rev} trans.shifter.bracket.bolt | shift rod clips and shifter bolts
- after h_pipe | H-pipe
- note | Jacks under the engine and the transmission. | Take the jacks away.
- remove trans.support.insulator.nut trans.support.crossmember.bolt trans.support.crossmember | crossmember | Bolts loose until the mount lines up.
- remove trans.case.housing.clutch_housing_bolt trans.case | transmission | Push it home by hand, never with the bolts.
```

```job
id: toploader_teardown
title: Toploader 4-speed rebuild
search: toploader rebuild, transmission rebuild, 4 speed rebuild, rebuild transmission, toploader teardown, cluster gear, countershaft, reverse idler, gear noise
src: S4001 S4004
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Toploader, taking down; Toploader, building up
bench: trans
- after toploader_shift_forks | shift forks
- remove trans.case.output_shaft | output shaft and gears, through the top
- remove trans.top.fork_rev.set_screw trans.top.rail_rev trans.top.fork_rev trans.top.detent_plug_bottom trans.top.detent_spring_bottom | reverse rail, fork and detent
- remove trans.case.idler_shaft trans.case.idler_gear trans.case.cluster_gear | reverse idler and cluster gear | 22 rollers each end of the idler, 21 of the cluster.
- remove trans.top.lever_{34,rev,12}.nut trans.top.lever_{34,rev,12} trans.top.cam_{34,rev,12} | shift levers and shafts | New O-rings.
```

```job
id: toploader_top_cover
title: Toploader top cover
search: top cover, top cover gasket, transmission cover, toploader lid, detent spring
src: S4001 S4009
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Toploader, taking down
bench: trans
- remove trans.top.cover.bolt trans.top.cover trans.top.gasket | top cover | Pour oil over the gears first.
- remove trans.top.detent_spring_top trans.top.detent_plug_top | top detent spring and plug
```

```job
id: toploader_tailhousing
title: Toploader tailhousing
search: tailhousing, tail housing, extension housing, tailhousing gasket, tailshaft housing
src: S4001
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Toploader, taking down
bench: trans
- remove trans.support.insulator.nut trans.support.crossmember.bolt trans.support.crossmember trans.support.insulator.bolt trans.support.insulator | crossmember and mount
- remove trans.shifter.lever.bolt trans.shifter.lever trans.shifter.rod_clip_{34,12,rev} trans.shifter.bracket.bolt trans.shifter.bracket | shifter and rods
- remove trans.case.tailhousing.bolt trans.case.tailhousing trans.case.tailhousing_gasket | tailhousing
```

```job
id: toploader_input_seal
title: Toploader input bearing retainer and seal
search: input shaft seal, front seal, bearing retainer, input bearing retainer, oil on the clutch, transmission front leak
src: S4001
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Toploader, taking down
bench: trans
- remove trans.support.insulator.nut trans.support.crossmember.bolt trans.support.crossmember trans.support.insulator.bolt trans.support.insulator | crossmember and mount
- remove trans.case.housing.clutch_housing_bolt trans.clutch | bellhousing and clutch
- remove trans.case.front_retainer.bolt trans.case.front_retainer trans.case.front_retainer_gasket | input bearing retainer and seal | Oil slot over the hole in the case.
```

```job
id: toploader_input_shaft
title: Toploader input shaft
search: input shaft, input bearing, main drive gear, pilot rollers, input gear
src: S4001
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Toploader, taking down
bench: trans
- note | Drain the oil. | Fill with 4 US pints.
- after toploader_tailhousing | tailhousing
- after toploader_top_cover | top cover
- after toploader_input_seal | input bearing retainer
- remove trans.case.countershaft | countershaft, through the back | Raise the cluster to it. End play 0.004–0.018 in.
- remove trans.case.speedo_snap_ring trans.case.speedo_drive trans.case.rear_bearing_snap_ring trans.case.rear_bearing_rim_ring trans.case.rear_bearing | speedometer gear and rear bearing
- remove trans.case.input_shaft | input shaft and fourth's blocker ring | 15 rollers in its bore, held in grease.
```

```job
id: toploader_shift_forks
title: Toploader shift forks and rails
search: shift forks, shift rails, interlock, detent, jumps out of gear, popping out of gear, stuck in two gears
src: S4001
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Toploader, taking down
bench: trans
- note | Drain the oil. | Fill with 4 US pints.
- after toploader_tailhousing | tailhousing
- after toploader_top_cover | top cover
- after toploader_input_seal | input bearing retainer
- remove trans.case.countershaft | countershaft, through the back | Raise the cluster to it. End play 0.004–0.018 in.
- note | Put 3-4 in third, the others in neutral.
- remove trans.top.detent_bolt trans.top.detent_spring_side trans.top.detent_plug_side trans.top.fork_34.set_screw trans.top.rail_34 | side detent and 3-4 rail, through the front | New expansion plug, with sealer.
- remove trans.top.fork_12.set_screw trans.top.rail_12 trans.top.interlock_plug_{upper,lower} | interlock plugs and 1-2 rail, through the back
- remove trans.case.speedo_snap_ring trans.case.speedo_drive trans.case.rear_bearing_snap_ring trans.case.rear_bearing_rim_ring trans.case.rear_bearing | speedometer gear and rear bearing
- remove trans.case.input_shaft | input shaft and fourth's blocker ring | 15 rollers in its bore, held in grease.
- remove trans.top.fork_34 trans.top.fork_12 | shift forks
```

```job
id: toploader_synchronizers
title: Toploader synchronizers
search: synchronizer, synchros, synchro rings, blocker rings, grinding gears, second gear grind, mainshaft, output shaft
src: S4001
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Toploader, output shaft
bench: trans
- after toploader_shift_forks | shift forks
- note | Lift the output shaft out through the top. | Lower the output shaft in through the top.
- remove trans.case.sync_34_snap_ring trans.case.sync_34_hub | 3-4 synchronizer | Both insert springs' bent ends in one insert.
- remove trans.case.gear_3rd trans.case.gear_2nd_snap_ring trans.case.gear_2nd_washer trans.case.gear_2nd | third and second gears
- remove trans.case.gear_1st_washer trans.case.gear_1st | first gear
- remove trans.case.sync_12_snap_ring trans.case.sync_12_hub | 1-2 synchronizer, a press fit | Reverse teeth to the front.
```

```job
id: tailhousing_seal
title: Tailhousing seal and bushing
search: tailhousing seal, rear seal, tail shaft seal, output seal, transmission leak, tailhousing bushing
src: S4001
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Rear seal and bushing
- after driveshaft | driveshaft
- remove trans.case.rear_seal | tailhousing seal
- remove trans.case.tail_bushing | tailhousing bushing
```

```job
id: shifter
title: Floor shifter
search: shifter, shift lever, gear shift, t-handle, reverse lockout, loose shifter, shifter removal
src: S4001 S4011
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Transmission out
- note | - | Set the shift rods.
- after shift_boot | console and shift boot
- remove trans.shifter.t_handle trans.shifter.lever.bolt trans.shifter.lever | T-handle and shift lever
- remove elec.backup_switch | back-up lamp switch
- remove trans.shifter.rod_clip_{34,12,rev} trans.shifter.bracket.bolt trans.shifter.bracket | shifter and rods, from below
```

```job
id: shifter_rebuild
title: Shifter rebuild
search: shifter rebuild, sloppy shifter, shifter bushings, selector levers, trunnion
src: S4001 S4011
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Shifter, stripping
bench: trans
- remove trans.shifter.lever.bolt trans.shifter.lever trans.shifter.lockout_plunger | shift lever and lockout plunger
- remove trans.shifter.rod_clip_{34,12,rev} trans.shifter.rod_{34,12,rev}.nut trans.shifter.rod_{34,12,rev} | shift rods
- remove trans.shifter.selector_snap_ring trans.shifter.selector_washer trans.shifter.selector_spring | snap ring, washer and spring
- remove trans.shifter.selector_retainer.bolt trans.shifter.selector_retainer | selector lever retainer
- remove trans.shifter.selector_34 trans.shifter.selector_12 trans.shifter.neutral_plate trans.shifter.selector_rev | selector levers and neutral plate | Grease every part.
- remove trans.shifter.pivot_pin_long trans.shifter.trunnion trans.shifter.selector_shaft | pins, trunnion and shaft
```

```job
id: shift_rods
title: Shift rods
search: shift rods, shift linkage, shifter linkage, linkage rods, rod clips, linkage bushings
src: S4001 S4011
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Transmission out; Shift rods, adjusting
- remove trans.shifter.rod_clip_{34,12,rev} | clips at the gearbox
- remove trans.shifter.rod_{34,12,rev}.nut trans.shifter.rod_{34,12,rev} | rod nuts and rods | In neutral, with the 1/4 in gauge pin in the levers.
```

```job
id: shift_rod_adjustment
title: Shift rod adjustment
search: adjust shifter, shift linkage adjustment, shifter adjustment, hard to shift, shifter alignment
src: S4001
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Shift rods, adjusting
- note | Put everything in neutral. | Pull the pin. Run through the gears.
- remove trans.shifter.rod_{34,12,rev}.nut | rod nuts, at the shifter | Hold the levers with a 1/4 in gauge pin.
```

```job
id: clutch_adjustment
title: Clutch adjustment
search: adjust clutch, clutch free play, clutch free travel, clutch pedal adjustment, clutch linkage adjustment, slipping clutch, grinding gears
src: S8002
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Clutch free travel
- note | - | Work the pedal five times: free travel 3/4 to 1-1/8 in.
- remove clutch.fork_spring | fork return spring
- remove clutch.lower_rod.nut | release rod nuts | 0.136 in at the trunnion, then the lock nut.
```

```job
id: clutch_linkage
title: Clutch linkage and equalizer bar
search: clutch linkage, z bar, equalizer bar, zbar, clutch rod, clutch pedal linkage, bellcrank
src: S8002 S8062
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Equalizer bar
- note | - | Set the pedal's free travel.
- remove clutch.fork_spring clutch.trunnion.clip clutch.lower_rod.nut clutch.lower_rod | release rod and spring | Set the rod's gap to 0.136 in.
- remove clutch.bar_spring clutch.upper_rod.clip clutch.upper_rod | return spring and upper rod
- remove clutch.frame_bracket.bolt clutch.frame_bracket | rail bracket | No end play, but the bar turns freely.
- remove clutch.equalizer | equalizer bar | Grease the bushings.
```

```job
id: transmission_mount
title: Transmission mount
search: transmission mount, trans mount, rear mount, crossmember, engine rear support
src: S4001 S4013
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Transmission out
- note | Jack up under the engine. | Take the jack away.
- remove trans.support.insulator.nut trans.support.crossmember.bolt trans.support.crossmember | crossmember | Bolts loose until the mount lines up.
- remove trans.support.insulator.bolt trans.support.insulator | transmission mount
```

```job
id: driveshaft
title: Driveshaft
search: driveshaft, drive shaft, remove driveshaft, slip yoke, u-bolts, driveline vibration
src: S4001
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Driveshaft, out and in
- note | Mark the rear yoke and the pinion flange.
- remove driveline.u_bolt_{1,2}.nut driveline.u_bolt_{1,2} driveline.rear_shaft | driveshaft | Lubricate the splines; line up the marks.
```

```job
id: u_joints
title: Universal joints
search: u-joints, u joint, universal joint, driveshaft clunk, driveshaft vibration
src: S4001
basis: Clutch, Toploader, shifter and driveshaft > Procedures > Universal joints
bench: driveline
- remove driveline.u_bolt_{1,2}.nut driveline.u_bolt_{1,2} | U-bolts
- remove driveline.rear_joint_axle_clips driveline.rear_joint_axle | rear universal joint | It must swing freely.
- remove driveline.rear_joint_case_clips driveline.rear_joint_case driveline.slip_yoke | front universal joint and slip yoke | It must swing freely.
```

```job
id: speedometer_cable
title: Speedometer cable
search: speedometer cable, speedo cable, speedometer not working, bouncing speedometer, speedometer gear
src: S4001 S8070
basis: Clutch, Toploader, shifter and driveshaft > Fasteners (no printed procedure)
- remove trans.case.speedo_retainer.bolt trans.case.speedo_retainer trans.case.speedo_driven | retainer and driven gear
- remove cruise.speedo_cable_lower.nut cruise.speedo_cable_lower | lower cable
- remove cruise.speedo_cable_upper.nut cruise.speedo_cable_upper | upper cable
```

### Jobs: rear axle

```job
id: third_member
title: Ford 9-inch third member
search: third member, 9 inch, 9-inch, rear differential, dropout, pumpkin, center section, differential carrier, rear end
src: S5001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Procedures > Carrier, out and in
- note | - | Fill to the bottom of the filler hole: 5 US pt.
- remove raxle.{lh,rh}.wheel.lug_nut raxle.{lh,rh}.wheel | rear wheels
- remove raxle.{lh,rh}.drum.retainer raxle.{lh,rh}.drum | brake drums
- remove raxle.{lh,rh}.bearing_retainer.nut raxle.{lh,rh}.axle_shaft | axle shafts | Keep the splines off the seals.
- after driveshaft | driveshaft
- note | Drain pan and jack under the carrier: it is heavy.
- remove raxle.carrier.nut raxle.carrier raxle.carrier_gasket | third member | New gasket, new copper washers, tag back on.
```

```job
id: third_member_teardown
title: Third member teardown
search: 9 inch rebuild, differential rebuild, ring and pinion, gear swap, rear gears, axle ratio, spider gears, carrier bearings, pinion bearings, backlash
src: S5001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Procedures > Differential, on the bench; Pinion, seal and preload
bench: raxle
- remove raxle.lh raxle.rh | brakes, axle shafts, springs and shocks
- remove raxle.vent_hose raxle.vent raxle.brake_hose.bolt raxle.brake_hose raxle.carrier.nut raxle.carrier_washers raxle.ratio_tag raxle.housing | axle housing
- note | Measure the backlash. Mark one cap and its adjuster.
- remove raxle.diff.adjuster_lock_{lh,rh}.bolt raxle.diff.adjuster_lock_{lh,rh} | adjuster locks
- remove raxle.diff.bearing_cap_{lh,rh}.bolt raxle.diff.bearing_cap_{lh,rh} raxle.diff.adjuster_{lh,rh} raxle.diff.bearing_cup_{lh,rh} | caps, adjusters and cups | Backlash 0.008–0.012 in; finish by tightening.
- remove raxle.diff.ring_gear.bolt raxle.diff.ring_gear | ring gear
- remove raxle.diff.pinion_shaft_pin raxle.diff.case_cover raxle.diff.pinion_shaft | lock pin, case cover and pinion shaft
- remove raxle.diff.pinion_gear_{1,2} raxle.diff.side_gear_{lh,rh} | pinion gears, side gears and washers | Washers 0.030 to 0.032 in.
- remove raxle.diff.bearing_{lh,rh} raxle.diff.case | side bearings and case
- remove raxle.pinion.retainer.bolt raxle.pinion.flange.nut raxle.pinion.flange raxle.pinion.seal raxle.pinion.slinger | retainer bolts, pinion nut, flange and seal | Never slacken the nut; overshoot needs a new spacer.
- remove raxle.pinion.gear raxle.pinion.spacer raxle.pinion.front_bearing | pinion and its bearings | New collapsible spacer.
- remove raxle.pinion.retainer raxle.pinion.shim raxle.pinion.pilot_retainer raxle.pinion.pilot_bearing | pinion retainer, shim and pilot bearing | Same shim: it sets pinion depth.
```

```job
id: pinion_seal
title: Pinion seal
search: pinion seal, rear end leak, pinion leak, pinion flange, differential leak
src: S5001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Procedures > Pinion, seal and preload
- after driveshaft | driveshaft
- remove raxle.pinion.flange.nut raxle.pinion.flange | pinion nut and flange | Never back the nut off once it is tight.
- remove raxle.pinion.seal | pinion seal | Soak the new one half an hour in SAE 10 oil.
```

```job
id: rear_axle_shaft_@
title: Rear axle shaft
search: axle shaft, rear axle shaft, pull axle, half shaft, broken axle
src: S5001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Procedures > Axle shaft, bearing and seal
- remove raxle.@.wheel.lug_nut raxle.@.wheel | wheel
- remove raxle.@.drum.retainer raxle.@.drum | brake drum
- remove raxle.@.bearing_retainer.nut raxle.@.axle_shaft | axle shaft | Keep the splines off the seal.
```

```job
id: rear_wheel_bearing_@
title: Rear wheel bearing and seal
search: rear wheel bearing, axle bearing, axle seal, rear axle seal, axle seal leak, rear hub noise
src: S5001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Procedures > Axle shaft, bearing and seal
- after rear_axle_shaft_@ | axle shaft
- note | Split the ring and press the bearing off the shaft. | Press the new bearing on, then the new ring: never both at once.
- remove raxle.@.axle_seal | axle seal | Soak the new one half an hour in SAE 10 oil.
```

```job
id: leaf_spring_@
title: Rear leaf spring
search: leaf spring, rear spring, leaf springs, spring shackle, shackles, sagging rear, spring bushings, u-bolts
src: S5001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Procedures > Leaf spring
- note | Raise the car by the body, with a jack under the axle. | Lower the car before the final torques.
- remove raxle.@.shock.lower_nut raxle.@.spring_plate.nut raxle.@.spring_plate raxle.@.u_bolt | U-bolts and spring plate | Finger tight for now.
- remove raxle.@.shackle_bar.nut raxle.@.shackle_bar raxle.@.shackle_bushing_inner raxle.@.shackle | rear shackle | Finger tight for now.
- remove raxle.@.leaf_spring.front_bolt raxle.@.leaf_spring | front eye bolt and leaf spring | Finger tight for now.
```

```job
id: rear_shocks
title: Staggered rear shocks
search: rear shocks, staggered shocks, shock absorbers, rear shock, shocks
src: S5001 S5012
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Procedures > Rear shock
- remove raxle.{lh,rh}.shock.lower_nut | lower nuts, under the spring plates
- remove raxle.{lh,rh}.shock_cover.screw raxle.{lh,rh}.shock_cover | covers in the trunk floor
- remove raxle.{lh,rh}.shock.upper_nut raxle.{lh,rh}.shock | shocks | Left one behind the axle, right one ahead.
```

```job
id: rear_axle_housing
title: Rear axle housing
search: rear axle removal, remove rear end, axle housing, rear end removal, axle swap
src: S5001 S8001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Parts in the way (no printed procedure)
- note | - | Bleed the rear brakes.
- after third_member | third member
- remove raxle.{lh,rh}.spring_primary raxle.{lh,rh}.adjuster_cable raxle.{lh,rh}.spring_secondary raxle.{lh,rh}.anchor_plate raxle.{lh,rh}.hold_down raxle.{lh,rh}.shoe_primary raxle.{lh,rh}.shoe_secondary | brake shoes
- remove brakes.park.equalizer.nut brakes.park.connector brakes.park.cable_bracket_{lh,rh}.clip raxle.{lh,rh}.parking_cable | parking brake cables
- remove raxle.{lh,rh}.brake_tube raxle.brake_hose.bolt | brake tubes and hose block
- remove raxle.{lh,rh}.backing_plate raxle.{lh,rh}.backing_gasket | backing plates
- remove raxle.vent_hose raxle.vent | axle vent
- remove raxle.{lh,rh}.shock.lower_nut raxle.{lh,rh}.spring_plate.nut raxle.{lh,rh}.spring_plate raxle.{lh,rh}.u_bolt | spring plates and U-bolts
- remove raxle.housing | axle housing
```

```job
id: rear_wheels
title: Rear wheels
search: rear wheels, rear wheel, rear tires, lug nuts, flat tire
src: S5001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Procedures > Wheel and drum
- remove raxle.lh.wheel.lug_nut raxle.lh.wheel | left rear wheel
- remove raxle.rh.wheel.lug_nut raxle.rh.wheel | right rear wheel
```

```job
id: wheels
title: Wheels and tires, all four
search: wheels, tires, tire rotation, lug nuts, flat tire, tire change, front wheels
src: S5001 S6001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Procedures > Wheel and drum
- remove faxle.lh.wheel.lug_nut faxle.lh.wheel | left front wheel
- remove faxle.rh.wheel.lug_nut faxle.rh.wheel | right front wheel
- remove raxle.rh.wheel.lug_nut raxle.rh.wheel | right rear wheel
- remove raxle.lh.wheel.lug_nut raxle.lh.wheel | left rear wheel
```

### Jobs: front suspension

```job
id: front_wheel_bearings_@
title: Front wheel bearings
search: front wheel bearings, wheel bearing, repack bearings, grease wheel bearings, hub seal, grease seal
src: S6001
basis: Front suspension, disc brakes and steering > Procedures > Front wheel bearings
- after front_rotor_@ | hub and rotor
- remove faxle.@.grease_seal faxle.@.inner_bearing | grease seal and inner bearing | Pack the bearing; new seal.
- remove faxle.@.outer_cup faxle.@.inner_cup | bearing cups
```

```job
id: front_rotor_@
title: Front hub and rotor
search: rotor, brake rotor, front rotor, brake disc, front hub, hub, warped rotor
src: S6001
basis: Front suspension, disc brakes and steering > Procedures > Front wheel bearings
- remove faxle.@.wheel.lug_nut faxle.@.wheel | wheel
- remove faxle.@.caliper.lower_bolt faxle.@.caliper.upper_bolt faxle.@.caliper | caliper | Upper bolt first; safety wire both.
- note | Hang the caliper on a wire, not by its hose.
- remove faxle.@.grease_cap faxle.@.spindle_cotter faxle.@.nut_lock | grease cap, cotter pin and nut lock | New cotter pin; leave the nut where it is.
- remove faxle.@.hub_rotor.bearing_nut faxle.@.spindle_washer faxle.@.outer_bearing | nut, washer and outer bearing
- remove faxle.@.hub_rotor | hub and rotor
```

```job
id: front_shock_@
title: Front shock
search: front shock, shocks, shock absorber, front shocks
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Shock absorber
- remove faxle.@.wheel.lug_nut faxle.@.wheel | wheel
- remove faxle.@.shock.upper_nut faxle.@.shock_upper_bushing | top nut and bushing
- remove faxle.@.shock_bracket.nut faxle.@.shock_bracket | shock bracket
- remove faxle.@.shock.lower_nut faxle.@.shock | shock, through the top
```

```job
id: coil_spring_@
title: Front coil spring
search: coil spring, front spring, coil springs, sagging front, lowering springs, spring compressor
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Coil spring and upper arm
- after front_shock_@ | shock
- note | Compress the spring. Check the hooks: it can kill. | Let the compressor off slowly.
- remove faxle.@.shock_lower_bushing faxle.@.upper_arm.shaft_nut | shock insulators and upper arm nuts
- note | Swing the arm out; let the compressor off slowly. | Spring compressed, swing the arm in. Check the hooks!
- remove faxle.@.coil_spring faxle.@.spring_insulator | coil spring and insulator | Lower end in the seat's pocket.
```

```job
id: upper_arm_@
title: Upper control arm
search: upper control arm, upper arm, a arm, control arm
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Coil spring and upper arm
- note | - | Check the alignment.
- after coil_spring_@ | coil spring
- after front_rotor_@ | hub and rotor
- remove faxle.@.spindle.upper_ball_joint_nut faxle.@.upper_arm | upper arm | New cotter pin.
```

```job
id: upper_arm_bushings_@
title: Upper control arm bushings
search: upper control arm bushings, upper arm shaft, squeaky suspension, front end squeak
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Coil spring and upper arm
bench: faxle
- remove faxle.@.wheel.lug_nut faxle.@.wheel | wheel
- remove faxle.@.upper_arm.bushing_{front,rear} faxle.@.upper_arm.bushing_seal | bushings and O-rings | Evenly, with the arm's legs 6-15/16 in apart.
- remove faxle.@.upper_arm.shaft | upper arm shaft
```

```job
id: upper_ball_joint_@
title: Upper ball joint
search: ball joint, ball joints, upper ball joint, worn ball joint
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Ball joints, spindle and lower arm
- remove faxle.@.wheel.lug_nut faxle.@.wheel | wheel
- note | Block the upper arm: it holds the spring back. | Take the block out.
- remove faxle.@.spindle.upper_ball_joint_nut | ball joint nut | New cotter pin.
- remove faxle.@.upper_ball_joint.rivet faxle.@.upper_ball_joint | upper ball joint | The new one bolts on.
```

```job
id: lower_arm_@
title: Lower control arm and ball joint
search: lower control arm, lower ball joint, ball joint, ball joints, lower arm, control arm bushing
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Ball joints, spindle and lower arm
- note | - | Check the alignment.
- remove faxle.@.wheel.lug_nut faxle.@.wheel | wheel
- note | Block the upper arm: it holds the spring back. | Take the block out.
- remove faxle.@.sway_link.nut faxle.@.sway_link faxle.@.strut.arm_bolt | sway bar link and strut rod bolts
- remove faxle.@.spindle.lower_ball_joint_nut | ball joint nut | New cotter pin.
- note | Mark where the camber cam stands.
- remove faxle.@.lower_arm.pivot_bolt faxle.@.camber_cam faxle.@.lower_arm | lower arm | Cam on its mark; tighten with the weight on.
```

```job
id: strut_rod_@
title: Strut rod
search: strut rod, strut rod bushing, strut rod bushings, radius rod, caster
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Strut rod
- remove faxle.@.strut_cotter faxle.@.strut.slotted_nut faxle.@.strut.adjusting_nut faxle.@.strut_bushing_front | front nuts and bushing | New cotter pin.
- remove faxle.@.strut.arm_bolt faxle.@.strut faxle.@.strut_bushing_rear | strut rod | Leave its rear nut alone: it sets the caster.
```

```job
id: sway_bar
title: Front sway bar
search: sway bar, anti-roll bar, stabilizer bar, sway bar links, sway bar bushings, end links
src: S6002
basis: Front suspension, disc brakes and steering > Parts in the way (no printed procedure)
- remove faxle.{lh,rh}.sway_link.nut faxle.{lh,rh}.sway_link | end links | Only enough to squeeze the bushings.
- remove faxle.sway_bar_bracket_{lh,rh}.bolt faxle.sway_bar_bracket_{lh,rh} faxle.sway_bar_bushing_{lh,rh} | brackets and bushings
- remove faxle.sway_bar | sway bar
```

```job
id: spindle_@
title: Front spindle
search: spindle, steering knuckle, knuckle, spindle swap
src: S6001 S6002
basis: Front suspension, disc brakes and steering > Procedures > Ball joints, spindle and lower arm
- after front_rotor_@ | hub and rotor
- remove faxle.@.splash_shield.bolt faxle.@.splash_shield faxle.@.shield_gasket | splash shield
- remove steering.tie_rod_@.outer_nut | tie rod nut | New cotter pin.
- note | Block the upper arm: it holds the spring back. | Take the block out.
- remove faxle.@.spindle.upper_ball_joint_nut faxle.@.spindle.lower_ball_joint_nut faxle.@.spindle | spindle | New cotter pins.
```

```job
id: wheel_alignment
title: Front wheel alignment
search: alignment, wheel alignment, front end alignment, camber, caster, toe, toe-in, pulls to one side
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Alignment
- remove steering.tie_rod_{lh,rh}.sleeve.clamp_bolt | tie rod sleeve clamps | Toe-in 3/16 in. Left clamps face the front.
- remove faxle.{lh,rh}.lower_arm.pivot_bolt | lower arm cam bolts | Camber +1°.
- remove faxle.{lh,rh}.strut_cotter faxle.{lh,rh}.strut.slotted_nut faxle.{lh,rh}.strut.adjusting_nut | strut rod front nuts | Caster +1/4°.
```

### Jobs: steering

```job
id: control_valve
title: Power steering control valve
search: control valve, steering control valve, power steering valve, power steering leak, wandering steering
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Control valve, out and in
- note | - | Fill and bleed it, then check the toe-in.
- remove steering.pressure_hose.valve_nut steering.return_hose.valve_nut steering.cylinder_hose_{lower,upper}.valve_nut | four hose nuts
- remove steering.control_valve.sleeve_clamp.bolt steering.control_valve.roll_pin | clamp bolt and roll pin
- remove steering.control_valve.stud_nut steering.control_valve | control valve | 4-7/8 in, lube plug to left tie rod stud.
```

```job
id: control_valve_rebuild
title: Control valve rebuild
search: control valve rebuild, control valve seals, power steering valve rebuild, spool valve, leaking control valve
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Control valve rebuild
bench: steering
- remove steering.control_valve.spring_cap.screw steering.control_valve.spring_cap | spring cap
- remove steering.control_valve.centering_spring.nut steering.control_valve.centering_spring steering.control_valve.adapter | centering spring and adapter
- remove steering.control_valve.housing.bolt steering.control_valve.housing | valve housing
- remove steering.control_valve.spool steering.control_valve.spool_seal steering.control_valve.spool_bushing | spool, seals and bushings | Turn the spool going in: it must slide freely.
- remove steering.control_valve.relief_valve steering.control_valve.reaction_valve | relief and reaction valves
- remove steering.control_valve.lube_plug steering.control_valve.stop_pin steering.control_valve.travel_stop | lube plug, stop pin and travel stop | Stop fully in, then back to the nearest hole.
- remove steering.control_valve.spool_bolt steering.control_valve.bumper steering.control_valve.stud_seat_outer | spool bolt, bumper and outer seat
- remove steering.control_valve.dust_shield steering.control_valve.ball_stud steering.control_valve.ball_socket steering.control_valve.stud_seat_inner | ball stud, socket and inner seat | Stud on the same side as the cylinder ports.
```

```job
id: assist_cylinder
title: Power steering assist cylinder
search: assist cylinder, power steering cylinder, slave cylinder, steering ram, power cylinder
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Assist cylinder
- note | - | Fill and bleed the power steering.
- remove steering.cylinder_hose_{lower,upper}.cylinder_nut | two hose nuts
- remove steering.assist_cylinder.rod_lock_nut steering.assist_cylinder.rod_nut steering.cylinder_insulator_outer | rod nuts and outer insulator
- remove steering.assist_cylinder.stud_nut steering.assist_cylinder steering.cylinder_insulator_inner | assist cylinder | New cotter pin.
```

```job
id: assist_cylinder_seals
title: Assist cylinder seals
search: assist cylinder seals, cylinder rebuild, power steering ram leak, slave cylinder seals, power steering leak
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Assist cylinder
bench: steering
- remove steering.assist_cylinder.snap_ring steering.assist_cylinder.scraper steering.assist_cylinder.wiper | snap ring, scraper and wiper
- remove steering.assist_cylinder.seal_retainer steering.assist_cylinder.seal_outer steering.assist_cylinder.seal_insert steering.assist_cylinder.seal_inner | retainer, seals and insert
```

```job
id: power_steering_hoses
title: Power steering hoses
search: power steering hoses, power steering hose, pressure hose, return hose, power steering leak
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Control valve, out and in; Filling and bleeding the power steering
- note | Catch the fluid. | Fill and bleed the power steering.
- remove steering.hose_retainer.bolt steering.hose_retainer steering.hose_clamp | hose retainer and clamp
- remove steering.pressure_hose.pump_nut steering.pressure_hose.valve_nut steering.pressure_hose | pressure hose
- remove steering.return_hose.clamp steering.return_hose.valve_nut steering.return_hose | return hose
- remove steering.cylinder_hose_{lower,upper}.valve_nut steering.cylinder_hose_{lower,upper}.cylinder_nut steering.cylinder_hose_{lower,upper} | cylinder hoses | Shorter one: port C to the lower port.
```

```job
id: steering_gear
title: Steering gear
search: steering gear, steering box, steering gearbox, loose steering, gear box removal
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Steering gear, out and in
- note | Point the wheels straight ahead.
- remove steering.control_valve.stud_nut steering.pitman_arm.nut steering.pitman_arm | Pitman arm
- remove steering.flex_coupling.shaft_bolt | coupling bolt, at the steering shaft
- remove eng.mount.insulator_lh.bolt | left engine mount bolts
- note | Raise the engine half an inch and wedge it. | Lower the engine.
- remove steering.gear.bolt steering.gear | steering gear | Gear centered, wheels straight.
```

```job
id: steering_gear_teardown
title: Steering gear teardown
search: steering gear rebuild, steering box rebuild, worm, ball nut, sector shaft, recirculating ball, steering box leak, sector seal
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Steering gear, on the bench
bench: steering
- remove steering.control_valve.stud_nut steering.pitman_arm.nut steering.pitman_arm | Pitman arm
- remove steering.flex_coupling.shaft_bolt steering.flex_coupling.gear_bolt steering.flex_coupling | flexible coupling
- remove steering.gear.mesh_screw.lock_nut steering.gear.sector_cover.bolt steering.gear.sector_cover steering.gear.cover_gasket | sector cover
- remove steering.gear.mesh_screw steering.gear.sector_shaft | adjusting screw and sector shaft
- remove steering.gear.worm_adjuster.lock_nut steering.gear.worm_adjuster steering.gear.worm_bearing_upper | worm adjuster and upper bearing
- remove steering.gear.worm steering.gear.worm_bearing_lower | worm and lower bearing
- remove steering.gear.ball_guide_clamp.screw steering.gear.ball_guide_clamp steering.gear.ball_guide steering.gear.balls steering.gear.ball_nut | guides, balls and ball nut | All 58 to 62 balls.
- remove steering.gear.sector_seal steering.gear.sector_bearing_{upper,lower} | sector seal and bearings
```

```job
id: pitman_arm
title: Pitman arm
search: pitman arm, pitman, steering arm
src: S6002
basis: Front suspension, disc brakes and steering > Procedures > Steering gear, out and in
- note | Point the wheels straight ahead.
- remove steering.control_valve.stud_nut | control valve stud nut | New cotter pin.
- remove steering.pitman_arm.nut steering.pitman_arm | Pitman arm | Gear centered, wheels straight.
```

```job
id: idler_arm
title: Idler arm
search: idler arm, idler, idler arm bushing, loose steering
src: S6002
basis: Front suspension, disc brakes and steering > Fasteners (no printed procedure)
- remove steering.idler.link_nut | stud nut, at the center link | New cotter pin.
- remove steering.idler.bolt steering.idler | idler arm and bracket
```

```job
id: center_link
title: Center link
search: center link, drag link, relay rod, steering linkage
src: S6002
basis: Front suspension, disc brakes and steering > Parts in the way (no printed procedure)
- after control_valve | control valve
- remove steering.tie_rod_{lh,rh}.inner_nut steering.idler.link_nut steering.assist_cylinder.stud_nut steering.center_link | center link | New cotter pins.
```

```job
id: tie_rod_ends_@
title: Tie rod ends
search: tie rod end, tie rod, tie rods, outer tie rod, inner tie rod, steering linkage
src: S6002
basis: Front suspension, disc brakes and steering > Parts in the way (no printed procedure)
- note | Count the turns as the outer end unscrews. | Set the toe-in, 3/16 in.
- remove steering.tie_rod_@.outer_nut steering.tie_rod_@.sleeve.clamp_bolt steering.tie_rod_@.end | outer end | The same number of turns; new cotter pin.
- remove steering.tie_rod_@.sleeve | adjusting sleeve | Left side: both clamps face the front.
- remove steering.tie_rod_@.inner_nut steering.tie_rod_@.inner | inner end | New cotter pin.
```

```job
id: rag_joint
title: Rag joint
search: rag joint, flexible coupling, flex coupling, steering coupler, steering play
src: S6002
basis: Front suspension, disc brakes and steering > Fasteners (no printed procedure)
- note | Point the wheels straight ahead.
- remove steering.flex_coupling.shaft_bolt steering.flex_coupling.gear_bolt | coupling bolts
- remove steering.gear.bolt | steering gear bolts
- remove steering.flex_coupling | rag joint
```

### Jobs: brakes

```job
id: front_brake_pads_@
title: Front brake pads
search: brake pads, front brakes, front pads, disc brakes, brake job
src: S6001
basis: Front suspension, disc brakes and steering > Procedures > Front brake shoes
- note | Draw some fluid out of the master cylinder. | Pump the pedal hard and top up the fluid.
- remove faxle.@.wheel.lug_nut faxle.@.wheel | wheel
- remove faxle.@.caliper.lower_bolt faxle.@.caliper.upper_bolt | caliper bolts | Upper bolt first; safety wire both.
- note | Push the piston all the way back.
- remove faxle.@.caliper.stabilizer.bolt faxle.@.caliper.stabilizer faxle.@.caliper.anchor_plate.locating_pin faxle.@.caliper.anchor_plate | stabilizer, pins and anchor plate | New rubbers. Final torque with the pedal pressed.
- remove faxle.@.pad_inner | inner pad
- remove faxle.@.caliper.shoe_pin_clip faxle.@.caliper.shoe_pin faxle.@.pad_outer | outer pad
```

```job
id: front_caliper_@
title: Front brake caliper
search: caliper, brake caliper, front caliper, sticking caliper, seized caliper
src: S6001
basis: Front suspension, disc brakes and steering > Procedures > Caliper rebuild
- note | - | Bleed the front brakes.
- remove faxle.@.wheel.lug_nut faxle.@.wheel | wheel
- remove faxle.@.brake_hose.bolt | brake hose bolt | New copper washers.
- remove faxle.@.caliper.lower_bolt faxle.@.caliper.upper_bolt faxle.@.caliper | caliper | Upper bolt first; safety wire both.
```

```job
id: caliper_rebuild_@
title: Caliper rebuild
search: caliper rebuild, caliper seal, caliper piston, leaking caliper, caliper kit
src: S6001
basis: Front suspension, disc brakes and steering > Procedures > Caliper rebuild
- note | - | Bleed the front brakes.
- after front_brake_pads_@ | brake pads
- remove faxle.@.brake_hose.bolt | brake hose bolt | New copper washers.
- note | Blow the piston out with air. Keep your fingers clear.
- remove faxle.@.caliper.piston faxle.@.caliper.piston_boot faxle.@.caliper.piston_seal | piston, boot and seal | Seal wet with brake fluid.
```

```job
id: rear_brake_shoes_@
title: Rear brake shoes
search: rear brakes, brake shoes, drum brakes, rear shoes, brake job
src: S5001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Procedures > Brake shoes
- remove raxle.@.wheel.lug_nut raxle.@.wheel | wheel
- remove raxle.@.drum.retainer raxle.@.drum | brake drum | Shoes just clear of the drum.
- note | Clamp the wheel cylinder. | Take the clamp off.
- remove raxle.@.spring_primary raxle.@.adjuster_cable raxle.@.spring_secondary raxle.@.anchor_plate | primary spring, cable, secondary spring and plate
- remove raxle.@.adjuster_spring raxle.@.adjuster_lever | adjuster spring and lever
- remove raxle.@.hold_down | hold-downs
- remove raxle.@.shoe_primary raxle.@.shoe_secondary | brake shoes and adjuster | Star wheel toward the rear shoe.
```

```job
id: wheel_cylinder_@
title: Rear wheel cylinder
search: wheel cylinder, leaking wheel cylinder, rear brake leak, slave cylinder
src: S5001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Parts in the way (no printed procedure)
- note | - | Bleed the rear brakes.
- after rear_brake_shoes_@ | brake shoes
- remove raxle.@.cylinder_link raxle.@.brake_tube | push rods and brake tube
- remove raxle.@.wheel_cylinder.bolt raxle.@.wheel_cylinder | wheel cylinder
```

```job
id: rear_drums
title: Rear brake drums
search: brake drums, rear drums, drum, stuck drum, turn drums
src: S5001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Procedures > Wheel and drum
- remove raxle.lh.wheel.lug_nut raxle.lh.wheel | left wheel
- remove raxle.lh.drum.retainer raxle.lh.drum | left drum | Shoes just clear of the drum.
- remove raxle.rh.wheel.lug_nut raxle.rh.wheel | right wheel
- remove raxle.rh.drum.retainer raxle.rh.drum | right drum | Shoes just clear of the drum.
```

```job
id: master_cylinder
title: Brake master cylinder
search: master cylinder, brake master cylinder, soft brake pedal, pedal sinks, brake fluid leak
src: S8001
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Master cylinder
- note | Rags under it: brake fluid strips paint. | Bleed the brakes and center the warning valve.
- remove brakes.tube_tie brakes.line_mc_{1,2}.tube_nut brakes.line_mc_{1,2} | two brake tubes
- remove brakes.master_cylinder.nut brakes.master_cylinder | master cylinder
```

```job
id: brake_booster
title: Power brake booster
search: brake booster, power brakes, vacuum booster, hard brake pedal, booster
src: S8001
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Booster
- after master_cylinder | master cylinder
- remove brakes.vacuum_hose.clamp brakes.vacuum_hose | vacuum hose
- remove elec.c28 brakes.push_rod.clip elec.brake_switch | push rod clip and brake light switch
- remove brakes.booster.bolt brakes.booster.nut brakes.booster brakes.booster_gasket | booster | Push rod 0.980–0.995 in past the cylinder's seat.
```

```job
id: proportioning_valve
title: Proportioning valve
search: proportioning valve, rear brakes lock, brake proportioning
src: S8001
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Parts in the way (no printed procedure)
- note | - | Bleed the rear brakes.
- remove brakes.master_cylinder.nut | master cylinder nuts
- remove brakes.line_prop_{in,out}.tube_nut brakes.line_prop_{in,out} | its two tubes
- remove brakes.prop_valve.bolt brakes.prop_valve | proportioning valve
```

```job
id: brake_warning_valve
title: Pressure differential valve
search: distribution block, pressure differential valve, brake warning light, brake light stays on, warning switch, brake valve
src: S8001
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Parts in the way (no printed procedure)
- note | Unplug the warning switch. | Plug in the switch; bleed and center the valve.
- remove brakes.tube_tie brakes.line_mc_{1,2}.tube_nut brakes.line_mc_{1,2} | tubes to the master cylinder
- remove brakes.line_front_{lh,rh}.tube_nut brakes.tube_clip_{1..5}.screw brakes.tube_clip_{1..5} brakes.line_front_{lh,rh} | front brake tubes
- remove brakes.line_rear.tube_nut brakes.tube_clip_rear_{1..4} brakes.tube_clip_6.screw brakes.tube_clip_6 brakes.hose_clip_rear brakes.line_rear | rear brake tube
- remove brakes.dist_block.nut brakes.dist_block | valve and bracket
```

```job
id: front_brake_hose_@
title: Front brake hose
search: brake hose, front brake hose, flex hose, brake line
src: S6001 S8001
basis: Front suspension, disc brakes and steering > Fasteners (no printed procedure)
- note | - | Bleed the front brakes.
- remove faxle.@.wheel.lug_nut faxle.@.wheel | wheel
- remove brakes.line_front_@.tube_nut | tube nuts
- remove faxle.@.brake_hose.bracket_bolt faxle.@.brake_hose.bolt faxle.@.brake_hose | brake hose | New copper washers.
```

```job
id: rear_brake_hose
title: Rear brake hose
search: rear brake hose, brake hose, flex hose, rear brake line
src: S8001 S5011
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Parts in the way (no printed procedure)
- note | - | Bleed the rear brakes.
- remove brakes.line_rear.tube_nut brakes.hose_clip_rear | body tube and clip
- remove raxle.{lh,rh}.brake_tube | axle tubes
- remove raxle.brake_hose.bolt raxle.brake_hose | brake hose and block
```

```job
id: brake_bleeding
title: Bleed the brakes
search: bleed brakes, brake bleeding, spongy pedal, brake fluid flush, air in brakes
src: S8001
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Bleeding
- note | Fill both reservoirs. Never let one run dry. | Fill both reservoirs to 1/4 in from the top.
- show raxle.rh.bleeder | Right rear first.
- show raxle.lh.bleeder | Left rear.
- show faxle.rh.bleeder_screw | Right front.
- show faxle.lh.bleeder_screw | Left front.
- note | If the BRAKE lamp stays lit, center the warning valve.
```

```job
id: parking_brake_adjustment
title: Parking brake adjustment
search: adjust parking brake, emergency brake, e-brake, parking brake loose, handbrake
src: S8001
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Parking brake adjustment
- note | Pedal in its first notch, rear wheels off the ground. | Third notch should hold the car.
- remove brakes.park.equalizer.nut | adjusting and jam nuts | Forward until the wheels drag, then the jam nut.
```

```job
id: parking_brake_cables
title: Rear parking brake cables
search: parking brake cable, emergency brake cable, e-brake cable, parking brake cables
src: S8001 S5001
basis: Rear axle, drum brakes, leaf springs and wheels (Ford 9-inch) > Parts in the way (no printed procedure)
- note | - | Adjust the parking brake.
- remove brakes.park.equalizer.nut brakes.park.connector | equalizer nuts and cable connector
- after rear_brake_shoes_lh | left brake shoes
- after rear_brake_shoes_rh | right brake shoes
- remove brakes.park.cable_bracket_{lh,rh}.clip raxle.{lh,rh}.parking_cable | rear cables
```

```job
id: parking_brake_front_cable
title: Front parking brake cable and pedal
search: parking brake pedal, front parking brake cable, emergency brake pedal, parking brake release
src: S8001
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Parking brake front cable
- note | - | Adjust the parking brake.
- remove brakes.park.equalizer.nut brakes.park.equalizer brakes.park.spring_seat brakes.park.return_spring | equalizer, seat and spring
- remove cabin.kick_panel_lh.screw cabin.kick_panel_lh | left kick panel
- remove brakes.park.ball_clip brakes.park.cable_front.clip brakes.park.cable_front | front cable | Under the fuel line.
- remove brakes.park.pedal.screw brakes.park.pedal | parking brake pedal
```

### Jobs: fuel and exhaust

```job
id: fuel_tank
title: Fuel tank
search: fuel tank, gas tank, drop gas tank, tank leak, rusty tank
src: S8002 S8011
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Fuel tank
- note | Battery off. No flame or hot lamp near. | Look for leaks.
- remove fuel.drain_plug | drain plug | Sealer on the threads.
- remove elec.c29 fuel.tank_hose.clamp fuel.tank_hose | sender wire and fuel hose
- note | Empty the trunk.
- remove fuel.filler_hose.clamp fuel.filler.screw fuel.filler.nut fuel.filler fuel.filler_hose | filler pipe and hose
- remove fuel.tank.screw fuel.tank fuel.tank_seal | fuel tank, through the trunk | New sealing cord; start every screw first.
```

```job
id: fuel_sender
title: Fuel gauge sender
search: fuel sender, sending unit, fuel gauge not working, gas gauge, fuel pickup, tank strainer
src: S8002
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Fuel sender
- note | Battery off. No flame or hot lamp near. | Look for leaks.
- remove fuel.drain_plug | drain plug | Sealer on the threads.
- remove elec.c29 fuel.tank_hose.clamp fuel.tank_hose | sender wire and fuel hose
- remove fuel.lock_ring | lock ring, with a brass drift
- remove fuel.sender | fuel sender | New gasket.
```

```job
id: fuel_filler
title: Fuel filler pipe
search: filler neck, fuel filler, filler pipe, filler hose, gas smell in trunk
src: S8002 S8012
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Fuel tank
- remove fuel.filler_hose.clamp | hose clamps
- remove fuel.filler.screw fuel.filler.nut fuel.filler | gas cap and filler pipe
- remove fuel.filler_hose | filler hose
```

```job
id: fuel_lines
title: Fuel lines
search: fuel line, gas line, fuel lines, fuel hose, fuel leak
src: S8015 S8017
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Parts in the way (no printed procedure)
- note | Battery off. No flame or hot lamp near. | Look for leaks.
- remove fuel.drain_plug | drain plug | Sealer on the threads.
- remove fuel.tank_hose.clamp fuel.tank_hose fuel.pump_hose.clamp fuel.pump_hose | hoses at the tank and the pump
- remove brakes.tube_clip_rear_{1..4} fuel.line_clip_{1..5}.bolt fuel.line_clip_{1..5} | brake tube clips and line clamps
- remove fuel.line_rear fuel.line_front | both fuel lines
```

```job
id: h_pipe
title: H-pipe
search: h-pipe, h pipe, exhaust leak, header pipe, down pipe, manifold gasket, front pipes
src: S8002
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Exhaust, whole system
- remove exhaust.clamp_inlet_{lh,rh}.nut exhaust.clamp_inlet_{lh,rh} | clamps, H-pipe to resonators
- remove exhaust.inlet_pipe.flange_nut_{lh,rh} exhaust.inlet_pipe | H-pipe | New gasket rings. Manifold nuts before any clamp.
```

```job
id: resonators
title: Resonators
search: resonator, resonators, exhaust pipes, glasspack, over axle pipes
src: S8002
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Exhaust, whole system
- note | Let the axle hang, for room over it.
- remove exhaust.hanger_mid_{lh,rh}.screw | hanger screws
- remove exhaust.clamp_inlet_{lh,rh}.nut exhaust.clamp_inlet_{lh,rh} | front clamps
- remove exhaust.clamp_muffler_in_{lh,rh}.nut exhaust.clamp_muffler_in_{lh,rh} | clamps at the muffler
- remove exhaust.resonator_{lh,rh} | resonators and pipes
```

```job
id: muffler
title: Transverse muffler
search: muffler, transverse muffler, loud exhaust, rusted muffler
src: S8002
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Muffler alone
- note | Wire up the four pipes.
- remove exhaust.clamp_muffler_in_{lh,rh}.nut exhaust.clamp_muffler_in_{lh,rh} | inlet clamps
- remove exhaust.clamp_muffler_out_{lh,rh}.nut exhaust.clamp_muffler_out_{lh,rh} | outlet clamps
- remove exhaust.muffler | muffler
```

```job
id: exhaust_tips
title: Exhaust tips
search: exhaust tips, tail pipes, quad tips, gt exhaust tips, chrome tips
src: S8002
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Exhaust, whole system
- remove exhaust.hook_{lh,rh}.screw exhaust.hook_{lh,rh} | J-hooks
- remove exhaust.clamp_tip_{lh,rh}.nut exhaust.clamp_tip_{lh,rh} | tip clamps
- remove exhaust.tip_{lh,rh} | exhaust tips | Level, and even in the valance.
```

```job
id: exhaust_system
title: Exhaust, whole system
search: exhaust, exhaust system, dual exhaust, replace exhaust, whole exhaust
src: S8002
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Exhaust, whole system
- note | Wire up the pipes. | Tighten it all from the front to the back.
- after exhaust_tips | tips
- remove exhaust.clamp_muffler_out_{lh,rh}.nut exhaust.clamp_muffler_out_{lh,rh} exhaust.outlet_pipe_{lh,rh} | outlet pipes
- remove exhaust.clamp_muffler_in_{lh,rh}.nut exhaust.clamp_muffler_in_{lh,rh} exhaust.muffler | muffler
- remove exhaust.hanger_mid_{lh,rh}.screw exhaust.clamp_inlet_{lh,rh}.nut exhaust.clamp_inlet_{lh,rh} exhaust.resonator_{lh,rh} | resonators and pipes
- remove exhaust.inlet_pipe.flange_nut_{lh,rh} exhaust.inlet_pipe | H-pipe | New gasket rings.
```
