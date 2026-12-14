## Service jobs

### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `body.hood.scoop` | `elec.harness.turn_hood_lh elec.harness.turn_hood_rh` | `body.hood.turn_lamp_lh body.hood.turn_lamp_rh` | Two wires run to the lamps in it | U | — |
| `body.hood.turn_lamp_{lh,rh}` | `elec.harness.turn_hood_{lh,rh}` | — | Its wire | U | — |
| `body.hood_pin_{lh,rh}` | `body.hood_clip_{lh,rh}` | — | The clip goes through it | C | S7003 |
| `body.grille` | `body.headlamp_lh.door body.headlamp_rh.door body.headlamp_lh.lamp_inner body.headlamp_rh.lamp_inner` | — | The doors cover its ends and the inner lamps stand in it | U | — |
| `body.bumper_front_bracket_{lh,rh}` | `body.bumper_front` | — | The bumper bolts to it | U | — |
| `body.bumper_rear_bracket_{lh,rh}` | `body.bumper_rear` | — | The bumper bolts to it | U | — |
| `body.door_lh` | `body.door_hinge_lh_upper.bolt body.door_hinge_lh_lower.bolt` | `cabin.door_panel_lh body.mirror` | Hung on two hinges; its panel and mirror go with it | U | — |
| `body.door_rh` | `body.door_hinge_rh_upper.bolt body.door_hinge_rh_lower.bolt` | `cabin.door_panel_rh` | Hung on two hinges; its panel goes with it | U | — |
| `body.door_hinge_{lh,rh}_upper` | `body.door_{lh,rh}` | — | The door hangs on it | U | — |
| `body.door_hinge_{lh,rh}_lower` | `body.door_{lh,rh}` | — | The door hangs on it | U | — |
| `body.door_{lh,rh}.glass` | `cabin.door_panel_{lh,rh} body.door_{lh,rh}.belt_seal` | — | Lifts out of the door, from inside | U | — |
| `body.door_{lh,rh}.handle` | `cabin.door_panel_{lh,rh}` | — | Fixed from inside the door | U | — |
| `body.door_{lh,rh}.lock` | `cabin.door_panel_{lh,rh}` | — | Fixed from inside the door | U | — |
| `body.door_{lh,rh}.latch` | `cabin.door_panel_{lh,rh}` | — | Inside the door | U | — |
| `body.deck_lid_hinge_{lh,rh}` | `body.deck_lid body.deck_lid_torsion_bar_{lh,rh}` | — | The lid hangs on it and the bar winds it up | U | — |
| `body.spoiler` | `body.spoiler.pedestal_lh.nut body.spoiler.pedestal_rh.nut` | — | Two nuts a side, from inside the trunk; the wing lifts with its pedestals | B | S7007 |
| `body.louver` | `body.louver.hinge_lh.roof_screw body.louver.hinge_rh.roof_screw` | — | Two screws at each hinge; the set lifts off whole | B | S7008 |
| `body.tail_lamp_{lh,rh}.lens_{inner,middle,outer}` | `body.tail_lamp_{lh,rh}.bezel_{inner,middle,outer}` | — | Behind its bezel | U | — |
| `body.gas_cap` | `fuel.filler.screw` | — | The filler's screws hold it too | B | S8012 |
| `cabin.wheel.pad` | — | `cabin.wheel.emblem` | The emblem is set in it | U | — |
| `cabin.column.turn_lever` | `elec.c22` | — | The speed control button's wires run down it | U | — |
| `cabin.dash.passenger_panel` | `cabin.dash.pad` | — | Screwed to the pad from behind | C | S7524 |
| `cabin.dash.clock` | `cabin.dash.pad` | — | In the panel that comes off with the pad | C | S7524 |
| `cabin.dash.cluster.lens` | `in the truck: cabin.dash.cluster_bezel` | — | Behind the gauge panel; the cluster comes out for it | U | — |
| `cabin.pedals.gas` | `in the truck: cruise.throttle_cable` | — | The cable hooks to the top of its arm | U | — |
| `cabin.console.trim_plate` | `trans.shifter.knob` | — | The plate lifts off over the lever | U | — |
| `cabin.seat_{lh,rh}.back` | `cabin.seat_{lh,rh}.hinge_cover` | — | The covers hide its hinge bolts | U | — |
| `elec.brake_switch` | `elec.c28 brakes.push_rod.clip` | — | Plugged in, and held on the pedal pin by the clip | A | S7516 |
| `elec.light_switch` | `elec.c8 cabin.dash.light_knob` | — | Goes out behind the dash, less its knob | U | — |
| `elec.ignition_switch` | `elec.c7 cabin.dash.ignition_bezel` | — | Goes out behind the dash, less its bezel | U | — |
| `elec.wiper_switch` | `elec.c12 cabin.dash.wiper_knob` | — | Goes out behind the dash, less its knob | U | — |
| `elec.dimmer_switch` | `elec.c9` | — | Its plug | U | — |
| `elec.wiper_motor` | `elec.c13` | — | Its plug | U | — |
| `elec.fuse_panel` | `elec.harness.start_cable_ground` | — | Its feed is always live | U | — |
| `elec.horn_{lh,rh}` | `elec.harness.horn_out` | — | Its wire | U | — |
| `elec.horn_relay` | `elec.harness.horn_feed elec.harness.horn_w482 elec.harness.horn_out` | — | Three wires, one always live | U | — |
| `elec.harness.ign_w16_pink` | `elec.c4 elec.c6` | — | Runs from one plug to the other | B | S8501 |
| `ac.blower_resistor` | `elec.c17` | — | Its plug | B | S8506 |

### Jobs: electrical

```job
id: battery
title: Battery
search: battery, dead battery, battery replacement, battery cables, battery terminals, ground cable, slow crank, cranks slowly
src: S8512 S8517
basis: Electrical > Parts in the way (no printed procedure)
- remove elec.harness.start_cable_ground | ground cable | Clean both ends.
- remove elec.harness.start_cable_battery | positive cable
- remove elec.battery_clamp.nut elec.battery_clamp | hold-down clamp
- remove elec.battery | battery
```

```job
id: starter_relay
title: Starter relay
search: starter relay, starter solenoid, fender solenoid, no crank, will not crank, clicking no start
src: S8512 S8517
basis: Electrical > Procedures > Regulator or relay replacement
- remove elec.harness.start_cable_ground | battery ground cable
- remove elec.harness.start_w32_relay elec.harness.ign_w262_relay | small wires | Red / blue on S, brown on I.
- remove elec.harness.start_cable_battery elec.harness.pwr_w37_main elec.harness.chg_w38 elec.harness.chg_w152 elec.harness.start_cable_starter | cables and feed wires
- remove elec.starter_relay.screw elec.starter_relay | starter relay | Bare metal: it grounds through its screws.
```

```job
id: regulator
title: Voltage regulator
search: voltage regulator, regulator, not charging, alt light on, overcharging, charging
src: S8512 S8517
basis: Electrical > Procedures > Regulator or relay replacement
- remove elec.harness.start_cable_ground | battery ground cable
- remove elec.regulator_shield.screw elec.regulator_shield | splash shield
- remove elec.c3 | plug
- remove elec.regulator.screw elec.regulator | regulator | Clean the paint under the screws.
```

```job
id: resistor_wire
title: Ignition resistor wire
search: resistor wire, pink wire, resistance wire, ballast resistor, dies when key released, points burning
src: S8501 S8512
basis: Electrical > How the ignition feed works (no printed procedure)
- remove elec.harness.start_cable_ground | battery ground cable
- remove elec.c4 | firewall plug
- remove elec.c6 | tachometer plug
- remove elec.harness.ign_w16_pink | pink resistance wire | 1.30–1.40 ohms. Never plain wire.
```

```job
id: gauge_limiter
title: Instrument voltage limiter
search: instrument voltage limiter, voltage limiter, cluster voltage regulator, constant voltage regulator, gauges dead, gauges not working, fuel gauge, temp gauge
src: S7501 S8520
basis: Interior > Procedures > Instrument cluster
- after instrument_cluster | instrument cluster
- remove elec.gauge_limiter | voltage limiter
```

```job
id: front_ground
title: Headlamp ground
search: headlamp ground, headlight ground, front ground, ground wire, dim headlights, dim lights
src: S8504
basis: Electrical > Wiring > Starting and grounds (no printed procedure)
- remove elec.harness.gnd_front | ground wire | Bare metal under the bolt.
```

```job
id: fuses
title: Fuses and fuse panel
search: fuse, fuses, fuse block, fuse box, fuse panel, blown fuse
src: S8518 S8520
basis: Electrical > Fuse panel (no printed procedure)
- remove elec.harness.start_cable_ground | battery ground cable
- remove elec.fuse_panel.fuse_{1,2,3,5,6,7} | fuses | Sizes as marked on the panel.
- remove elec.fuse_panel.screw elec.fuse_panel | fuse panel
```

```job
id: ignition_switch
title: Ignition switch
search: ignition switch, key switch, ignition key, ignition lock
src: S8501 S8504
basis: Electrical > Connectors (no printed procedure)
- remove elec.harness.start_cable_ground | battery ground cable
- remove elec.ignition_switch.nut cabin.dash.ignition_bezel | key and bezel
- remove elec.c7 elec.ignition_switch | plug and ignition switch
```

```job
id: headlight_switch
title: Headlight switch
search: headlight switch, headlamp switch, light switch, headlights go off, dash lights
src: S8504
basis: Electrical > Connectors (no printed procedure)
- remove elec.harness.start_cable_ground | battery ground cable
- remove cabin.dash.light_knob elec.light_switch.nut | knob and bezel nut
- remove elec.c8 elec.light_switch | plug and headlight switch
```

```job
id: dimmer_switch
title: Headlight dimmer switch
search: dimmer switch, high beam switch, floor dimmer, no high beams
src: S8504
basis: Electrical > Connectors (no printed procedure)
- remove elec.dimmer_switch.screw elec.c9 elec.dimmer_switch | dimmer switch
```

```job
id: turn_signal_switch
title: Turn signal switch
search: turn signal switch, blinker switch, turn signals not working, hazard switch, signal lever, brake lights not working
src: S7503 S7519
basis: Interior > Procedures > Turn signal switch
- after steering_wheel | steering wheel
- remove elec.c22 cabin.column.turn_lever cabin.column.flasher_knob | lever and hazard knob
- remove cabin.column.shroud.screw cabin.column.shroud | lower cover
- remove elec.c10 | column plug
- note | Tie a string to the plug. | Draw the plug down with the string.
- remove cabin.column.turn_switch.screw cabin.column.turn_switch | turn signal switch
```

```job
id: flashers
title: Turn signal and hazard flashers
search: flasher, turn signal flasher, blinker relay, hazard flasher, turn signals not flashing
src: S8505
basis: Electrical > Layout (no printed procedure)
- remove elec.turn_flasher elec.hazard_flasher | flashers
```

```job
id: stop_lamp_switch
title: Brake light switch
search: brake light switch, stop lamp switch, stoplight switch, brake lights not working, brake lights stay on
src: S8001 S7516
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Procedures > Booster
- remove elec.c28 | plug
- remove brakes.push_rod.clip elec.brake_switch | hairpin clip and switch
```

```job
id: horn_switch
title: Horn switch (rim-blow)
search: horn switch, rim blow, rim-blow, horn dead, horn not working, horn button, horn blows by itself, horn pad
src: S7503
basis: Interior > Procedures > Rim-blow switch
- after steering_wheel | steering wheel
- note | Free the strip's leads and peel it out of the rim. | Press the new strip in all round.
```

```job
id: horns
title: Horns
search: horn, horns, horn dead, horn replacement
src: S8501
basis: Electrical > Fasteners (no printed procedure)
- remove elec.harness.horn_out | horn wires
- remove elec.horn_{lh,rh}.bolt elec.horn_{lh,rh} | horns
```

```job
id: horn_relay
title: Horn relay
search: horn relay, horn dead, horn stuck on
src: S8501
basis: Electrical > Fasteners (no printed procedure)
- remove elec.harness.start_cable_ground | battery ground cable
- remove elec.harness.horn_feed elec.harness.horn_w482 elec.harness.horn_out | wires
- remove elec.horn_relay.screw elec.horn_relay | horn relay
```

```job
id: headlamp_lh
title: Headlamps, left
search: headlamp, headlight, sealed beam, headlight bulb, inner headlight, outer headlight
src: S8504
basis: Body > Procedures > Grille and headlamps
- note | Do not turn the two aiming screws. | Check the aim.
- remove body.headlamp_lh.door.screw body.headlamp_lh.door | headlamp door
- remove body.headlamp_lh.ring_outer.screw body.headlamp_lh.ring_outer elec.c24 body.headlamp_lh.lamp_outer | outer lamp | Three blades.
- remove body.headlamp_lh.ring_inner.screw body.headlamp_lh.ring_inner elec.c25 body.headlamp_lh.lamp_inner | inner lamp | Two blades.
```

```job
id: headlamp_rh
title: Headlamps, right
search: headlamp, headlight, sealed beam, headlight bulb, inner headlight, outer headlight
src: S8504
basis: Body > Procedures > Grille and headlamps
- note | Do not turn the two aiming screws. | Check the aim.
- remove body.headlamp_rh.door.screw body.headlamp_rh.door | headlamp door
- remove body.headlamp_rh.ring_outer.screw body.headlamp_rh.ring_outer elec.c26 body.headlamp_rh.lamp_outer | outer lamp | Three blades.
- remove body.headlamp_rh.ring_inner.screw body.headlamp_rh.ring_inner elec.c27 body.headlamp_rh.lamp_inner | inner lamp | Two blades.
```

```job
id: parking_lamp_@
title: Front turn signal lamp
search: front turn signal, parking lamp, parking light, turn signal bulb, blinker
src: S7017
basis: Body > Fasteners (no printed procedure)
- remove body.parking_lamp_@.screw body.parking_lamp_@ | turn signal lamp
```

```job
id: tail_lamp_@
title: Tail lamp
search: tail lamp, tail light, taillight lens, tail lamp bezel, brake light bulb, rear turn signal
src: S7017
basis: Body > Fasteners (no printed procedure)
- remove body.tail_lamp_@.lens_screw body.tail_lamp_@.bezel_{inner,middle,outer} body.tail_lamp_@.lens_{inner,middle,outer} | bezels and lenses
- note | Unplug the lamp, inside the trunk. | Plug in the lamp.
- remove body.tail_lamp_@.nut body.tail_lamp_@.housing | housing
```

```job
id: hood_turn_lamps
title: Hood scoop turn indicators
search: hood turn signals, hood scoop lights, hood indicators, scoop turn signal, gt turn indicators
src: S8501
basis: Body > Procedures > Hood (no printed procedure)
- remove elec.harness.turn_hood_lh elec.harness.turn_hood_rh | wires
- remove body.hood.turn_lamp_lh body.hood.turn_lamp_rh | turn indicators
```

```job
id: wiper_motor
title: Wiper motor
search: wiper motor, wipers, windshield wipers not working
src: S8504
basis: Electrical > Fasteners (no printed procedure)
- remove elec.harness.start_cable_ground | battery ground cable
- remove elec.c13 | plug
- remove elec.wiper_motor.bolt elec.wiper_motor | wiper motor
```

```job
id: speed_control
title: Speed control regulator and relay
search: speed control, cruise control, cruise control will not set, speed control regulator, transducer, brake release relay
src: S8070 S8514
basis: Electrical > Procedures > Speed control (no printed procedure)
- remove elec.speed_relay | brake release relay
- remove elec.c21 | regulator plug
- remove cruise.speedo_cable_lower.nut cruise.speedo_cable_upper.nut | speedometer cable nuts | The knurled one finger tight.
- remove cruise.hose_supply_2 cruise.hose_servo | vacuum hoses
- remove cruise.regulator.screw cruise.regulator | regulator
```

```job
id: speed_servo
title: Speed control servo and bell crank
search: speed control servo, cruise control servo, bellows, servo bellows, bell crank, cruise control
src: S8070
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Parts in the way (no printed procedure)
- remove cruise.servo_rod.clip | rod clip
- remove cruise.hose_servo cruise.hose_dump | vacuum hoses
- remove cruise.servo.nut cruise.servo | bellows
- remove cruise.crank_bracket.screw cruise.crank_bracket cruise.crank | bell crank
```

```job
id: dump_valve
title: Speed control vacuum dump valve
search: vacuum dump valve, dump valve, brake pedal valve, cruise control will not release
src: S8070
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Parts in the way (no printed procedure)
- remove cruise.hose_dump | vacuum hose
- remove cruise.dump_valve.nut cruise.dump_valve | dump valve
```

```job
id: speed_switches
title: Speed control switches
search: cruise control switch, speed control switch, steering wheel switches, cruise buttons
src: S7519 S8515
basis: Interior > Fasteners (no printed procedure)
- remove elec.speed_switch | dash switch
- remove cabin.wheel.pad.screw cabin.wheel.pad | wheel pad
- remove cabin.wheel.speed_switch_{lh,rh}.screw cabin.wheel.speed_switch_{lh,rh} | wheel switches
```

### Jobs: wiring tours

```job
id: ignition_wiring
title: Ignition wiring
search: ignition wiring, coil wiring, points wiring, resistor wire, no spark, tachometer wiring
src: S8501 S8510
basis: Electrical > How the ignition feed works
- show elec.ignition_switch elec.c7 elec.harness.ign_w16_switch | Key in RUN: red / green (16) to the tachometer.
- show elec.c6 cabin.dash.cluster.tachometer | The coil's current goes through the tach, at plug C6.
- show elec.harness.ign_w16_pink | Out of the tach: pink resistance wire, 1.30–1.40 ohms.
- show elec.c4 elec.harness.ign_w16_coil eng.ign.coil | Plug C4, then red / green (16) to coil positive.
- show elec.starter_relay elec.harness.ign_w262_relay elec.c1 elec.harness.ign_w262_dash | Cranking: brown (262) skips the pink wire.
- show elec.harness.ign_points eng.ign.distributor eng.ign.points | Coil negative: black to the points.
- show eng.ign.coil_wire eng.ign.cap eng.ign.plug_wire_{1..8} | Firing order 1-3-7-2-6-5-4-8.
```

```job
id: charging_wiring
title: Charging system wiring
search: charging wiring, alternator wiring, voltage regulator wiring, not charging, alt light
src: S8511 S8505
basis: Electrical > How charging works on this car
- show eng.acc.alternator elec.c2 elec.harness.chg_w38 elec.starter_relay | Output: black (38) to the relay's battery stud.
- show elec.c5 cabin.dash.cluster.lamp_alt elec.harness.chg_w30_lamp elec.harness.chg_w643 | Key on: the ALT lamp sends yellow / black (643).
- show elec.c1 elec.harness.chg_w904 elec.c3 | It goes on as green / red (904) to regulator I.
- show elec.harness.chg_w35 elec.regulator | Field: orange (35), regulator F to the alternator.
- show elec.harness.chg_w4 | Running: white / black (4) closes the relay at S.
- show elec.harness.chg_w152 elec.harness.chg_w152a elec.capacitor | Battery sense: yellow (152) to regulator A.
- show elec.harness.chg_w26 | Ground: black / red (26), alternator to regulator case.
```

```job
id: starting_wiring
title: Starting system wiring
search: starter wiring, starting circuit, no crank wiring, starter relay wiring, solenoid wiring
src: S8501 S8504
basis: Electrical > Wiring > Starting and grounds
- show elec.battery elec.harness.start_cable_battery elec.starter_relay | Battery to the starter relay.
- show elec.harness.pwr_w37_main elec.c1 elec.harness.pwr_w21 elec.ignition_switch | Key feed: black / yellow (37), yellow (21). Always hot.
- show elec.ignition_switch elec.harness.start_w32_switch elec.c11 | Key in START: red / blue (32) to plug C11.
- show elec.c11 elec.harness.start_w32_relay elec.starter_relay | On to the relay's S terminal.
- show elec.harness.start_cable_starter eng.acc.starter | The relay closes: battery to the starter.
- show elec.harness.start_cable_ground elec.harness.gnd_engine_body | Grounds: battery to block, block to firewall.
```

```job
id: lights_wiring
title: Lighting wiring
search: light wiring, headlight wiring, tail light wiring, lighting circuit, dash lights, backup lights
src: S8501 S8504
basis: Electrical > Wiring > Lights
- show elec.harness.pwr_w25 elec.c8 elec.light_switch | Switch feed: black / orange (25), always hot.
- show elec.harness.light_w15 elec.c9 elec.dimmer_switch | Headlamps: red / yellow (15) to the dimmer.
- show elec.harness.light_w12 elec.c24 elec.c25 elec.c26 elec.c27 | High beam: green / black (12) to all four lamps.
- show elec.harness.light_w13 elec.c24 elec.c26 | Low beam: red / black (13) to the outer lamps.
- show elec.harness.light_w11 elec.harness.light_marker body.parking_lamp_{lh,rh} body.marker_front_{lh,rh} | Parking lamps: black / yellow (11).
- show elec.harness.light_w14 elec.c23 body.tail_lamp_{lh,rh} body.marker_rear_{lh,rh} | Tail lamps: black (14).
- show elec.harness.light_w19_switch elec.fuse_panel.fuse_5 elec.harness.gauge_w19 | Dash lamps: blue / red (19), through fuse 5.
- show elec.harness.light_w140_feed elec.c11 elec.backup_switch elec.harness.light_w140 body.backup_lamp_{lh,rh} | Back-up lamps: black / red (140).
- show elec.harness.gnd_front elec.harness.gnd_rear | Grounds: core support, and by the left tail lamp.
```

```job
id: signal_wiring
title: Horn and turn signal wiring
search: turn signal wiring, horn wiring, brake light wiring, hazard wiring, blinker wiring, stop lamp wiring
src: S8501 S8504 S8505
basis: Electrical > Wiring > Turn signals and hazard; Horn
- show elec.harness.turn_w8 elec.turn_flasher elec.harness.turn_w44 elec.c10 | Turn flasher: orange / yellow (8) in, blue (44) out.
- show elec.harness.turn_w383 elec.hazard_flasher elec.harness.turn_w385 | Hazard flasher: red / white (383) in, white / red (385) out.
- show elec.harness.light_w10 elec.brake_switch elec.c28 elec.harness.light_w511 | Brake lights: green / red (10) in, light green (511) out.
- show cabin.column.turn_switch elec.harness.turn_w3 elec.harness.turn_w2 body.parking_lamp_{lh,rh} | Front: green / white (3) left, white / blue (2) right.
- show elec.harness.turn_w9 elec.harness.turn_w5 body.tail_lamp_{lh,rh} | Rear: green / orange (9) left, orange / blue (5) right.
- show elec.harness.turn_hood_{lh,rh} body.hood.turn_lamp_{lh,rh} | Hood indicators: off the front turn wires.
- show elec.harness.turn_w50 elec.harness.turn_w49 cabin.dash.cluster.lamp_turn_{lh,rh} | Dash arrows: green / white (50), white / blue (49).
- show elec.harness.horn_feed elec.horn_relay elec.harness.horn_out elec.horn_{lh,rh} | Horns: green / red (10) in, blue / yellow out.
- show elec.harness.horn_w482 cabin.wheel.rim_blow elec.harness.horn_w460 | The rim grounds blue / yellow (482) through yellow (460).
```

```job
id: gauge_wiring
title: Gauge and warning lamp wiring
search: gauge wiring, cluster wiring, fuel gauge wiring, temp gauge wiring, oil light, dash wiring
src: S8502 S8503
basis: Electrical > Wiring > Gauges and cluster
- show elec.harness.gauge_w30_resistor elec.c5 elec.gauge_limiter | Limiter feed: violet resistance wire (30), 12.1 ohms.
- show elec.harness.gauge_w29 elec.c29 cabin.dash.cluster.fuel | Fuel: yellow / white (29) from the tank.
- show elec.harness.gauge_w39_engine elec.c4 elec.harness.gauge_w39_dash cabin.dash.cluster.temp | Temperature: red / white (39).
- show elec.harness.gauge_w31_engine elec.harness.gauge_w31_dash cabin.dash.cluster.lamp_oil | OIL lamp: white / red (31).
- show elec.harness.gauge_w977 brakes.warning_switch cabin.dash.cluster.lamp_brake | BRAKE lamp: violet (977).
- show elec.harness.gauge_w57 elec.harness.gnd_dash | Cluster ground: black (57).
```

```job
id: ac_clutch_wiring
title: A/C clutch and blower wiring
search: ac wiring, a/c clutch wiring, compressor clutch wiring, blower wiring, air conditioning wiring
src: S8506 S8504
basis: Electrical > Wiring > Air conditioning and blower
- show elec.harness.ac_w297b elec.c14 elec.harness.ac_w257a elec.ac_breaker | Feed: black / green (297B), yellow (257A) to the breaker.
- show elec.harness.ac_w257 elec.c16 elec.blower_switch | Yellow (257) to the blower switch.
- show elec.harness.ac_w348 elec.ac_mode_switch | Blower on: green (348) to the mode switch.
- show elec.harness.ac_w348a elec.deice_switch | A/C position: green (348A) to the de-icing switch.
- show elec.harness.ac_w348b elec.c18 | Not iced up: green (348B) to the firewall.
- show elec.harness.ac_clutch elec.c19 eng.acc.clutch_coil | Green (348) to the clutch; it grounds at the compressor.
- show elec.harness.ac_w268 elec.harness.ac_w269 elec.harness.ac_w270 elec.c17 ac.blower_resistor elec.harness.ac_w913 ac.blower_motor | Blower: red low, blue medium, black high; yellow (913) out.
```

```job
id: speed_control_wiring
title: Speed control wiring
search: cruise control wiring, speed control wiring, speed control circuit
src: S8514 S8515
basis: Electrical > Wiring > Speed control
- show elec.c14 elec.harness.speed_feed elec.speed_switch | Feed: black / green to the dash switch.
- show elec.harness.speed_run elec.c21 cruise.regulator | Switch on: yellow to the regulator. Check the color.
- show cabin.column.turn_lever elec.c22 elec.harness.speed_w923 elec.harness.speed_w924 elec.harness.speed_w925 | Lever: violet (923) sets, white (925) holds, red (924) common.
- show elec.c28 elec.c20 elec.harness.speed_w914 elec.speed_relay | Brake: green (914), from jumper C20 to the relay.
- show elec.harness.speed_w592 | Relay to regulator: blue / white (592), the cut-off.
```

```job
id: wiper_wiring
title: Wiper wiring
search: wiper wiring, washer wiring, wiper motor wiring
src: S8501 S8504
basis: Electrical > Wiring > Wipers
- show elec.harness.wiper_feed elec.c12 elec.wiper_switch | Feed: white / black to the switch.
- show elec.harness.wiper_w58 elec.harness.wiper_w56 elec.c13 elec.wiper_motor | White (58) low, blue (56) high.
- show elec.harness.wiper_w63 elec.harness.wiper_w28 | Red (63) parks it; black (28) is the return.
- show elec.harness.wiper_washer | Washer: green.
```

### Jobs: body

```job
id: hood
title: Hood
search: hood, bonnet, remove hood, hood bolts, hood alignment, hood gap
src: S7010 S7003
basis: Body > Procedures > Hood
- remove body.hood_clip_{lh,rh} | hood pin clips
- remove elec.harness.turn_hood_lh elec.harness.turn_hood_rh | turn indicator wires
- note | Mark round both hinges. Get a helper. | Lower it slowly; check the gaps.
- remove body.hood.hinge_bolt body.hood | hood | To the marks.
```

```job
id: hood_scoop
title: Hood scoop
search: hood scoop, scoop, gt hood scoop
src: S7003
basis: Body > Fasteners (no printed procedure)
- remove elec.harness.turn_hood_lh elec.harness.turn_hood_rh | turn indicator wires
- remove body.hood.scoop.nut body.hood.scoop | hood scoop
```

```job
id: hood_pins
title: Hood pins
search: hood pins, hood pin clip, hood lanyard, twist locks, hood locks
src: S7003
basis: Body > Fasteners (no printed procedure)
- remove body.hood_clip_{lh,rh} | clips and lanyards
- remove body.hood_pin_{lh,rh} | hood pins | Set so the clip just slides through.
- remove body.hood.pin_plate_{lh,rh}.screw body.hood.pin_plate_{lh,rh} | scuff plates
```

```job
id: hood_latch
title: Hood latch
search: hood latch, hood stuck, hood will not close, hood striker
src: S7012 S7017
basis: Body > Fasteners (no printed procedure)
- remove body.hood_latch.bolt body.hood_latch | hood latch
- remove body.hood_latch_support.bolt body.hood_latch_support | latch support
- remove body.hood.striker.bolt body.hood.striker | striker
```

```job
id: hood_hinge_@
title: Hood hinge
search: hood hinge, hood spring, hood will not stay up
src: S7010 S7011
basis: Body > Procedures > Hood hinge
- after hood | hood
- note | The spring is strong: fingers out of the links.
- remove body.hood_hinge_@.bolt body.hood_hinge_@ | hood hinge | Its bolts set the hood's rear height.
```

```job
id: front_bumper
title: Front bumper
search: front bumper, bumper, chrome bumper
src: S7017
basis: Body > Procedures > Front bumper
- remove body.bumper_front.bolt body.bumper_front | front bumper
```

```job
id: front_valance
title: Front valance
search: front valance, valance panel, lower front panel, air dam
src: S7017
basis: Body > Parts in the way (no printed procedure)
- after front_bumper | front bumper
- note | Unplug both turn signal lamps. | Plug in the turn signal lamps.
- remove body.valance_front.bolt body.valance_front | front valance
```

```job
id: grille
title: Grille
search: grille, front grille, grill, grille emblem, running pony
src: S7017
basis: Body > Procedures > Grille and headlamps
- remove body.headlamp_{lh,rh}.door.screw body.headlamp_{lh,rh}.door | headlamp doors
- remove body.headlamp_{lh,rh}.ring_inner.screw body.headlamp_{lh,rh}.ring_inner elec.c25 elec.c27 body.headlamp_{lh,rh}.lamp_inner | inner lamps
- remove body.grille.screw body.grille | grille
```

```job
id: headlamp_bezel_@
title: Headlamp bezel and fender extension
search: headlamp bezel, headlight bezel, headlight door, headlight bucket, fender extension
src: S7017
basis: Body > Procedures > Grille and headlamps
- remove body.headlamp_@.door.screw body.headlamp_@.door | headlamp bezel
- remove body.fender_extension_@.nut body.fender_extension_@ | fender extension
```

```job
id: front_fender_lh
title: Front fender, left
search: front fender, fender, wing, remove fender, fender alignment, fender gap
src: S7013 S7019
basis: Body > Procedures > Front fender
- after front_valance | front bumper and valance
- remove body.headlamp_lh.door.screw body.headlamp_lh.door body.headlamp_lh.ring_outer.screw body.headlamp_lh.ring_outer elec.c24 body.headlamp_lh.lamp_outer | outer headlamp
- remove body.fender_extension_lh.nut body.fender_extension_lh | fender extension
- remove body.splash_shield_rear_lh.bolt body.splash_shield_rear_lh | rear splash shield
- note | Unplug the side marker. Tape the door's edge. | Plug in the side marker.
- remove body.fender_lh.lower_bolt body.fender_lh.cowl_bolt body.fender_lh.support_bolt body.fender_lh.apron_bolt body.fender_lh | fender | Loose first: set the door gap, then the hood's.
```

```job
id: front_fender_rh
title: Front fender, right
search: front fender, fender, wing, remove fender, fender alignment, fender gap
src: S7013 S7019
basis: Body > Procedures > Front fender
- after front_valance | front bumper and valance
- remove body.headlamp_rh.door.screw body.headlamp_rh.door body.headlamp_rh.ring_outer.screw body.headlamp_rh.ring_outer elec.c26 body.headlamp_rh.lamp_outer | outer headlamp
- remove body.fender_extension_rh.nut body.fender_extension_rh | fender extension
- remove body.splash_shield_rear_rh.bolt body.splash_shield_rear_rh | rear splash shield
- note | Unplug the side marker. Tape the door's edge. | Plug in the side marker.
- remove body.fender_rh.lower_bolt body.fender_rh.cowl_bolt body.fender_rh.support_bolt body.fender_rh.apron_bolt body.fender_rh | fender | Loose first: set the door gap, then the hood's.
```

```job
id: export_brace
title: Export brace
search: export brace, shock tower brace, strut tower brace, firewall brace
src: S7020
basis: Body > Procedures > Export brace and Monte Carlo bar
- after hood | hood
- note | Car level, on its wheels.
- remove body.export_brace.tower_bolt body.export_brace.cowl_bolt body.export_brace | export brace | Start every bolt before tightening.
```

```job
id: monte_carlo_bar
title: Monte Carlo bar
search: monte carlo bar, engine bay brace, shock tower bar
src: S7015
basis: Body > Procedures > Export brace and Monte Carlo bar
- after hood | hood
- note | Car level, on its wheels.
- remove body.monte_carlo_bar.bolt body.monte_carlo_bar | Monte Carlo bar | Start every bolt before tightening.
```

```job
id: cowl_panel
title: Cowl vent panel
search: cowl, cowl vent, cowl leak, water leak, cowl grille, wet floor
src: S7003
basis: Body > Parts in the way (no printed procedure)
- after hood | hood
- remove body.wiper_{lh,rh} | wiper arms
- remove body.cowl_panel.screw body.cowl_panel | cowl vent panel
```

```job
id: windshield
title: Windshield
search: windshield, windscreen, front glass, cracked windshield, windshield leak, windshield trim
src: S7001
basis: Body > Parts in the way (no printed procedure)
- remove body.wiper_{lh,rh} | wiper arms
- remove body.windshield_moulding | windshield moulding
- remove body.windshield | windshield | New sealer.
```

```job
id: door_@
title: Door
search: door, remove door, door hinge, sagging door, door alignment, door gap
src: S7003
basis: Body > Procedures > Door
- note | Support the door, mark the hinges, free the strap. | Set the gaps, then the striker.
- note | Unplug the door lamp. | Plug in the door lamp.
- remove body.door_hinge_@_upper.bolt body.door_hinge_@_lower.bolt body.door_@ | door | To the marks.
```

```job
id: door_glass_@
title: Door glass
search: door glass, door window, side window, window replacement, window seal
src: S7503
basis: Interior > Procedures > Door panel (no printed procedure for the glass)
- after door_panel_@ | door panel
- remove body.door_@.belt_seal | belt weatherstrip
- remove body.door_@.glass | door glass
```

```job
id: door_handle_@
title: Outside door handle, lock and latch
search: door handle, outside handle, door lock, lock cylinder, door latch, door will not open, door will not close
src: S7503
basis: Interior > Procedures > Door panel (no printed procedure for the handle)
- after door_panel_@ | door panel
- remove body.door_@.handle body.door_@.lock | handle and lock
- remove body.door_@.latch | latch
```

```job
id: spoiler
title: Rear spoiler
search: spoiler, rear spoiler, rear wing, pedestal spoiler, boss spoiler
src: S7007
basis: Body > Procedures > Spoiler
- note | Open the lid; pull the caps off the studs. | Caps on. Set the angle with the Allen bolts.
- remove body.spoiler.pedestal_lh.nut body.spoiler.pedestal_rh.nut body.spoiler | spoiler | Sealing washers under the gaskets.
```

```job
id: deck_lid
title: Deck lid
search: decklid, deck lid, trunk lid, trunk, boot lid, trunk alignment
src: S7007
basis: Body > Procedures > Deck lid
- after spoiler | spoiler
- note | Mark and prop the hinges: the torsion bars are wound. | Check the gaps.
- remove body.deck_lid.hinge_bolt body.deck_lid | deck lid | To the marks.
```

```job
id: louvers
title: Rear window louvers
search: louvers, rear window louvers, sport slats, rear slats, window blinds
src: S7008
basis: Body > Procedures > Louvers
- note | Release both latches. Get a helper. | Latch both sides.
- remove body.louver.hinge_lh.roof_screw body.louver.hinge_rh.roof_screw body.louver | louvers | The roof gaskets are handed.
```

```job
id: rear_window
title: Rear window
search: rear window, back glass, rear glass, backlight, rear window leak
src: S7008
basis: Body > Parts in the way (no printed procedure)
- after louvers | louvers
- remove body.rear_window_moulding | rear window moulding
- remove body.rear_window | rear window | New sealer.
```

```job
id: rear_bumper
title: Rear bumper
search: rear bumper, back bumper, chrome bumper
src: S7017
basis: Body > Fasteners (no printed procedure)
- remove body.bumper_rear.bolt body.bumper_rear | rear bumper
```

```job
id: rear_valance
title: Rear valance
search: rear valance, exhaust cutout panel, lower rear panel, backup lamp
src: S7003
basis: Body > Parts in the way (no printed procedure)
- after rear_bumper | rear bumper
- note | Unplug both back-up lamps. | Plug in the back-up lamps.
- remove body.valance_rear.bolt body.valance_rear | rear valance | Even round the exhaust tips.
```

```job
id: gas_cap
title: Gas cap
search: gas cap, fuel cap, pop open gas cap, gt gas cap
src: S8012
basis: Fuel, exhaust, brakes, clutch linkage and speed control > Fasteners (no printed procedure)
- remove fuel.filler.screw body.gas_cap | gas cap
```

```job
id: rocker_stripe_@
title: Rocker stripe
search: gt stripe, stripes, rocker stripe, side stripe, decals, pinstripe
src: S7003
basis: Body > Part tree (no printed procedure)
- remove body.fender_@.stripe_rocker body.door_@.stripe_rocker body.stripe_rocker_@ | rocker stripe
```

### Jobs: interior

```job
id: front_seat_@
title: Front seat
search: front seat, bucket seat, high back seat, seat removal, remove seat
src: S7503 S7519
basis: Interior > Procedures > Front seat
- note | Raise the car and support it on stands.
- remove cabin.seat_@.floor_plugs | floor plugs | Seal the plugs.
- remove cabin.seat_@.nut cabin.seat_@ | front seat
```

```job
id: seat_teardown_@
title: Front seat teardown
bench: cabin.seat_@
search: seat teardown, seat upholstery, seat cover, reupholster, seat tracks, seat back
src: S7519 S7508
basis: Interior > Fasteners (no printed procedure)
- remove cabin.seat_@.tracks.screw cabin.seat_@.tracks | seat tracks
- remove cabin.seat_@.hinge_cover.screw cabin.seat_@.hinge_cover | hinge covers
- remove cabin.seat_@.back_panel.clip cabin.seat_@.back_panel | seat back shell
- remove cabin.seat_@.back.bolt cabin.seat_@.back | seat back
- remove cabin.seat_@.stop.screw cabin.seat_@.stop cabin.seat_@.release | stops and release
```

```job
id: rear_seat
title: Rear seat
search: rear seat, back seat, remove rear seat, rear seat cushion
src: S7503
basis: Interior > Procedures > Rear seat
- note | Push the cushion's front edge back, then lift.
- remove cabin.rear_seat.cushion | rear seat cushion
- remove cabin.rear_seat.back.screw cabin.rear_seat.back | rear seat back | Hooks first.
```

```job
id: seat_belts_@
title: Front seat belts
search: seat belt, seat belts, lap belt, shoulder belt, seat belt bolts
src: S7503 S7519
basis: Interior > Procedures > Seat belts
- remove cabin.belt_front_@.bolt cabin.belt_front_@ | lap belt | The anchors must still swing.
- remove cabin.belt_shoulder_@.bolt cabin.belt_shoulder_@ | shoulder belt
```

```job
id: console
title: Console
search: console, center console, armrest, console removal
src: S7519
basis: Interior > Procedures > Console
- remove trans.shifter.knob.nut trans.shifter.knob | shift knob
- remove cabin.console.lid.screw cabin.console.lid | armrest lid
- remove cabin.console.box.screw cabin.console.box | box liner
- remove cabin.console.ash_tray.screw cabin.console.ash_tray | ash tray
- remove cabin.console.trim_plate.screw cabin.console.trim_plate | top plate
- remove cabin.console.screw cabin.console | console
```

```job
id: shift_boot
title: Shift boot
search: shift boot, shifter boot, torn boot, heat through shifter
src: S7519
basis: Interior > Parts in the way (no printed procedure)
- after console | console
- remove cabin.shift_boot.screw cabin.shift_boot | shift boot
```

```job
id: dash_pad
title: Dash pad
search: dash pad, dashpad, cracked dash, dash cover, clock
src: S7501 S7524
basis: Interior > Procedures > Dash pad
- remove cabin.dash.cluster_bezel.screw cabin.dash.cluster_bezel | gauge panel
- remove cabin.dash.side_trim_{lh,rh}.screw cabin.dash.side_trim_{lh,rh} | end trims
- remove cabin.dash.radio_cap_{lh,rh}.screw cabin.dash.radio_cap_{lh,rh} cabin.dash.center_bezel.nut cabin.dash.center_bezel | radio caps and bezel
- note | Unplug the clock as the pad lifts.
- remove cabin.dash.pad.screw cabin.dash.pad | dash pad | Plug in the clock first.
```

```job
id: instrument_cluster
title: Instrument cluster
search: instrument cluster, gauge cluster, gauges, speedometer, tachometer, dash lights, instrument panel
src: S7501
basis: Interior > Procedures > Instrument cluster
- remove elec.harness.start_cable_ground | battery ground cable
- after dash_pad | dash pad
- remove cabin.dash.cluster.screw | cluster screws | The top two are its ground.
- note | Push the speedometer cable in, release its catch. | Snap the speedometer cable on.
- remove elec.c5 elec.c6 | cluster and tach plugs | No start without the tach plug.
- remove cabin.dash.cluster | instrument cluster
```

```job
id: gauges
title: Gauges and printed circuit
bench: cabin.dash.cluster
search: gauges, fuel gauge, temp gauge, speedometer, tachometer, printed circuit, cluster lens
src: S7501
basis: Interior > Procedures > A gauge or lamp
- remove cabin.dash.cluster.lens.screw cabin.dash.cluster.lens | lenses
- remove cabin.dash.cluster.temp.nut cabin.dash.cluster.temp cabin.dash.cluster.fuel.nut cabin.dash.cluster.fuel | temperature and fuel gauges
- remove cabin.dash.cluster.speedometer.screw cabin.dash.cluster.speedometer | speedometer
- remove cabin.dash.cluster.tachometer.screw cabin.dash.cluster.tachometer | tachometer
- remove cabin.dash.cluster.circuit | printed circuit
```

```job
id: radio
title: Radio
search: radio, am radio, stereo, radio removal
src: S7524
basis: Interior > Parts in the way (no printed procedure)
- remove cabin.dash.radio_cap_{lh,rh}.screw cabin.dash.radio_cap_{lh,rh} cabin.dash.center_bezel.nut cabin.dash.center_bezel | radio caps and bezel
- note | Unplug the radio. | Plug in the radio.
- remove cabin.dash.radio.nut cabin.dash.radio | radio
```

```job
id: ac_control
title: Heater and A/C control
search: heater control, ac control, a/c control, climate control, blower switch, mode switch, temperature lever
src: S7523 S8506
basis: Interior > Parts in the way (no printed procedure)
- remove cabin.dash.radio_cap_{lh,rh}.screw cabin.dash.radio_cap_{lh,rh} cabin.dash.center_bezel.nut cabin.dash.center_bezel | radio caps and bezel
- remove cabin.dash.ac_control.screw | control screws
- note | Unhook the vacuum hose and the other plugs. | Reconnect the vacuum hose and plugs.
- remove elec.c16 cabin.dash.ac_control | blower switch plug and control
```

```job
id: ac_vents
title: A/C vents
search: ac vents, a/c vents, air louvers, dash vents, air outlets
src: S7524 S7518
basis: Interior > Parts in the way (no printed procedure)
- after dash_pad | dash pad
- remove cabin.dash.louver_center.nut cabin.dash.louver_center | center louver
- remove cabin.dash.louver_{lh,rh}.nut cabin.dash.louver_{lh,rh} | round louvers
```

```job
id: glove_box
title: Glove box
search: glove box, glovebox, glove box liner, glove compartment
src: S7519
basis: Interior > Procedures > Glove box
- remove cabin.dash.glove_cable.screw cabin.dash.glove_cable | glove box door cable
- remove cabin.dash.glove_box.screw cabin.dash.glove_box | glove box liner
```

```job
id: evaporator
title: Heater and A/C case
search: evaporator case, heater box, ac case, a/c box, under dash ac, air conditioning box
src: S3030 S3029
basis: Engine accessories, cooling and air conditioning > Parts in the way (no printed procedure)
- note | Have the refrigerant recovered: never vent it. | Have the system evacuated and charged.
- note | Drain the coolant. | Refill and bleed the coolant.
- after glove_box | glove box
- remove ac.hose_strap_{1..4} ac.hose_clamp.screw ac.hose_clamp | hose straps and clamp
- remove ac.suction_hose.nut ac.suction_hose ac.liquid_hose.nut ac.liquid_hose | suction and liquid hoses | New O-rings, oiled.
- remove cooling.heater_hose_core.clamp cooling.heater_hose_core cooling.heater_hose_return.clamp cooling.heater_hose_return | heater hoses
- remove ac.blower_motor.screw ac.blower_motor | blower motor
- remove ac.drain_hose elec.c17 | drain hose and resistor plug
- remove ac.case.nut ac.case_washer_{1,2} ac.case | evaporator case
```

```job
id: evaporator_core
title: A/C evaporator and expansion valve
search: evaporator, ac evaporator, evaporator leak, evaporator core, expansion valve, ac not cold, wet carpet
src: S3030
basis: Engine accessories, cooling and air conditioning > Parts in the way (no printed procedure)
- after evaporator | heater and A/C case
- remove ac.case_lower.screw ac.case_lower | lower half of the case
- remove ac.expansion_valve ac.evaporator | expansion valve and evaporator
```

```job
id: blower_motor
title: Blower motor
search: blower motor, heater fan, ac fan, fan motor, blower dead
src: S3030
basis: Engine accessories, cooling and air conditioning > Parts in the way (no printed procedure)
- note | Unplug the blower. | Plug in the blower.
- remove ac.blower_motor.screw ac.blower_motor | blower motor
- remove ac.blower_wheel | blower wheel
```

```job
id: blower_resistor
title: Blower resistor
search: blower resistor, blower only works on high, heater fan speeds, fan speed
src: S8506
basis: Electrical > Common faults (no printed procedure)
- after glove_box | glove box
- remove elec.c17 ac.blower_resistor | plug and resistor
```

```job
id: steering_wheel
title: Steering wheel
search: steering wheel, rim blow wheel, steering wheel removal, steering wheel puller, horn pad
src: S7503 S7519
basis: Interior > Procedures > Steering wheel
- remove elec.harness.start_cable_ground | battery ground cable
- remove cabin.wheel.pad.screw cabin.wheel.pad | wheel pad
- note | Unplug the horn and switch wires. | Plug in the horn and switch wires.
- note | Wheels straight ahead. Mark the wheel and shaft.
- remove cabin.wheel.nut cabin.wheel | steering wheel | To the marks; grease the horn contact.
```

```job
id: column_bearing
title: Steering column upper bearing
search: steering column bearing, column bearing, wobbly steering wheel, loose column
src: S7503
basis: Interior > Procedures > Upper bearing
- after steering_wheel | steering wheel
- remove cabin.column.bearing_spring cabin.column.bearing_sleeve | spring and sleeve
- after turn_signal_switch | turn signal switch
- remove cabin.column.upper_bearing | upper bearing | Grease it.
```

```job
id: steering_column
title: Steering column
search: steering column, column removal, steering shaft
src: S7503 S6002
basis: Interior > Procedures > Steering column
- after steering_wheel | steering wheel
- remove steering.flex_coupling.shaft_bolt | flex coupling bolt, under the hood
- remove elec.c10 elec.c22 | column plugs
- remove cabin.column.floor_plate.screw | floor plate screws
- remove cabin.column.nut cabin.column | steering column | Start the coupling, the clamp, then the plate.
```

```job
id: pedals
title: Pedals and pedal support
search: pedals, clutch pedal, brake pedal, pedal support, pedal bushings, pedal assembly, sloppy pedals
src: S7516
basis: Interior > Procedures > Pedals
- after steering_column | steering column
- note | Clamp the clutch pedal to its stop: strong spring. | Take the clamp off.
- remove clutch.upper_rod.clip cruise.hose_dump | clutch rod clips and dump valve hose
- remove elec.c28 brakes.push_rod.clip elec.brake_switch | brake light switch and push rod clip
- remove brakes.booster.bolt brakes.booster.nut | booster bolt and nuts
- remove cabin.pedals.brace.screw cabin.pedals.brace | center brace
- remove cabin.pedals.support.cowl_screw cabin.pedals.support.dash_screw cabin.pedals.support.brace_screw cabin.pedals.support | pedals and support | SAE 10 oil on every bushing.
```

```job
id: gas_pedal
title: Gas pedal and throttle cable
search: gas pedal, accelerator pedal, throttle cable, accelerator cable, sticky throttle
src: S7519
basis: Interior > Fasteners (no printed procedure)
- remove cruise.throttle_cable.screw cruise.throttle_cable | throttle cable | Check for full throttle.
- remove cabin.pedals.gas cabin.pedals.gas_bracket.screw cabin.pedals.gas_bracket | pedal and mount
```

```job
id: door_panel_@
title: Door panel
search: door panel, door card, door trim, window crank, armrest, inside door handle, window regulator
src: S7503 S7519
basis: Interior > Procedures > Door panel
- remove cabin.door_panel_@.crank.screw cabin.door_panel_@.crank cabin.door_panel_@.handle.screw cabin.door_panel_@.handle | window crank and inside handle
- remove cabin.door_panel_@.armrest.screw cabin.door_panel_@.armrest cabin.door_panel_@.lock_button | armrest and lock button
- note | Unplug the lamp as the panel comes away.
- remove cabin.door_panel_@.clip cabin.door_panel_@ | door panel | Plug in the lamp first.
```

```job
id: carpet
title: Carpet
search: carpet, floor carpet, replace carpet, floor mat, wet carpet
src: S7519
basis: Interior > Parts in the way (no printed procedure)
- after front_seat_lh | left seat
- after front_seat_rh | right seat
- remove cabin.rear_seat.cushion | rear seat cushion
- after shift_boot | console and shift boot
- remove cabin.belt_front_{lh,rh}.bolt cabin.belt_front_{lh,rh} | front lap belts
- remove cabin.scuff_plate_{lh,rh}.screw cabin.scuff_plate_{lh,rh} cabin.kick_panel_{lh,rh}.screw cabin.kick_panel_{lh,rh} | sill plates and kick panels
- remove elec.dimmer_switch.screw elec.c9 elec.dimmer_switch | dimmer switch
- remove cabin.carpet | carpet
```

```job
id: headliner
title: Headliner
search: headliner, head liner, roof lining, sagging headliner, sun visor
src: S7519 S7523
basis: Interior > Parts in the way (no printed procedure)
- after windshield | windshield
- after rear_window | rear window
- after rear_seat | rear seat
- remove cabin.belt_shoulder_{lh,rh}.bolt cabin.belt_shoulder_{lh,rh} cabin.quarter_trim_{lh,rh}.screw cabin.quarter_trim_{lh,rh} | shoulder belts and quarter trim
- remove cabin.visors.screw cabin.visors cabin.mirror.screw cabin.mirror cabin.header_moulding.screw cabin.header_moulding | visors, mirror and header moulding
- remove cabin.headliner_retainer_{lh,rh}.screw cabin.headliner_retainer_{lh,rh} cabin.headliner_strip.screw cabin.headliner_strip | retainers and tack strip
- remove cabin.headliner | headliner
```

```job
id: dash_frame
title: Dash, complete
search: dash, dashboard, dash removal, remove dash, dash frame, whole dash
src: S7501 S7524
basis: Interior > Parts in the way (no printed procedure)
- after instrument_cluster | instrument cluster
- after steering_column | steering column
- remove cabin.dash.louver_center.nut cabin.dash.louver_center | center louver
- remove cabin.dash.radio.nut cabin.dash.radio | radio
- remove elec.c16 cabin.dash.ac_control.screw cabin.dash.ac_control | heater and A/C control
- after glove_box | glove box
- remove elec.ignition_switch.nut cabin.dash.ignition_bezel elec.c7 elec.ignition_switch cabin.dash.light_knob elec.light_switch.nut elec.c8 elec.light_switch cabin.dash.wiper_knob elec.c12 elec.wiper_switch elec.speed_switch | dash switches
- remove cabin.dash.frame.bolt cabin.dash.frame | dash frame
```
