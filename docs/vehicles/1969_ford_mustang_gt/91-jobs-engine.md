## Service jobs

The engine, its fuel and ignition, and everything on the front of it. Steps that several jobs share are written the same way in each, so that a long job says them once.

### Jobs: tune-up

```job
id: spark_plugs
title: Spark plugs
search: spark plugs, plugs, tune up, misfire
src: S2002 S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Spark plugs
- remove eng.ign.plug_wire_{1..8} | plug wires | Firing order 1-3-7-2-6-5-4-8, counterclockwise.
- remove eng.ign.plug_{1..8} | spark plugs | Gap 0.034 in.
```

```job
id: plug_wires
title: Spark plug wires
search: plug wires, ignition wires, spark plug leads, firing order, tune up
src: S2003 S2004
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Spark plugs
- remove eng.ign.plug_wire_{1..4} | right plug wires | Keep 3 and 4 in their separate slots.
- remove eng.ign.plug_wire_{5..8} | left plug wires
- remove eng.ign.coil_wire | coil wire
- note | - | Firing order 1-3-7-2-6-5-4-8, counterclockwise.
```

```job
id: cap_rotor
title: Distributor cap and rotor
search: distributor cap, rotor, cap and rotor, tune up
src: S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Points and condenser
- remove eng.ign.plug_wire_{1..8} eng.ign.coil_wire | plug and coil wires | Firing order 1-3-7-2-6-5-4-8, counterclockwise.
- remove eng.ign.cap | distributor cap
- remove eng.ign.rotor | rotor | A few drops of oil on the wick.
```

```job
id: ignition_points
title: Points and condenser
search: points, condenser, breaker points, contact points, dwell, point gap, tune up
src: S2002 S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Points and condenser
- remove eng.ign.cap | distributor cap, wires on
- remove eng.ign.rotor | rotor | A few drops of oil on the wick.
- remove eng.ign.points.screw eng.ign.breaker_arm eng.ign.points | points | Gap 0.017 in, dwell 26–31°. Then set the timing.
- remove eng.ign.condenser.screw eng.ign.condenser | condenser
```

```job
id: ignition_timing
title: Ignition timing
search: timing, set timing, ignition timing, timing light, base timing
src: S2002 S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Timing
- show eng.front.pointer eng.front.damper eng.ign.dist_clamp.bolt | Pointer, damper marks and clamp bolt.
- remove eng.ign.vacuum_hose | distributor vacuum hose
- note | Plug the hose and loosen the clamp bolt. | Tighten the clamp bolt.
- note | Slowest idle: turn the distributor to read 6° before top center.
```

```job
id: air_filter
title: Air filter
search: air filter, air cleaner, filter element, breather filter
src: S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Air cleaner
- remove eng.air.cover.nut eng.air.cover | air cleaner lid | Finger tight.
- remove eng.air.element | filter element | TOP side up.
```

```job
id: oil_change
title: Oil and filter change
search: oil change, change oil, oil filter, drain plug, engine oil
src: S1003 S1026
basis: Engine long block > Specifications (no printed procedure)
- note | - | Refill with 4 qt of oil, plus the filter's share.
- remove eng.oil.drain_plug | oil drain plug
- remove eng.oil.filter | oil filter | Oil its gasket.
```

```job
id: pcv_valve
title: PCV valve
search: pcv valve, pcv hose, crankcase ventilation, smog valve
src: S2009 S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Vacuum hoses (no printed procedure)
- remove eng.vac.pcv_hose | PCV hose
- remove eng.top_rh.pcv_valve | PCV valve
```

```job
id: fuel_filter
title: Fuel filter
search: fuel filter, gas filter, clogged filter
src: S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Carburetor off and on
- note | Cold engine, no flames: fuel will run out. | Start it and look for leaks.
- remove eng.fuel_pump.filter_hose.clamp eng.fuel_pump.filter_hose | fuel hose at the filter
- remove eng.carb.fuel_filter | fuel filter
```

```job
id: accelerator_pump
title: Accelerator pump
search: accelerator pump, pump cup, bog, stumble, hesitation, flat spot, pump piston
src: S2003 S2001
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Carburetor overhaul
bench: eng.carb
- remove eng.carb.fuel_filter eng.carb.choke_link.clip eng.carb.choke_link eng.carb.pump_rod | fuel filter, choke rod and pump rod | Pump rod in hole No. 2.
- remove eng.carb.air_horn.screw eng.carb.air_horn | air horn | Long screw in the left rear hole.
- remove eng.carb.pump_piston | accelerator pump | Stem height 0.480 in.
```

```job
id: idle_mixture
title: Idle speed and mixture screws
search: idle, idle speed, idle mixture, mixture screws, rough idle, adjust carburetor, idle adjustment
src: S2001 S2002
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Carburetor off and on
- note | Count each screw's turns to a light seat. | Warm it up and set 650 rpm.
- remove eng.carb.mixture_screw_rh eng.carb.mixture_screw_lh | idle mixture screws | First setting 1-1/2 turns out.
- remove eng.carb.idle_air_screw | idle air screw | First setting 3-1/2 turns out.
```

```job
id: vacuum_hoses
title: Vacuum hoses
search: vacuum hose, vacuum lines, vacuum diagram, vacuum leak, vacuum routing
src: S2005 S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Vacuum hoses
- remove eng.vac.carb_port_hose | carburetor hose, yellow stripe | Control valve's top port.
- remove eng.vac.manifold_hose | manifold hose, red stripe | Control valve's bottom port.
- remove eng.ign.vacuum_hose | distributor hose, green stripe | Control valve's middle port, marked D.
- remove eng.vac.air_cleaner_hose | air cleaner hose, blue stripe
- remove eng.vac.pcv_hose eng.vac.breather_hose | PCV and breather hoses
- remove brakes.vacuum_hose.clamp brakes.vacuum_hose | brake booster hose
- remove cruise.hose_supply_1 cruise.hose_supply_2 cruise.hose_servo cruise.hose_dump | speed control hoses
- remove ac.vacuum_hose_tank ac.vacuum_hose_valve | A/C hoses
```

### Jobs: engine

```job
id: valve_cover_gaskets
title: Valve cover gaskets, both
search: valve cover gaskets, valve covers, rocker cover gaskets, both valve covers, oil leak top of engine
src: S1008 S1009
basis: Engine long block > Procedures > Valve covers
- remove eng.air.cover.nut eng.vac.air_cleaner_hose eng.vac.breather_hose eng.air | air cleaner
- remove eng.ign.plug_wire_{1..4} | right plug wires | Keep 3 and 4 in their separate slots.
- remove eng.ign.plug_wire_{5..8} | left plug wires
- remove eng.ign.wire_bracket_rh eng.top_rh.pcv_valve | wire bracket and PCV valve
- remove eng.top_rh.valve_cover.bolt eng.top_rh.valve_cover | right valve cover
- remove eng.top_rh.valve_cover_gasket | gasket | Stick it to the cover, not the head.
- remove eng.ign.wire_bracket_lh | wire bracket
- remove eng.top_lh.valve_cover.bolt eng.top_lh.valve_cover | left valve cover
- remove eng.top_lh.valve_cover_gasket | gasket | Stick it to the cover, not the head.
```

```job
id: valve_cover_gasket_rh
title: Valve cover gasket, right
search: valve cover, rocker cover, rocker arm cover, valve cover leak, oil leak top of engine
src: S1008 S1009
basis: Engine long block > Procedures > Valve covers
- remove eng.air.cover.nut eng.vac.air_cleaner_hose eng.vac.breather_hose eng.air | air cleaner
- remove eng.ign.plug_wire_{1..4} | right plug wires | Keep 3 and 4 in their separate slots.
- remove eng.ign.wire_bracket_rh eng.top_rh.pcv_valve | wire bracket and PCV valve
- remove eng.top_rh.valve_cover.bolt eng.top_rh.valve_cover | right valve cover
- remove eng.top_rh.valve_cover_gasket | gasket | Stick it to the cover, not the head.
```

```job
id: valve_cover_gasket_lh
title: Valve cover gasket, left
search: valve cover, rocker cover, rocker arm cover, valve cover leak, oil leak top of engine
src: S1008 S1009
basis: Engine long block > Procedures > Valve covers
- remove eng.air.cover.nut eng.vac.air_cleaner_hose eng.vac.breather_hose eng.air | air cleaner
- remove eng.ign.plug_wire_{5..8} | left plug wires
- remove eng.ign.wire_bracket_lh | wire bracket
- remove eng.top_lh.valve_cover.bolt eng.top_lh.valve_cover | left valve cover
- remove eng.top_lh.valve_cover_gasket | gasket | Stick it to the cover, not the head.
```

```job
id: rockers_pushrods_@
title: Rocker arms and pushrods
search: rocker arms, rockers, pushrods, bent pushrod, rocker nuts, rocker arm replacement, valve train
src: S1008 S1009 S1002
basis: Engine long block > Procedures > Rockers and pushrods
- after valve_cover_gasket_@ | valve cover
- remove eng.top_@.rocker_{1..8}.nut eng.top_@.rocker_{1..8} | rocker arms, kept in order | Each with its valve closed.
- remove eng.top_@.pushrod_{1..8} | pushrods, kept in order
```

```job
id: valve_springs_@
title: Valve springs and stem seals
search: valve springs, valve stem seals, valve seals, retainers, keepers, blue smoke
src: S1003 S1002
basis: Engine long block > Supplies (no printed procedure)
- after rockers_pushrods_@ | rocker arms
- note | Bring each cylinder to top dead center before its valves.
- remove eng.head_@.retainer_{1..8} | retainers and keys
- remove eng.head_@.valve_spring_{1..8} | valve springs
- remove eng.head_@.stem_seal_{1..8} | stem seals
```

```job
id: intake_manifold
title: Intake manifold gasket
search: intake manifold, intake gasket, intake manifold gasket, valley leak, 4v intake
src: S2003 S2004
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Intake manifold
- note | Turn the engine to No. 1 firing top center. | Set the timing: 6° before top center, vacuum hose plugged.
- remove eng.ign.plug_wire_{1..4} | right plug wires | Keep 3 and 4 in their separate slots.
- remove eng.ign.plug_wire_{5..8} | left plug wires
- after distributor | distributor
- note | Drain the coolant. | Refill with 50–50 coolant.
- remove eng.air.cover.nut eng.vac.air_cleaner_hose eng.vac.breather_hose eng.air | air cleaner
- remove cruise.throttle_cable | throttle cable
- remove eng.fuel_pump.filter_hose.clamp eng.fuel_pump.filter_hose | fuel hose at the filter
- remove eng.vac.choke_heat_tube.nut eng.vac.choke_heat_tube eng.vac.choke_air_tube | choke tubes
- remove eng.vac.pcv_hose brakes.vacuum_hose.clamp brakes.vacuum_hose cruise.hose_supply_1 ac.vacuum_hose_tank elec.harness.gauge_w39_engine | vacuum hoses and temperature wire
- remove cooling.upper_hose.clamp cooling.upper_hose | upper radiator hose
- remove cooling.heater_hose_intake.clamp cooling.heater_hose_intake | heater hose at the intake
- remove eng.cool.bypass_hose.clamp eng.cool.bypass_hose | bypass hose
- remove eng.intake.manifold.bolt eng.intake.manifold | intake manifold, carburetor on | Lower it straight down. Tighten again after a hot run.
- remove eng.intake.gasket_{rh,lh} eng.intake.seal_{front,rear} | gaskets and end seals | Sealer at the four corners.
```

```job
id: lifters
title: Lifters
search: lifters, hydraulic lifters, tappets, lifter tick, noisy lifters
src: S1009
basis: Engine long block > Procedures > Tappets
- after intake_manifold | intake manifold
- after rockers_pushrods_rh | right rocker arms
- after rockers_pushrods_lh | left rocker arms
- remove eng.top_rh.tappet_{1..8} eng.top_lh.tappet_{1..8} | lifters, kept in order | Each back on its own lobe.
```

```job
id: exhaust_manifold_rh
title: Exhaust manifold, right
search: exhaust manifold, exhaust leak, manifold leak, ticking exhaust
src: S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Exhaust manifolds
- remove eng.air.cover.nut eng.vac.air_cleaner_hose eng.vac.breather_hose eng.air | air cleaner
- remove eng.vac.choke_heat_tube.nut eng.vac.choke_heat_tube eng.vac.choke_air_tube | choke tubes
- remove eng.exh.shroud.nut eng.exh.shroud | hot-air shroud
- remove exhaust.inlet_pipe.flange_nut_rh | exhaust pipe nuts | A little each, by turns.
- remove eng.exh.manifold_rh.bolt eng.exh.manifold_rh | exhaust manifold | Graphite grease, no gasket.
- remove exhaust.flange_gasket_rh | pipe gasket ring
```

```job
id: exhaust_manifold_lh
title: Exhaust manifold, left
search: exhaust manifold, exhaust leak, manifold leak, ticking exhaust
src: S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Exhaust manifolds
- remove exhaust.inlet_pipe.flange_nut_lh | exhaust pipe nuts | A little each, by turns.
- remove eng.exh.manifold_lh.bolt eng.exh.manifold_lh | exhaust manifold | Graphite grease, no gasket.
- remove exhaust.flange_gasket_lh | pipe gasket ring
```

```job
id: head_gaskets
title: Head gaskets, both
search: head gaskets, both heads, cylinder heads, pull the heads, blown head gasket, head gasket replacement
src: S1008 S1009 S1014
basis: Engine long block > Procedures > Cylinder heads
- after intake_manifold | intake manifold
- after head_gasket_rh | right head
- after head_gasket_lh | left head
```

```job
id: head_gasket_rh
title: Head gasket, right
search: head gasket, cylinder head, pull the head, blown head gasket, head gasket replacement
src: S1008 S1009 S1014
basis: Engine long block > Procedures > Cylinder heads
- after intake_manifold | intake manifold
- after rockers_pushrods_rh | rocker arms
- after exhaust_manifold_rh | exhaust manifold
- after alternator | alternator
- remove eng.acc.alternator_bracket.bolt eng.acc.alternator_bracket | alternator bracket
- remove eng.head_rh.casting.bolt | right cylinder head bolts | Oil the threads. Three passes.
- remove eng.head_rh.casting | right cylinder head
- remove eng.head_rh.gasket | right head gasket
```

```job
id: head_gasket_lh
title: Head gasket, left
search: head gasket, cylinder head, pull the head, blown head gasket, head gasket replacement
src: S1008 S1009 S1014
basis: Engine long block > Procedures > Cylinder heads
- after intake_manifold | intake manifold
- after rockers_pushrods_lh | rocker arms
- after exhaust_manifold_lh | exhaust manifold
- remove eng.acc.belt_ac eng.acc.belt_ps | A/C and power steering belts
- remove elec.c19 eng.acc.compressor_brace.engine_bolt eng.acc.compressor_brace.bolt eng.acc.compressor_brace eng.acc.compressor.bolt eng.acc.compressor | A/C compressor, hoses on
- remove eng.acc.ps_pump.bolt eng.acc.ps_pump | power steering pump, hoses on
- remove elec.harness.ign_w16_coil eng.ign.coil.screw eng.ign.coil eng.ign.coil_bracket.bolt eng.ign.coil_bracket | ignition coil
- remove eng.acc.ps_bracket eng.acc.compressor_bracket.nut eng.acc.compressor_bracket | pump and compressor brackets
- remove eng.head_lh.casting.bolt | left cylinder head bolts | Oil the threads. Three passes.
- remove eng.head_lh.casting | left cylinder head
- remove eng.head_lh.gasket | left head gasket
```

```job
id: harmonic_balancer
title: Harmonic balancer
search: harmonic balancer, damper, vibration damper, crank pulley, crankshaft pulley
src: S1009 S1014
basis: Engine long block > Procedures > Timing cover, chain and front seal
- after radiator | radiator
- remove eng.acc.belt_ac eng.acc.belt_ps | A/C and power steering belts
- remove eng.acc.belt_alternator | alternator belt
- remove eng.acc.crank_pulley.bolt eng.acc.crank_pulley | crankshaft pulley
- remove eng.front.damper.bolt eng.front.damper | damper
```

```job
id: timing_chain
title: Timing chain and front seal
search: timing chain, timing cover, timing gears, timing set, front main seal, front cover gasket, crankshaft seal, chain slack
src: S1008 S1009
basis: Engine long block > Procedures > Timing cover, chain and front seal
- after radiator | radiator
- after water_pump | water pump
- after fuel_pump | fuel pump
- after harmonic_balancer | damper
- remove eng.oil.pan.corner_bolt | oil pan end bolts
- remove eng.front.cover.bolt eng.front.cover.long_bolt eng.front.cover | timing cover | Center it with the damper's hub.
- remove eng.front.cover_gasket | gasket
- note | Turn the crankshaft until the sprocket dots face each other.
- remove eng.front.slinger eng.front.eccentric.bolt eng.front.eccentric eng.front.cam_sprocket | sprockets and chain | Dots face each other.
```

```job
id: camshaft
title: Camshaft
search: camshaft, cam, cam swap, flat cam, worn lobe
src: S1009 S1008
basis: Engine long block > Procedures > Camshaft
- after lifters | lifters
- after timing_chain | timing chain
- after condenser | condenser
- remove eng.front.thrust_plate.bolt eng.front.thrust_plate | thrust plate | Thread locker on the bolts.
- remove eng.cam.camshaft | camshaft
```

```job
id: fuel_pump
title: Fuel pump
search: fuel pump, mechanical fuel pump, gas pump, no fuel, low fuel pressure
src: S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Fuel pump
- note | Turn the engine until the pump's arm is slack. | Start it and look for leaks.
- remove fuel.pump_hose.clamp fuel.pump_hose | hose from the tank
- remove eng.fuel_pump.filter_hose.clamp eng.fuel_pump.filter_hose | fuel hose at the filter
- remove eng.fuel_pump.line.nut eng.fuel_pump.line | fuel line
- remove eng.fuel_pump.pump.bolt eng.fuel_pump.pump | fuel pump | Arm up onto the eccentric.
- remove eng.fuel_pump.gasket | gasket | Sealer on both sides.
```

```job
id: oil_pan
title: Oil pan, engine in the car
search: oil pan, oil pan gasket, pan leak, oil leak under engine
src: S1008 S1009
basis: Engine long block > Procedures > Oil pan, engine in the car
- note | - | Refill with 4 qt of oil, plus the filter's share.
- remove eng.oil.drain_plug | oil drain plug
- remove cooling.shroud.screw | fan shroud screws
- note | Take the engine's weight on a jack and a wood block. | Take the jack away.
- remove eng.mount.insulator_rh.through_bolt eng.mount.insulator_lh.through_bolt | engine mount through bolts
- note | Raise the front of the engine until the pan clears. | Lower the engine onto its mounts.
- remove eng.oil.pan.bolt eng.oil.pan.corner_bolt eng.oil.pan | oil pan
- remove eng.oil.pan_gasket_{rh,lh} eng.oil.pan_seal_{front,rear} | gaskets and end seals | Sealer where cork meets rubber.
```

```job
id: oil_pump
title: Oil pump
search: oil pump, low oil pressure, oil pump drive shaft, pickup screen
src: S1008 S1009
basis: Engine long block > Procedures > Oil pump
- after oil_pan | oil pan
- remove eng.oil.pickup.screw eng.oil.pickup eng.oil.pickup_gasket | pickup tube
- remove eng.oil.pump.bolt eng.oil.pump eng.oil.pump_gasket | oil pump | Fill it with oil first.
- remove eng.oil.pump_shaft | pump drive shaft
```

```job
id: rear_main_seal
title: Rear main seal
search: rear main seal, rear main leak, oil leak bellhousing, rope seal
src: S1008
basis: Engine long block > Procedures > Crankshaft (no printed procedure for the seal alone)
- after oil_pump | oil pump
- remove eng.rot.main_cap_5.bolt eng.rot.main_cap_5 | rear main cap
- remove eng.rot.rear_seal | rear main seal | Lip forward, joints away from the cap's.
```

```job
id: bearings
title: Rod and main bearings
search: rod bearings, main bearings, engine bearings, rod knock, bearing shells
src: S1009 S1014
basis: Engine long block > Procedures > Crankshaft (no printed procedure with the engine in the car)
- after oil_pump | oil pump
- remove eng.rot.cyl_{1..8}.rod_cap.nut eng.rot.cyl_{1..8}.rod_cap eng.rot.cyl_{1..8}.rod_bearing | rod caps and bearings | One at a time.
- remove eng.rot.main_cap_{1..5}.bolt eng.rot.main_cap_{1..5} eng.rot.main_bearing_{1..5} | main caps and bearings | One at a time, No. 3 last.
```

```job
id: engine_mount_@
title: Engine mount
search: engine mount, motor mount, broken motor mount, mount insulator
src: S1018
basis: Engine long block > Fasteners (no printed procedure)
- note | Take the engine's weight on a jack and a wood block. | Take the jack away.
- remove eng.mount.insulator_@.through_bolt eng.mount.insulator_@.bolt eng.mount.insulator_@ | engine mount
```

```job
id: flywheel
title: Flywheel
search: flywheel, resurface flywheel, ring gear, pilot bearing
src: S1018 S1014
basis: Engine long block > Procedures > Flywheel
- remove elec.harness.start_cable_ground | battery ground cable
- remove elec.harness.start_cable_starter eng.acc.starter.bolt eng.acc.starter | starter
- remove driveline.u_bolt_{1,2}.nut driveline.u_bolt_{1,2} driveline.rear_shaft | driveshaft
- remove exhaust.inlet_pipe.flange_nut_lh exhaust.inlet_pipe.flange_nut_rh exhaust.clamp_inlet_lh.nut exhaust.clamp_inlet_rh.nut exhaust.inlet_pipe | H-pipe
- remove trans.shifter.rod_clip_{34,12,rev} trans.shifter.bracket.bolt trans.case.speedo_retainer.bolt trans.case.speedo_retainer | shift rods, shifter and speedometer cable
- note | Support the engine and the transmission. | Take the jacks away.
- remove trans.support.insulator.nut trans.support.crossmember.bolt trans.support.crossmember | transmission crossmember
- remove trans.case.housing.clutch_housing_bolt trans.case | transmission
- remove clutch.fork_spring clutch.trunnion.clip clutch.lower_rod.nut clutch.lower_rod trans.clutch.housing.plate_bolt trans.clutch.housing.engine_bolt trans.clutch.housing | release rod and bellhousing | Set the rod's gap to 0.136 in.
- remove trans.clutch.pressure_plate.bolt trans.clutch.pressure_plate | clutch cover and disc | Center the disc first.
- remove eng.rot.flywheel.bolt eng.rot.flywheel | flywheel | Crosswise, a little at a time.
- remove eng.rot.pilot_bearing | pilot bearing
```

```job
id: engine_removal
title: Pull the 351W engine
search: pull engine, engine removal, remove engine, pull the motor, engine swap, engine out, pull 351w, 351 windsor
src: S1008 S1009 S2003
basis: Engine long block > Procedures > Pull the engine
- after hood | hood
- note | Drain the oil. | Refill with 4 qt of oil, plus the filter's share.
- remove body.monte_carlo_bar.bolt body.monte_carlo_bar body.export_brace.tower_bolt body.export_brace.cowl_bolt body.export_brace | Monte Carlo bar and export brace
- remove elec.harness.start_cable_ground | battery ground cable
- after radiator | radiator
- remove eng.air.cover.nut eng.vac.air_cleaner_hose eng.vac.breather_hose eng.air | air cleaner
- remove eng.cool.fan_clutch.bolt eng.cool.fan_clutch cooling.shroud | fan and shroud
- remove cooling.heater_hose_intake.clamp cooling.heater_hose_intake cooling.heater_hose_return.clamp cooling.heater_hose_return fuel.pump_hose.clamp fuel.pump_hose | heater hoses and fuel hose
- remove brakes.vacuum_hose.clamp brakes.vacuum_hose cruise.hose_supply_1 ac.vacuum_hose_tank cruise.throttle_cable | vacuum hoses and throttle cable
- remove elec.c2 elec.c4 elec.harness.gnd_engine_body | engine plugs and ground strap
- remove eng.acc.belt_ac eng.acc.belt_ps | A/C and power steering belts
- remove elec.c19 eng.acc.compressor_brace.engine_bolt eng.acc.compressor_brace.bolt eng.acc.compressor_brace eng.acc.compressor.bolt eng.acc.compressor | A/C compressor, hoses on
- remove eng.acc.ps_pump.bolt eng.acc.ps_pump | power steering pump, hoses on
- remove exhaust.inlet_pipe.flange_nut_rh exhaust.inlet_pipe.flange_nut_lh | exhaust pipe nuts
- remove clutch.bar_spring clutch.fork_spring clutch.upper_rod.clip clutch.upper_rod clutch.trunnion.clip clutch.frame_bracket.bolt clutch.frame_bracket clutch.equalizer | clutch equalizer bar
- note | Support the transmission and sling the engine. | Take the sling and support away.
- remove elec.harness.start_cable_starter eng.acc.starter.bolt eng.acc.starter trans.clutch.housing.plate_bolt trans.clutch.housing.engine_bolt | starter and bellhousing bolts
- remove eng.mount.insulator_rh.through_bolt eng.mount.insulator_lh.through_bolt | engine mount through bolts
- remove eng | engine | Turn the crankshaft a little if the input shaft hangs up.
```

```job
id: teardown_top
title: Engine teardown: heads, on the bench
search: engine teardown, engine rebuild, top end, heads off, cylinder heads, strip engine
src: S1008 S1009
basis: Engine long block > Procedures > Cylinder heads
bench: eng
- remove eng.air.cover.nut eng.vac.air_cleaner_hose eng.vac.breather_hose eng.air | air cleaner
- remove eng.acc.belt_ac eng.acc.belt_ps | A/C and power steering belts
- remove eng.acc.belt_alternator | alternator belt
- remove eng.ign.cap eng.ign.wire_bracket_{rh,lh} eng.top_rh.pcv_valve eng.vac.pcv_hose | distributor cap, wires and PCV valve
- remove eng.ign.vacuum_hose eng.ign.dist_clamp.bolt eng.ign.dist_clamp eng.ign.distributor | distributor
- remove eng.fuel_pump.filter_hose.clamp eng.fuel_pump.filter_hose | fuel hose at the filter
- remove eng.vac.choke_heat_tube.nut eng.vac.choke_heat_tube eng.vac.choke_air_tube | choke tubes
- remove eng.cool.bypass_hose.clamp eng.cool.bypass_hose | bypass hose
- remove eng.intake.manifold.bolt eng.intake.manifold eng.intake.gasket_{rh,lh} eng.intake.seal_{front,rear} | intake manifold and gaskets | Sealer at the four corners.
- remove eng.exh.shroud.nut eng.exh.shroud eng.exh.manifold_rh.bolt eng.exh.manifold_rh eng.exh.manifold_lh.bolt eng.exh.manifold_lh | exhaust manifolds
- remove eng.acc.alternator_arm.alternator_bolt eng.acc.alternator_arm.pump_bolt eng.acc.alternator_arm | alternator arm
- remove eng.acc.alternator.pivot_bolt eng.acc.alternator eng.acc.alternator_bracket.bolt eng.acc.alternator_bracket | alternator and bracket
- remove eng.acc.ps_pump.bolt eng.acc.ps_pump | power steering pump, hoses on
- remove eng.acc.ps_bracket eng.acc.compressor_brace.engine_bolt eng.acc.compressor_brace.bolt eng.acc.compressor_brace eng.acc.compressor.bolt eng.acc.compressor eng.ign.coil.screw eng.ign.coil eng.ign.coil_bracket.bolt eng.ign.coil_bracket eng.acc.compressor_bracket.nut eng.acc.compressor_bracket | compressor, coil and brackets
- remove eng.top_rh.valve_cover.bolt eng.top_rh.valve_cover eng.top_rh.valve_cover_gasket eng.top_lh.valve_cover.bolt eng.top_lh.valve_cover eng.top_lh.valve_cover_gasket | valve covers and gaskets
- remove eng.top_rh.rocker_{1..8}.nut eng.top_rh.rocker_{1..8} eng.top_rh.pushrod_{1..8} eng.top_lh.rocker_{1..8}.nut eng.top_lh.rocker_{1..8} eng.top_lh.pushrod_{1..8} | rocker arms and pushrods, kept in order
- remove eng.head_rh.casting.bolt eng.head_rh.casting eng.head_rh.gasket | right head and gasket | Oil the bolt threads. Three passes.
- remove eng.head_lh.casting.bolt eng.head_lh.casting eng.head_lh.gasket | left head and gasket | Oil the bolt threads. Three passes.
```

```job
id: teardown_bottom
title: Engine teardown: oil pan and pump, on the bench
search: engine teardown, engine rebuild, oil pan, oil pump, bottom end
src: S1008 S1009
basis: Engine long block > Procedures > Oil pump
bench: eng
- remove eng.oil.pan.bolt eng.oil.pan.corner_bolt eng.oil.pan | oil pan
- remove eng.oil.pan_gasket_{rh,lh} eng.oil.pan_seal_{front,rear} | gaskets and end seals | Sealer where cork meets rubber.
- remove eng.oil.pickup.screw eng.oil.pickup eng.oil.pickup_gasket | pickup tube
- remove eng.oil.pump.bolt eng.oil.pump eng.oil.pump_gasket | oil pump | Fill it with oil first.
- remove eng.oil.pump_shaft | pump drive shaft
```

```job
id: teardown_front
title: Engine teardown: timing chain, on the bench
search: engine teardown, engine rebuild, timing chain, timing cover, front end of engine
src: S1008 S1009
basis: Engine long block > Procedures > Timing cover, chain and front seal
bench: eng
- after teardown_bottom | oil pan and pump
- remove eng.acc.belt_ac eng.acc.belt_ps | A/C and power steering belts
- remove eng.acc.belt_alternator | alternator belt
- remove eng.cool.fan_clutch.bolt eng.cool.fan_clutch | fan and clutch
- remove eng.cool.pulley | water pump pulley
- remove eng.cool.bypass_hose.clamp eng.cool.bypass_hose | bypass hose
- remove eng.acc.ps_pump.bolt eng.acc.ps_pump | power steering pump, hoses on
- remove eng.acc.alternator_arm.alternator_bolt eng.acc.alternator_arm.pump_bolt eng.acc.alternator_arm | alternator arm
- remove eng.acc.idler_bracket.bolt eng.acc.idler_bracket | A/C idler bracket
- remove eng.cool.water_pump.bolt eng.cool.water_pump | water pump | Each bolt length back in its own hole.
- remove eng.cool.water_pump_gasket | gasket | Sealer on both sides.
- remove eng.fuel_pump.filter_hose.clamp eng.fuel_pump.filter_hose | fuel hose at the filter
- remove eng.fuel_pump.line.nut eng.fuel_pump.line eng.fuel_pump.pump.bolt eng.fuel_pump.pump eng.fuel_pump.gasket | fuel pump and line
- remove eng.acc.crank_pulley.bolt eng.acc.crank_pulley | crankshaft pulley
- remove eng.front.damper.bolt eng.front.damper | damper
- remove eng.front.cover.bolt eng.front.cover.long_bolt eng.front.cover | timing cover | Center it with the damper's hub.
- remove eng.front.cover_gasket | gasket
- remove eng.front.slinger eng.front.eccentric.bolt eng.front.eccentric eng.front.cam_sprocket | sprockets and chain | Dots face each other.
```

```job
id: pistons_rods
title: Pistons and rods, engine out
search: pistons, rods, rings, piston rings, rod bearings, engine rebuild
src: S1008 S1009
basis: Engine long block > Procedures > Pistons and rods
bench: eng
- after teardown_top | heads
- after teardown_bottom | oil pan and pump
- remove eng.rot.cyl_{1..8}.rod_cap.nut eng.rot.cyl_{1..8}.rod_cap | rod caps, kept with their rods
- remove eng.rot.cyl_{1..8} | pistons and rods | Notch to the front, ring gaps staggered.
```

```job
id: crankshaft
title: Crankshaft, engine out
search: crankshaft, crank, main bearings, engine rebuild, short block
src: S1008 S1009
basis: Engine long block > Procedures > Crankshaft
bench: eng
- after teardown_front | timing chain
- remove eng.rot.flywheel.bolt eng.rot.flywheel eng.rot.rear_plate | flywheel and rear plate | Crosswise, a little at a time.
- remove eng.rot.cyl_{1..8}.rod_cap.nut eng.rot.cyl_{1..8}.rod_cap | rod caps, kept with their rods
- remove eng.rot.main_cap_{1..5}.bolt eng.rot.main_cap_{1..5} | main caps, kept in order | In thirds, No. 3 last.
- remove eng.rot.crankshaft | crankshaft | End play 0.004–0.008 in.
- remove eng.rot.rear_seal eng.rot.main_bearing_{1..5} | rear seal and main bearings | Lip forward, joints away from the cap's.
```

```job
id: engine_teardown
title: Engine teardown, complete
search: engine teardown, engine rebuild, strip engine, 351w rebuild, bare block, overhaul
src: S1008 S1009
basis: Engine long block > Procedures > Crankshaft
bench: eng
- after teardown_top | heads
- remove eng.top_rh.tappet_{1..8} eng.top_lh.tappet_{1..8} | lifters, kept in order
- after teardown_front | timing chain
- remove eng.front.thrust_plate.bolt eng.front.thrust_plate eng.cam.camshaft | thrust plate and camshaft | Thread locker on the bolts.
- after crankshaft | crankshaft
- after pistons_rods | pistons and rods
- remove eng.cam.bearing eng.cam.rear_plug | cam bearings and rear plug
- remove eng.block.gallery_plug_{1..3} eng.block.drain_plug_{rh,lh} | block plugs | Sealer on the gallery plugs.
```

### Jobs: carburetor

```job
id: carburetor
title: Carburetor
search: carburetor, carb, autolite 4300, remove carburetor, replace carburetor, 4 barrel, 4v
src: S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Carburetor off and on
- remove eng.air.cover.nut eng.vac.air_cleaner_hose eng.vac.breather_hose eng.air | air cleaner
- remove cruise.throttle_cable | throttle cable
- remove eng.fuel_pump.filter_hose.clamp eng.fuel_pump.filter_hose | fuel hose at the filter
- remove eng.vac.carb_port_hose | distributor vacuum hose
- remove eng.vac.choke_heat_tube.nut eng.vac.choke_heat_tube eng.vac.choke_air_tube | choke tubes
- remove eng.carb.nut eng.carb | carburetor | Nuts crosswise, a little at a time.
- remove eng.intake.carb_gasket | gasket
```

```job
id: carb_spacer
title: Carburetor spacer and gaskets
search: carburetor spacer, carb spacer, base gasket, vacuum leak, pcv spacer
src: S2009 S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Carburetor off and on
- after carburetor | carburetor
- remove eng.vac.pcv_hose | PCV hose
- remove eng.intake.spacer eng.intake.spacer_gasket | spacer and gasket
```

```job
id: carb_rebuild
title: Autolite 4300 rebuild
search: carburetor rebuild, carb rebuild, 4300 rebuild, autolite 4300, carb kit, carb overhaul
src: S2003 S2001
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Carburetor overhaul
bench: eng.carb
- remove eng.carb.fuel_filter eng.carb.choke_link.clip eng.carb.choke_link eng.carb.pump_rod | fuel filter, choke rod and pump rod | Pump rod in hole No. 2.
- remove eng.carb.air_horn.screw eng.carb.air_horn | air horn | Long screw in the left rear hole.
- remove eng.carb.air_horn_gasket | gasket
- remove eng.carb.float_pin eng.carb.float | float | 13/16 in from the gasket face, air horn upside down.
- remove eng.carb.needle_seat eng.carb.aux_valve | needle and seat, auxiliary valve | Auxiliary valve 1/16 in.
- remove eng.carb.pump_piston eng.carb.power_piston | pump and power piston | Pump stem height 0.480 in.
- remove eng.carb.main_jet_{rh,lh} eng.carb.power_valve | jets and power valve
- remove eng.carb.pump_discharge eng.carb.pump_inlet_check | pump check valves
- remove eng.carb.idle_air_screw | idle air screw | First setting 3-1/2 turns out.
- remove eng.carb.throttle_body.screw eng.carb.main_body eng.carb.flange_gasket | main body and gasket
- remove eng.carb.choke_cap.screw eng.carb.choke_cap eng.carb.choke_cap_gasket eng.carb.pulldown | choke cap and pulldown piston | Cap back on its mark.
- remove eng.carb.mixture_screw_{rh,lh} eng.carb.dashpot.nut eng.carb.dashpot | mixture screws and dashpot | First setting 1-1/2 turns out.
```

```job
id: carb_float
title: Carburetor floats and needle
search: float, floats, needle and seat, flooding, carb flooding, float level, stuck float
src: S2003 S2001
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Carburetor overhaul
bench: eng.carb
- remove eng.carb.fuel_filter eng.carb.choke_link.clip eng.carb.choke_link eng.carb.pump_rod | fuel filter, choke rod and pump rod | Pump rod in hole No. 2.
- remove eng.carb.air_horn.screw eng.carb.air_horn | air horn | Long screw in the left rear hole.
- remove eng.carb.air_horn_gasket | gasket
- remove eng.carb.float_pin eng.carb.float | float | 13/16 in from the gasket face, air horn upside down.
- remove eng.carb.needle_seat eng.carb.aux_valve | needle and seat, auxiliary valve | Auxiliary valve 1/16 in.
```

```job
id: carb_jets
title: Carburetor jets and power valve
search: jets, main jets, power valve, rejet, running rich, running lean
src: S2003 S2001
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Carburetor overhaul
bench: eng.carb
- remove eng.carb.fuel_filter eng.carb.choke_link.clip eng.carb.choke_link eng.carb.pump_rod | fuel filter, choke rod and pump rod | Pump rod in hole No. 2.
- remove eng.carb.air_horn.screw eng.carb.air_horn | air horn | Long screw in the left rear hole.
- remove eng.carb.air_horn_gasket | gasket
- remove eng.carb.main_jet_{rh,lh} | main jets
- remove eng.carb.power_valve | power valve
```

```job
id: choke_cap
title: Choke cap
search: choke, choke cap, choke thermostat, choke spring, automatic choke, hard cold start
src: S2003 S2001
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Carburetor overhaul
- remove eng.vac.choke_heat_tube.nut eng.vac.choke_heat_tube | choke heat tube
- remove eng.carb.choke_cap.screw eng.carb.choke_cap eng.carb.choke_cap_gasket | choke cap | Back on its mark.
```

### Jobs: cooling and belts

```job
id: radiator
title: Radiator
search: radiator, radiator replacement, remove radiator, radiator leak, fan shroud
src: S3014
basis: Engine accessories, cooling and air conditioning > Procedures > Radiator
- note | Drain the coolant. | Refill with 50–50 coolant.
- remove cooling.upper_hose.clamp cooling.upper_hose | upper radiator hose
- remove cooling.lower_hose.clamp cooling.lower_hose | lower radiator hose
- remove cooling.overflow_hose | overflow hose
- remove cooling.shroud.screw | fan shroud screws
- remove cooling.mount.bolt cooling.mount.upper cooling.radiator | upper bracket and radiator
```

```job
id: radiator_hoses
title: Radiator hoses
search: radiator hose, upper hose, lower hose, bypass hose, coolant hose, coolant leak
src: S3014
basis: Engine accessories, cooling and air conditioning > Procedures > Radiator
- note | Drain the coolant. | Refill with 50–50 coolant.
- remove cooling.upper_hose.clamp cooling.upper_hose | upper radiator hose
- remove cooling.lower_hose.clamp cooling.lower_hose | lower radiator hose
- remove eng.cool.bypass_hose.clamp eng.cool.bypass_hose | bypass hose
```

```job
id: heater_hoses
title: Heater hoses
search: heater hose, heater hoses, coolant leak
src: S3027
basis: Engine accessories, cooling and air conditioning > Fasteners (no printed procedure)
- note | Drain the coolant. | Refill with 50–50 coolant.
- remove cooling.heater_hose_intake.clamp cooling.heater_hose_intake | heater hose at the intake
- remove cooling.heater_hose_core.clamp cooling.heater_hose_core | heater hose at the core
- remove cooling.heater_hose_return.clamp cooling.heater_hose_return | heater hose at the water pump
```

```job
id: thermostat
title: Thermostat
search: thermostat, overheating, water outlet, thermostat housing, gooseneck
src: S3014 S3012
basis: Engine accessories, cooling and air conditioning > Procedures > Thermostat
- note | Drain the coolant. | Refill with 50–50 coolant.
- remove cooling.upper_hose.clamp cooling.upper_hose | upper radiator hose
- remove eng.vac.carb_port_hose eng.vac.manifold_hose eng.ign.vacuum_hose | control valve's vacuum hoses | Yellow top, green middle, red bottom.
- remove eng.cool.thermostat_housing.bolt eng.cool.thermostat_housing | thermostat housing
- remove eng.cool.thermostat_gasket eng.cool.thermostat | gasket and thermostat | TOP mark up. Sealer on the gasket.
```

```job
id: water_pump
title: Water pump
search: water pump, coolant leak water pump, water pump replacement
src: S3014
basis: Engine accessories, cooling and air conditioning > Procedures > Water pump
- note | Drain the coolant. | Refill with 50–50 coolant.
- remove cooling.shroud.screw | fan shroud screws
- remove eng.acc.belt_ac eng.acc.belt_ps | A/C and power steering belts
- remove eng.acc.belt_alternator | alternator belt
- remove eng.cool.fan_clutch.bolt eng.cool.fan_clutch | fan and clutch
- remove eng.cool.pulley | water pump pulley
- remove cooling.lower_hose.clamp cooling.lower_hose | lower radiator hose
- remove cooling.heater_hose_return.clamp cooling.heater_hose_return | heater hose at the water pump
- remove eng.cool.bypass_hose.clamp eng.cool.bypass_hose | bypass hose
- remove eng.acc.ps_pump.bolt eng.acc.ps_pump | power steering pump, hoses on
- remove eng.acc.idler_bracket.bolt eng.acc.idler_bracket | A/C idler bracket
- remove eng.acc.alternator_arm.alternator_bolt eng.acc.alternator_arm.pump_bolt eng.acc.alternator_arm | alternator arm
- remove eng.cool.water_pump.bolt eng.cool.water_pump | water pump | Each bolt length back in its own hole.
- remove eng.cool.water_pump_gasket | gasket | Sealer on both sides.
```

```job
id: fan_clutch
title: Fan and fan clutch
search: fan clutch, cooling fan, fan, overheating at idle
src: S3014 S3012
basis: Engine accessories, cooling and air conditioning > Procedures > Fan and fan clutch
- remove cooling.shroud.screw | fan shroud screws
- remove eng.cool.fan.bolt eng.cool.fan | fan
- remove eng.cool.fan_clutch.bolt eng.cool.fan_clutch | fan clutch
```

```job
id: drive_belts
title: Drive belts
search: belts, fan belt, alternator belt, power steering belt, ac belt, squealing belt, belt tension
src: S3012
basis: Engine accessories, cooling and air conditioning > Procedures > Drive belts
- note | Loosen the idler, steering pump and alternator. | Set the tension: new 110–140 lb, used 80–110 lb.
- remove eng.acc.belt_ac | A/C belt
- remove eng.acc.belt_ps | power steering belt
- remove eng.acc.belt_alternator | alternator belt
```

```job
id: alternator
title: Alternator
search: alternator, not charging, charging problem, alternator replacement
src: S3012
basis: Engine accessories, cooling and air conditioning > Procedures > Alternator
- remove elec.harness.start_cable_ground | battery ground cable
- remove elec.c2 | alternator plug
- remove eng.acc.belt_ac eng.acc.belt_ps | A/C and power steering belts
- remove eng.acc.belt_alternator | alternator belt
- remove eng.acc.alternator_arm.alternator_bolt eng.acc.alternator.pivot_bolt eng.acc.alternator | alternator | Set the belt, then tighten.
```

```job
id: starter
title: Starter
search: starter, starter motor, no crank, starter replacement
src: S3012
basis: Engine accessories, cooling and air conditioning > Procedures > Starter
- remove elec.harness.start_cable_ground | battery ground cable
- remove elec.harness.start_cable_starter | starter cable
- remove eng.acc.starter.bolt eng.acc.starter | starter
```

```job
id: power_steering_pump
title: Power steering pump
search: power steering pump, steering pump whine, power steering leak
src: S3014
basis: Engine accessories, cooling and air conditioning > Procedures > Power steering pump
- note | Catch the fluid from the hoses. | Fill it. Turn the wheel lock to lock, running, to bleed.
- remove eng.acc.belt_ac eng.acc.belt_ps | A/C and power steering belts
- remove steering.pressure_hose.pump_nut steering.return_hose.clamp | hoses at the pump
- remove eng.acc.ps_pump.bolt eng.acc.ps_pump | power steering pump
```

```job
id: ac_compressor
title: A/C compressor
search: ac compressor, air conditioning compressor, york compressor, tecumseh, a/c not cold
src: S3015 S3016
basis: Engine accessories, cooling and air conditioning > Procedures > Compressor
- note | Have a certified shop recover the refrigerant. | Have it evacuated, charged and leak-tested.
- remove eng.acc.belt_ac | A/C belt
- remove ac.suction_hose.nut ac.discharge_hose.nut | hose nuts | New O-rings, oiled.
- remove elec.c19 eng.acc.compressor_brace.engine_bolt eng.acc.compressor_brace.bolt eng.acc.compressor_brace | clutch wire and side brace
- remove eng.acc.compressor.bolt eng.acc.compressor | compressor | Match its oil to what came out.
```

```job
id: ac_clutch
title: A/C clutch
search: ac clutch, magnetic clutch, compressor clutch, clutch coil, clutch bearing, a/c not engaging
src: S3013 S3016
basis: Engine accessories, cooling and air conditioning > Procedures > A/C clutch
- remove eng.acc.belt_ac elec.c19 | A/C belt and clutch wire
- remove eng.acc.clutch_plate.bolt eng.acc.clutch_plate | clutch plate | Key in place.
- note | Push the pulley off its taper with a 5/8-11 bolt.
- remove eng.acc.clutch_pulley | clutch pulley
- remove eng.acc.clutch_coil.screw eng.acc.clutch_coil | clutch coil
```

```job
id: idler_pulley
title: A/C idler pulley
search: idler pulley, idler bearing, ac belt tensioner, squeak
src: S3014
basis: Engine accessories, cooling and air conditioning > Procedures > Drive belts
- remove eng.acc.belt_ac | A/C belt
- remove eng.acc.idler_bracket.bolt eng.acc.idler_bracket | A/C idler bracket
```

```job
id: condenser
title: A/C condenser
search: ac condenser, condenser, condenser leak
src: S3013
basis: Engine accessories, cooling and air conditioning > Procedures > Condenser and receiver-drier
- note | Have a certified shop recover the refrigerant. | Have it evacuated, charged and leak-tested.
- remove ac.discharge_hose.nut ac.discharge_hose ac.condenser_tube.nut ac.condenser_tube | refrigerant lines | New O-rings, oiled.
- remove ac.condenser.screw ac.condenser | condenser
```

```job
id: drier
title: A/C receiver-drier
search: receiver drier, drier, dryer, ac drier
src: S3013
basis: Engine accessories, cooling and air conditioning > Procedures > Condenser and receiver-drier
- note | Have a certified shop recover the refrigerant. | Have it evacuated, charged and leak-tested.
- remove ac.condenser_tube.nut ac.condenser_tube | condenser tube
- remove ac.hose_strap_{1..4} ac.hose_clamp.screw ac.hose_clamp ac.liquid_hose.nut ac.liquid_hose | liquid hose | New O-rings, oiled.
- remove ac.drier.screw ac.drier | receiver-drier | Open it last.
```

```job
id: heater_valve
title: Heater control valve
search: heater valve, heater control valve, no heat, heater stuck on
src: S3027
basis: Engine accessories, cooling and air conditioning > Fasteners (no printed procedure)
- note | Drain the coolant. | Refill with 50–50 coolant.
- remove cooling.heater_hose_intake.clamp cooling.heater_hose_intake | heater hose at the intake
- remove cooling.heater_hose_core.clamp cooling.heater_hose_core | heater hose at the core
- remove ac.vacuum_hose_valve cooling.heater_valve | vacuum hose and heater valve
```

```job
id: heater_core
title: Heater core
search: heater core, heater core leak, heater box, wet carpet, foggy windshield
src: S3030
basis: Engine accessories, cooling and air conditioning > Parts in the way (no printed procedure)
- after evaporator | heater and A/C case
- remove ac.case_lower.screw ac.case_lower | lower half of the case
- remove cooling.heater_core | heater core
```

### Jobs: ignition

```job
id: distributor
title: Distributor
search: distributor, distributor removal, stab distributor, oil leak distributor
src: S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Distributor off and on
- note | Turn the engine to No. 1 firing top center. | Set the timing: 6° before top center, vacuum hose plugged.
- remove eng.ign.cap | distributor cap, wires on
- note | Mark the rotor on the body, and the body on the block. | Check both marks line up.
- remove eng.ign.vacuum_hose elec.harness.ign_points | vacuum hose and points wire
- remove eng.ign.dist_clamp.bolt eng.ign.dist_clamp | hold-down clamp | Snug only, until the timing is set.
- remove eng.ign.distributor | distributor | Start the rotor an inch counterclockwise of its mark.
```

```job
id: distributor_rebuild
title: Distributor rebuild, on the bench
search: distributor rebuild, distributor overhaul, advance weights, advance springs, curve distributor, breaker plate
src: S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Distributor, bench overhaul
bench: eng
- remove eng.ign.cap eng.ign.rotor | cap and rotor
- remove eng.ign.points.screw eng.ign.breaker_arm eng.ign.points eng.ign.condenser.screw eng.ign.condenser | points and condenser | Gap 0.017 in.
- remove eng.ign.vacuum_hose eng.ign.vacuum_advance.screw eng.ign.vacuum_advance | vacuum advance
- remove eng.ign.breaker_plate eng.ign.sub_plate.screw eng.ign.sub_plate | advance plate and fixed plate
- remove eng.ign.cam eng.ign.weight_{1,2} | cam, weights and springs | Each spring back where it was.
- remove eng.ign.dist_clamp.bolt eng.ign.dist_clamp eng.ign.distributor | housing and shaft
```

```job
id: vacuum_advance
title: Vacuum advance
search: vacuum advance, advance diaphragm, vacuum can, pinging
src: S2003
basis: Induction, ignition, exhaust manifolds and fuel pump > Procedures > Distributor, bench overhaul
- remove eng.ign.cap | distributor cap, wires on
- remove eng.ign.rotor | rotor | A few drops of oil on the wick.
- remove eng.ign.vacuum_hose | vacuum hose
- remove eng.ign.vacuum_advance.screw eng.ign.vacuum_advance | vacuum advance | Hook its rod to the plate.
```

```job
id: ignition_coil
title: Ignition coil
search: coil, ignition coil, no spark, weak spark
src: S2003 S2006
basis: Induction, ignition, exhaust manifolds and fuel pump > Fasteners (no printed procedure)
- remove eng.ign.coil_wire elec.harness.ign_w16_coil elec.harness.ign_points | coil wires
- remove eng.ign.coil.screw eng.ign.coil | coil
```
