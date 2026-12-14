## Electrical: wiring, ignition feed, charging, starting, gauges, lights

What is modeled: the battery, its cables, the starter relay, the voltage regulator, the fuse panel, the flashers and switches, and the car's harnesses with their plugs. The alternator, starter, coil, distributor, lamps, gauges and compressor belong to other sections; the wires here end at them.

Five things about this car surprise people who know later Fords:

- **The tachometer carries the ignition current.** The coil's feed goes from the ignition switch into the tachometer and out again. Unplug the tachometer, or pull the cluster without a jumper, and the engine will not start (S8501 S8510 S8504).
- **There is no ammeter and no oil pressure gauge.** The tachometer took their place in 1969. The car has fuel and temperature gauges, and warning lamps marked ALT, OIL and BRAKE (S8502 S8503 S8510).
- **The ballast is a length of pink wire** under the dash, not a block on the firewall. It runs from the tachometer to a three-wire plug at the firewall (S8501 S8510).
- **The ALT lamp starts the alternator charging.** Its small current is the first field current. If the lamp circuit is open the alternator may never start (S8512).
- **The stop lamps and rear turn signals share the same bulbs and wires**, so the brake-light current passes through the turn signal switch in the column (S8501 S8504).

### Where the sources disagree with the brief

| The brief or task says | The sources say | What this file does |
| --- | --- | --- |
| Oil, temperature and fuel gauges | With the 1969 tachometer cluster the oil gauge and the ammeter become lamps. Fuel and temperature stay gauges. Four independent sources agree (S8502 S8503 S8504 S8510). | Wired with the lamps |
| Speed control switches on the steering wheel | The 1967–69 Mustang and Cougar unit has an on-off switch on the dash above the radio and a set switch in the turn signal lever. Wheel switches belong to the full-size Ford system (S8507 S8515). | Wired with the lever and the dash switch. If the owner wants wheel switches they need wires of their own through the column. |
| Speed control servo on the fender or firewall | A regulator with two relays sits on the back of the right shock tower, driven by the speedometer cable. The vacuum bellows is inside, at the accelerator pedal (S8507 S8515). | Harness ends at those two places |
| Vacuum dump valve at the brake pedal | No dump valve is described. A brake release relay, fed from the stop lamp circuit, cuts the regulator off (S8514). | Wired as the relay |
| A/C relay | No 1967–69 Mustang source shows one. The blower and clutch are fed through a circuit breaker and the blower switch (S8506 S8507). | No relay drawn |
| Headlights: outer in the grille, inner in the fender | The outer lamps, with both beams, sit in the fender ends. The inner, high beam only, sit in the grille (S8504). | Three-wire plugs outboard, two-wire plugs inboard |
| Speed control with the 4-speed | Not confirmed either way | Kept, as the brief asks |

### Specifications

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `elec.spec.resistance_wire` | Pink ignition resistance wire, circuit 16A | 1.30–1.40 ohm | B | S8512 |
| `elec.spec.resistance_wire_length` | Length of the pink wire | 5–6 ft | B | S8512 |
| `elec.spec.coil_primary` | Coil primary resistance | 1.40–1.54 ohm | B | S8512 |
| `elec.spec.coil_secondary` | Coil secondary resistance | 7,600–8,800 ohm | B | S8512 |
| `elec.spec.coil_polarity` | Coil polarity | Positive terminal to the ignition feed, negative terminal to the distributor | B | S8501 S8512 |
| `elec.spec.regulated_50` | Regulated voltage at 50 °F | 14.3–15.1 V | B | S8512 |
| `elec.spec.regulated_75` | Regulated voltage at 75 °F | 14.1–14.9 V | B | S8512 |
| `elec.spec.regulated_100` | Regulated voltage at 100 °F | 13.9–14.7 V | B | S8512 |
| `elec.spec.regulated_125` | Regulated voltage at 125 °F | 13.8–14.6 V | B | S8512 |
| `elec.spec.regulated_150` | Regulated voltage at 150 °F | 13.6–14.4 V | B | S8512 |
| `elec.spec.regulated_175` | Regulated voltage at 175 °F | 13.5–14.3 V | B | S8512 |
| `elec.spec.field_current` | Alternator field current at 12 V | 2.9–3.1 A | B | S8512 |
| `elec.spec.field_ohms` | Field winding, slip ring to slip ring (from the current) | 4 ohm | B | S8512 |
| `elec.spec.stator_volts` | Alternator stator terminal at 400–500 engine rpm | 6 V or more | B | S8512 |
| `elec.spec.drop_output` | Drop, alternator output to battery positive, at 20 A | 0.3 V or less | B | S8512 |
| `elec.spec.drop_ground` | Drop, alternator frame to battery negative, at 20 A | under 0.1 V | B | S8512 |
| `elec.spec.drop_start` | Drop across each starter cable or joint while cranking | 0.1 V or less | B | S8512 |
| `elec.spec.crank_limit` | Longest continuous cranking | 30 s | B | S8512 |
| `elec.spec.brush_length` | Alternator brush, shortest | 0.350 in | B | S8512 |
| `elec.spec.limiter_gap` | Regulator voltage limiter, point gap | 0.010–0.015 in | B | S8512 |
| `elec.spec.limiter_core` | Regulator voltage limiter, core gap | 0.045–0.052 in | B | S8512 |
| `elec.spec.limiter_stage` | Voltage between the limiter's two stages | 0.3 V | B | S8512 |
| `elec.spec.sender_low` | Gauge sender, empty or cold | 73 ohm | B | S8502 S8503 |
| `elec.spec.sender_high` | Gauge sender, full or hot | 10 ohm | B | S8502 S8503 |
| `elec.spec.limiter_out` | Instrument voltage limiter, average output (it pulses; the needle of a meter swings) | 5 V | U | — |
| `elec.spec.output_test` | Alternator output test: load to 15 V, under 2,900 rpm, and add 5 A for the field. Two to 5 A short points to an open diode, about 10 A short with a whine to a shorted one. | 15 V | B | S8512 |
| `elec.spec.gauge_resistance_wire` | Violet resistance wire feeding the limiter, circuit 30 (2.5 ohm a foot) | 12.1 ohm | B | S8502 |
| `elec.spec.lamp_resistor` | Resistance wire across the ALT lamp | 15 ohm | C | S8516 |
| `elec.spec.oil_wire` | Oil wire of a gauge car's engine harness (wrong for this car, which needs 0 ohm) | 5 ohm | C | S8510 |
| `elec.spec.alternator` | Alternator for the 351W with air conditioning and power steering | Ford C6AF-10300-F; output not found | B | S8511 |
| `elec.spec.regulator` | Regulator | Autolite, mechanical; a heavy-duty one with air conditioning | B | S8511 |
| `elec.spec.battery` | Battery size | Group 24F as replaced; original rating not found | C | S8517 |

#### How charging works on this car

The regulator has four terminals in one plug: **I**, **A**, **S** and **F**. Inside are two units: a field relay and a two-stage vibrating voltage limiter.

1. Key on, engine stopped. Current comes through the ALT lamp and the 15 ohm wire beside it, down circuit 643 and 904 to **I**. It passes the limiter's closed contacts to **F** and through the rotor to ground. The lamp lights. The rotor gets about 0.8 A.
2. Engine starts. The stator's center tap makes about half the output voltage and sends it along circuit 4 to **S**. That closes the field relay.
3. The relay joins **A** (battery, circuit 152) to the field. The rotor gets full current. Both ends of the ALT lamp now sit at battery voltage, so it goes out.
4. At about 14.5 V the limiter starts to vibrate, switching the field between full, reduced and off.

Circuit 26, black with a red stripe, ties the regulator's case to the alternator's frame. Without it the regulator measures the wrong voltage.

A car without the tachometer is wired another way: 904 carries ignition voltage straight to **S**, **I** is empty, and two ammeter wires (654 yellow, 655 red) go to the cluster. Most diagrams online show that car.

#### How the ignition feed works

Ignition switch **C** → circuit 16 (red, green stripe) → tachometer → circuit 16A (pink, 1.35 ohm) → the three-wire plug at the firewall → circuit 16 again → coil positive. Coil negative → black lead → points → ground.

While cranking, the starter relay's small **I** terminal goes live and sends full battery voltage down circuit 262 (brown). It joins at the same three-wire plug, after the pink wire, so the coil gets about 10 V instead of 5. The switch's **C** terminal stays on in START too (S8505), so a dead brown wire weakens the spark rather than killing it.

With the engine off and the key in RUN, the brown wire carries coil voltage back to the relay's **I** terminal: 6 V there is normal.

### Layout the model is built on

All positions are in the car's frame, inches, written `(X, Y, Z)`: X is positive to the car's left, Y positive to the rear from the front wheel centers, Z up from the ground. The firewall is the plane `car.layout.firewall`, 18.2 in behind the front wheels; the body section's `inside.` curves give the aprons, towers and radiator support, and `75-interior.md` gives the knobs and the gauge panel these points were fitted to. Nothing here is published except which side a thing is on.

This table places the parts this section draws. A wire that ends on somebody else's part (lamp, sender, alternator, starter, coil, compressor clutch, blower) takes its end from that section's own row.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `elec.layout.battery` | Battery center: right front corner, long side fore and aft | (-18.4, -16.95, 25.5) | U | — |
| `elec.layout.battery_size` | Battery case, X by Y by Z (Group 24F) | 6.8 × 10.3 × 8.6 | U | — |
| `elec.layout.battery_pos` | Positive post, inboard rear corner of the top | (-16.4, -12.95, 30.3) | U | — |
| `elec.layout.battery_neg` | Negative post, inboard front corner of the top | (-16.4, -20.95, 30.3) | U | — |
| `elec.layout.battery_tray` | Tray floor center, 7.5 by 11 in, 1 in lip | (-18.4, -16.95, 21.2) | U | — |
| `elec.layout.relay` | Starter relay, on the right inner fender just behind the battery: middle of its can | (-22.0, -9.6, 29.9) | C | S8504 |
| `elec.layout.relay_size` | Relay can: diameter, height | 2.0 × 2.2 | U | — |
| `elec.layout.relay_studs` | Relay battery stud, then starter stud: front and rear of the can | (-22.0, -10.6, 29.9) and (-22.0, -8.6, 29.9) | U | — |
| `elec.layout.relay_small` | S terminal, then I terminal, on top | (-21.6, -10.0, 31.2) and (-21.6, -9.2, 31.2) | C | S8501 |
| `elec.layout.regulator` | Regulator, on the right inner fender ahead of the relay, plug downward | (-22.9, -12.4, 27.0) | C | S8504 |
| `elec.layout.regulator_size` | Regulator box, fore and aft by tall by deep | 4.0 × 2.8 × 1.7 | U | — |
| `elec.layout.capacitor` | Radio noise capacitor, a 0.8 in can on the fender just ahead of the regulator | (-23.6, -15.0, 25.6) | U | — |
| `elec.layout.horn_relay` | Horn relay, on the left end of the radiator support | (22.4, -23.0, 28.4) | U | — |
| `elec.layout.horns` | Horns, behind the grille, left then right | (15.0, -27.6, 20.7) and (-15.0, -27.6, 20.7) | U | — |
| `elec.layout.bulkhead` | Firewall plug C1: driver's side, outboard of the brake booster and above the hydraulics | (21.6, 18.2, 28.0) | C | S8504 |
| `elec.layout.bulkhead_size` | Firewall plug face, 6 cavities across by 5 rows | 3.4 × 4.0 | C | S8501 |
| `elec.layout.gauge_feed_hole` | Grommet for the engine gauge feed: top of the firewall near the center, under the A/C lines | (-1.0, 18.2, 29.8) | C | S8504 S8510 |
| `elec.layout.gauge_feed_plug` | Plug C4, in front of that hole | (0.4, 17.4, 29.5) | C | S8511 |
| `elec.layout.fuse_panel` | Fuse panel, on the inside of the firewall at the driver's left foot | (21.0, 19.6, 23.0) | C | S8504 S8520 |
| `elec.layout.fuse_panel_size` | Fuse panel, X by Z by depth | 4.0 × 4.5 × 1.2 | U | — |
| `elec.layout.ignition_switch` | Ignition switch, behind the key in the dash, right of the column | (8.5, 39.4, 28.0) | C | S8504 |
| `elec.layout.light_switch` | Headlight switch, behind its knob on the dash's lower edge, left of the column | (21.2, 39.6, 27.4) | U | — |
| `elec.layout.wiper_switch` | Wiper switch, behind its knob, right of the headlight switch | (18.4, 39.6, 27.2) | U | — |
| `elec.layout.cluster_plug` | Cluster plug C5, on the back of the gauges | (14.2, 34.9, 31.95) | U | — |
| `elec.layout.tach_plug` | Tachometer plug C6 | (10.9, 35.1, 31.8) | U | — |
| `elec.layout.gauge_limiter` | Instrument voltage limiter, on the back of the cluster | (20.3, 35.3, 31.7) | U | — |
| `elec.layout.column_plug` | Turn signal plug C10, curved, on top of the column below the dash | (14.4, 36.4, 28.35) | U | — |
| `elec.layout.dimmer` | Dimmer switch, on the toe board left of the clutch pedal | (24.2, 23.6, 12.6) | U | — |
| `elec.layout.brake_switch` | Brake light switch, on the brake pedal's pin | (12.95, 25.0, 23.6) | C | S8504 |
| `elec.layout.flashers` | Turn flasher, then hazard flasher, on the firewall below the fuse panel | (20.2, 19.5, 19.3) and (21.8, 19.5, 19.3) | U | — |
| `elec.layout.wiper_motor` | Wiper motor, hung under the cowl | (8.0, 23.0, 28.6) | U | — |
| `elec.layout.accessory_plug` | Yellow accessory plug C14, behind the dash center | (2.0, 29.4, 30.0) | C | S8515 |
| `elec.layout.ac_breaker` | A/C circuit breaker, on the inboard end of the evaporator case | (-3.6, 27.5, 26.8) | U | — |
| `elec.layout.blower_switch` | A/C blower switch, on the left of the control behind the dash center | (2.4, 36.4, 25.8) | C | S8504 |
| `elec.layout.ac_mode_switch` | A/C mode switch, on the right of the same control | (-2.4, 36.4, 25.8) | C | S8504 |
| `elec.layout.deice_switch` | De-icing switch, on the rear face of the evaporator case, inboard of the glove box | (-6.4, 29.4, 28.4) | C | S8504 |
| `elec.layout.ac_exit` | A/C clutch lead's hole in the firewall, below the gauge feed's and the vacuum hoses | (-3.4, 18.2, 22.8) | U | — |
| `elec.layout.speed_dash_switch` | Speed control on-off switch: middle of its pod, which hangs under the lower edge of the dash on the passenger side of the center stack, its knob facing the seats. Ford put it above the radio (S8515), but on this car the A/C louver fills that place. | (-6.2, 38.9, 23.6) | U | — |
| `elec.layout.speed_release_relay` | Brake release relay, on the right side of the pedal support | (9.4, 26.4, 27.9) | C | S8515 |
| `elec.layout.speed_exit` | Speed control harness through the firewall, at the convertible top plug's hole | (-19.4, 18.2, 29.95) | C | S8515 |
| `elec.layout.ground_front` | Front ground, a bolt at the middle of the radiator support's lower panel | (0.0, -27.7, 15.75) | C | S8504 |
| `elec.layout.ground_dash` | Inside ground, the pedal support behind the cluster | (16.9, 31.9, 28.15) | C | S8504 |
| `elec.layout.ground_rear` | Rear ground, a screw in the trunk floor's left rear corner, below the left tail lamp | (21.6, 143.6, 20.48) | C | S8504 |
| `elec.layout.backup_switch` | Back-up lamp switch, through the lip of the shifter's bracket: rear face of the lip | (2.71, 41.18, 13.38) | U | — |
| `elec.layout.wire_diameter` | Drawn diameters: cables 0.42; 10 gauge 0.19; everything else 0.14, fatter than life so that a wire can be tapped | 0.14 in | U | — |

#### Harness routes

Which way a run goes is Ford's where a source is given; the exact line is fitted to the model and lives in `blender/assets/mustang/wiring/layout.py`.

| Run | Route | Conf | Src |
| --- | --- | --- | --- |
| Underhood harness | Firewall plug, along the left inner fender, round the engine side of the left shock tower, down to the opening low in the left end of the radiator support, across below the condenser, back through the opening on the right, between the battery tray and the inner fender, and up past the regulator to the starter relay | C | S8504 |
| Front lamps | Off the underhood harness ahead of the support, both sides: up behind the headlamps, with legs to the parking lamp, the side marker and the inner headlamp | C | S8504 |
| Alternator harness 14305 | 15.5 in from the alternator along the right inner fender to plug C2, beside the regulator | B | S8511 |
| Battery cables | Positive, rearward to the relay's front stud. Ground, down past the battery to the right front of the block. | U | — |
| Starter cable | Down the right apron behind the battery, back under the manifold to the starter | U | — |
| Engine gauge feed 14289 | Firewall plug C4, a short jumper strapped to the firewall, along the inner edge of the left rocker cover, then three ends: coil, temperature sender, oil switch | C | S8510 S8511 |
| Dash trunk | Firewall plug and fuse panel, up and over the pedal support, behind the cluster, on to the middle of the dash | C | S8504 |
| Column branch | Off the dash trunk down to plug C10 and the brake light switch | U | — |
| Dimmer branch | Firewall plug, down the left kick panel to the toe board | U | — |
| Tail harness | Left kick panel, along the left sill, up behind the side panel, over the wheelhouse, down inside the left quarter, behind the left tail lamp, across behind the tail panel | C | S8504 |
| Fuel sender branch | Off the tail harness through the trunk floor to the tank | U | — |
| Back-up lamp branch | Plug C11, down the firewall, out beside the bellhousing, back along the gearbox | U | — |
| A/C clutch lead | Out of the firewall near the center, along the inner edge of the left rocker cover, to the compressor on the left of the engine. Ford's page shows only that it is a separate lead with a bullet at each end. | U | — |
| Speed control | Dash center, behind the A/C case and round its outer end, out of the firewall, to the regulator behind the right shock tower. The on-off switch's two wires leave it behind the A/C case, run down the inboard wall of the glove box, then along the front of the dash's lower lip to the switch. | C | S8515 |
| Hood indicators | From the firewall plug up the left hood hinge and along the hood's inner frame; the right lead crosses the hood | U | — |

**How it looks.** The harnesses are wrapped in black cloth or vinyl tape, not plastic loom, with the last few inches of each wire bare of tape. The pink wire is noticeably fatter and softer than the others. The underhood harness is nearly invisible from above between the core support's two holes. The regulator is a flat black steel box. The relay is a black can with two large studs facing front and rear and two small pins on top. The battery cables are black. The A/C clutch lead and the engine gauge feed are separate thin runs across the firewall. Hold each harness with a clip about every 12 in.

### Part tree

The wires themselves are drawn under `elec.harness`, one for each row of the wire tables. Gauges, lamps, the rim switch, the blower motor, the senders and the speed control regulator and bellows belong to the interior, body, engine, cooling and chassis sections. If another section already draws one of the switches below, keep its part and drop this one.

```parttree
elec | Electrical | - | asset:mustang_electrical
  elec.battery | Battery | plastic_black | unit
  elec.battery_clamp | Battery hold-down clamp and hook bolts | zinc_plated
  elec.battery_tray | Battery tray | paint_chassis_black
  elec.starter_relay | Starter relay | plastic_black | unit
  elec.regulator | Voltage regulator | paint_satin_black | unit
  elec.regulator_shield | Regulator splash shield | rubber_black
  elec.capacitor | Radio noise capacitor | zinc_plated | unit
  elec.horn_relay | Horn relay | zinc_plated | unit
  elec.horn_{lh,rh} | {Left,Right} horn | paint_satin_black | unit
  elec.fuse_panel | Fuse panel | plastic_black
    elec.fuse_panel.fuse_{1,2,3,5,6,7} | Fuse, position {1,2,3,5,6,7} | glass
  elec.turn_flasher | Turn signal flasher | aluminum_machined | unit
  elec.hazard_flasher | Hazard flasher | aluminum_machined | unit
  elec.ignition_switch | Ignition switch | zinc_plated | unit
  elec.light_switch | Headlight switch | phenolic | unit
  elec.dimmer_switch | Headlight dimmer switch | zinc_plated | unit
  elec.wiper_switch | Wiper switch | phenolic | unit
  elec.wiper_motor | Wiper motor | paint_satin_black | unit
  elec.brake_switch | Brake light switch | plastic_black | unit
  elec.backup_switch | Back-up lamp switch, on the transmission | zinc_plated | unit
  elec.gauge_limiter | Instrument voltage limiter, behind the cluster | zinc_plated | unit
  elec.ac_breaker | A/C circuit breaker | zinc_plated | unit
  elec.blower_switch | A/C blower switch | phenolic | unit
  elec.ac_mode_switch | A/C mode switch | plastic_black | unit
  elec.deice_switch | De-icing switch | zinc_plated | unit
  elec.speed_switch | Speed control on-off switch | plastic_black | unit
  elec.speed_relay | Speed control brake release relay | zinc_plated | unit
  elec.gauge_feed_grommet | Firewall grommet, engine gauge feed | rubber_black
  elec.gauge_feed_strap | Gauge feed jumper strap | plastic_black
  elec.c1 | Firewall plug C1, engine half | plastic_black | connector
  elec.c1_dash | Firewall plug C1, inside half | plastic_black | connector
  elec.c2 | Alternator plug C2 | plastic_black | connector
  elec.c3 | Regulator plug C3 | plastic_black | connector
  elec.c4 | Engine gauge feed plug C4 | plastic_black | connector
  elec.c5 | Cluster plug C5 | plastic_black | connector
  elec.c6 | Tachometer plug C6 | plastic_black | connector
  elec.c7 | Ignition switch plug C7 | plastic_black | connector
  elec.c8 | Headlight switch plug C8 | plastic_black | connector
  elec.c9 | Dimmer plug C9 | plastic_black | connector
  elec.c10 | Turn signal plug C10 | plastic_black | connector
  elec.c11 | Start and back-up plug C11 | plastic_black | connector
  elec.c12 | Wiper switch plug C12 | plastic_black | connector
  elec.c13 | Wiper motor plug C13 | plastic_black | connector
  elec.c14 | Yellow accessory plug C14 | plastic_natural | connector
  elec.c15 | A/C feed plug C15 | plastic_black | connector
  elec.c16 | Blower switch plug C16 | plastic_black | connector
  elec.c17 | Blower resistor plug C17 | plastic_black | connector
  elec.c18 | A/C clutch bullet C18 | plastic_black | connector
  elec.c19 | Compressor clutch bullet C19 | plastic_black | connector
  elec.c20 | Speed control jumper C20 | plastic_black | connector
  elec.c21 | Speed control regulator plug C21 | plastic_black | connector
  elec.c22 | Speed control lever plug C22 | plastic_black | connector
  elec.c23 | Tail harness plug C23 | plastic_black | connector
  elec.c24 | Left outer headlamp plug C24 | plastic_black | connector
  elec.c25 | Left inner headlamp plug C25 | plastic_black | connector
  elec.c26 | Right outer headlamp plug C26 | plastic_black | connector
  elec.c27 | Right inner headlamp plug C27 | plastic_black | connector
  elec.c28 | Brake light switch plug C28 | plastic_black | connector
  elec.c29 | Fuel sender terminal C29 | plastic_black | connector
  elec.harness | Harness: wires and cables | -
    elec.harness.loom_front | Harness tape, underhood, firewall plug to the regulator | rubber_black
    elec.harness.loom_lamps_lh | Harness tape, left front lamps | rubber_black
    elec.harness.loom_lamps_rh | Harness tape, right front lamps | rubber_black
    elec.harness.loom_alternator | Harness tape, alternator harness | rubber_black
    elec.harness.loom_gauge_feed | Harness tape, engine gauge feed | rubber_black
    elec.harness.loom_dash | Harness tape, behind the dash | rubber_black
    elec.harness.loom_column | Harness tape, steering column branch | rubber_black
    elec.harness.loom_tail | Harness tape, left sill to the trunk | rubber_black
    elec.harness.loom_ac | Harness tape, A/C clutch lead | rubber_black
    elec.harness.loom_speed | Harness tape, speed control | rubber_black
    elec.harness.pwr_w37_main | Main feed, relay to firewall (circuit 37) | rubber_black | wire wire:elec.pwr.w37_main
    elec.harness.pwr_w21 | Ignition switch feed (circuit 21) | rubber_black | wire wire:elec.pwr.w21
    elec.harness.pwr_w25 | Headlight switch feed (circuit 25) | rubber_black | wire wire:elec.pwr.w25
    elec.harness.pwr_w37a | Fuse panel battery feed (circuit 37A) | rubber_black | wire wire:elec.pwr.w37a
    elec.harness.pwr_w297 | Accessory feed (circuit 297) | rubber_black | wire wire:elec.pwr.w297
    elec.harness.start_cable_battery | Battery cable | rubber_black | wire wire:elec.start.cable_battery
    elec.harness.start_cable_starter | Starter cable | rubber_black | wire wire:elec.start.cable_starter
    elec.harness.start_cable_ground | Battery ground cable | rubber_black | wire wire:elec.start.cable_ground
    elec.harness.start_w32_switch | Start wire, switch to plug C11 (circuit 32) | rubber_black | wire wire:elec.start.w32_switch
    elec.harness.start_w32_relay | Start wire, plug C11 to relay (circuit 32) | rubber_black | wire wire:elec.start.w32_relay
    elec.harness.gnd_engine_body | Engine ground strap | rubber_black | wire wire:elec.gnd.engine_body
    elec.harness.gnd_front | Front ground (circuit 57) | rubber_black | wire wire:elec.gnd.front
    elec.harness.gnd_dash | Inside ground (circuit 57) | rubber_black | wire wire:elec.gnd.dash
    elec.harness.gnd_rear | Rear ground (circuit 57) | rubber_black | wire wire:elec.gnd.rear
    elec.harness.ign_w16_switch | Coil feed, switch to tachometer (circuit 16) | rubber_black | wire wire:elec.ign.w16_switch
    elec.harness.ign_w16_pink | Pink resistance wire (circuit 16A) | rubber_black | wire wire:elec.ign.w16_pink
    elec.harness.ign_w16_coil | Coil feed on the engine (circuit 16) | rubber_black | wire wire:elec.ign.w16_coil
    elec.harness.ign_w262_relay | Cranking bypass, relay to firewall (circuit 262) | rubber_black | wire wire:elec.ign.w262_relay
    elec.harness.ign_w262_dash | Cranking bypass, inside (circuit 262) | rubber_black | wire wire:elec.ign.w262_dash
    elec.harness.ign_points | Points lead | rubber_black | wire wire:elec.ign.points
    elec.harness.chg_w38 | Alternator output (circuit 38) | rubber_black | wire wire:elec.chg.w38
    elec.harness.chg_w35 | Field wire (circuit 35) | rubber_black | wire wire:elec.chg.w35
    elec.harness.chg_w4 | Stator wire (circuit 4) | rubber_black | wire wire:elec.chg.w4
    elec.harness.chg_w26 | Regulator ground (circuit 26) | rubber_black | wire wire:elec.chg.w26
    elec.harness.chg_w152 | Regulator battery wire (circuit 152) | rubber_black | wire wire:elec.chg.w152
    elec.harness.chg_w152a | Capacitor lead (circuit 152A) | rubber_black | wire wire:elec.chg.w152a
    elec.harness.chg_w904 | ALT lamp wire, underhood (circuit 904) | rubber_black | wire wire:elec.chg.w904
    elec.harness.chg_w643 | ALT lamp wire, inside (circuit 643) | rubber_black | wire wire:elec.chg.w643
    elec.harness.chg_w30_lamp | ALT lamp feed (circuit 30) | rubber_black | wire wire:elec.chg.w30_lamp
    elec.harness.gauge_w30_resistor | Gauge limiter resistance wire (circuit 30) | rubber_black | wire wire:elec.gauge.w30_resistor
    elec.harness.gauge_w640 | Warning lamp feed (circuit 640) | rubber_black | wire wire:elec.gauge.w640
    elec.harness.gauge_w39_engine | Temperature wire, engine (circuit 39) | rubber_black | wire wire:elec.gauge.w39_engine
    elec.harness.gauge_w39_dash | Temperature wire, inside (circuit 39) | rubber_black | wire wire:elec.gauge.w39_dash
    elec.harness.gauge_w31_engine | Oil lamp wire, engine (circuit 31) | rubber_black | wire wire:elec.gauge.w31_engine
    elec.harness.gauge_w31_dash | Oil lamp wire, inside (circuit 31) | rubber_black | wire wire:elec.gauge.w31_dash
    elec.harness.gauge_w29 | Fuel gauge wire (circuit 29) | rubber_black | wire wire:elec.gauge.w29
    elec.harness.gauge_w977 | BRAKE lamp wire (circuit 977) | rubber_black | wire wire:elec.gauge.w977
    elec.harness.gauge_w57 | Cluster ground (circuit 57) | rubber_black | wire wire:elec.gauge.w57
    elec.harness.gauge_w19 | Cluster lighting (circuit 19) | rubber_black | wire wire:elec.gauge.w19
    elec.harness.gauge_w34 | High beam lamp wire (circuit 34) | rubber_black | wire wire:elec.gauge.w34
    elec.harness.light_w15 | Headlamp feed to the dimmer (circuit 15) | rubber_black | wire wire:elec.light.w15
    elec.harness.light_w12 | High beam (circuit 12) | rubber_black | wire wire:elec.light.w12
    elec.harness.light_w13 | Low beam (circuit 13) | rubber_black | wire wire:elec.light.w13
    elec.harness.light_w11 | Parking lamps (circuit 11) | rubber_black | wire wire:elec.light.w11
    elec.harness.light_marker | Front side markers | rubber_black | wire wire:elec.light.marker
    elec.harness.light_w14 | Tail lamps (circuit 14) | rubber_black | wire wire:elec.light.w14
    elec.harness.light_w19_switch | Instrument lighting to the fuse (circuit 19) | rubber_black | wire wire:elec.light.w19_switch
    elec.harness.light_w54 | Courtesy lamp feed (circuit 54) | rubber_black | wire wire:elec.light.w54
    elec.harness.light_w53 | Courtesy lamps, switched (circuit 53) | rubber_black | wire wire:elec.light.w53
    elec.harness.light_w10 | Brake light switch feed (circuit 10) | rubber_black | wire wire:elec.light.w10
    elec.harness.light_w511 | Stop lamp signal (circuit 511) | rubber_black | wire wire:elec.light.w511
    elec.harness.light_w140_feed | Back-up switch feed (circuit 140) | rubber_black | wire wire:elec.light.w140_feed
    elec.harness.light_w140 | Back-up lamps (circuit 140) | rubber_black | wire wire:elec.light.w140
    elec.harness.turn_w8 | Turn flasher feed (circuit 8) | rubber_black | wire wire:elec.turn.w8
    elec.harness.turn_w44 | Turn flasher output (circuit 44) | rubber_black | wire wire:elec.turn.w44
    elec.harness.turn_w383 | Hazard flasher feed (circuit 383) | rubber_black | wire wire:elec.turn.w383
    elec.harness.turn_w385 | Hazard flasher output (circuit 385) | rubber_black | wire wire:elec.turn.w385
    elec.harness.turn_w2 | Right front turn (circuit 2) | rubber_black | wire wire:elec.turn.w2
    elec.harness.turn_w3 | Left front turn (circuit 3) | rubber_black | wire wire:elec.turn.w3
    elec.harness.turn_w5 | Right rear stop and turn (circuit 5) | rubber_black | wire wire:elec.turn.w5
    elec.harness.turn_w9 | Left rear stop and turn (circuit 9) | rubber_black | wire wire:elec.turn.w9
    elec.harness.turn_w49 | Right turn indicator (circuit 49) | rubber_black | wire wire:elec.turn.w49
    elec.harness.turn_w50 | Left turn indicator (circuit 50) | rubber_black | wire wire:elec.turn.w50
    elec.harness.turn_hood_rh | Right hood indicator | rubber_black | wire wire:elec.turn.hood_rh
    elec.harness.turn_hood_lh | Left hood indicator | rubber_black | wire wire:elec.turn.hood_lh
    elec.harness.horn_feed | Horn relay feed (circuit 10) | rubber_black | wire wire:elec.horn.feed
    elec.harness.horn_w482 | Horn relay control (circuit 482) | rubber_black | wire wire:elec.horn.w482
    elec.harness.horn_w460 | Rim switch ground (circuit 460) | rubber_black | wire wire:elec.horn.w460
    elec.harness.horn_out | Horn feed | rubber_black | wire wire:elec.horn.out
    elec.harness.wiper_feed | Wiper feed | rubber_black | wire wire:elec.wiper.feed
    elec.harness.wiper_w58 | Wiper low (circuit 58) | rubber_black | wire wire:elec.wiper.w58
    elec.harness.wiper_w56 | Wiper high (circuit 56) | rubber_black | wire wire:elec.wiper.w56
    elec.harness.wiper_w63 | Wiper park (circuit 63) | rubber_black | wire wire:elec.wiper.w63
    elec.harness.wiper_w28 | Wiper ground (circuit 28) | rubber_black | wire wire:elec.wiper.w28
    elec.harness.wiper_washer | Washer pump feed | rubber_black | wire wire:elec.wiper.washer
    elec.harness.ac_w297b | A/C feed (circuit 297B) | rubber_black | wire wire:elec.ac.w297b
    elec.harness.ac_w257a | A/C feed to the breaker (circuit 257A) | rubber_black | wire wire:elec.ac.w257a
    elec.harness.ac_w257 | Blower switch feed (circuit 257) | rubber_black | wire wire:elec.ac.w257
    elec.harness.ac_w268 | Blower low (circuit 268) | rubber_black | wire wire:elec.ac.w268
    elec.harness.ac_w269 | Blower medium (circuit 269) | rubber_black | wire wire:elec.ac.w269
    elec.harness.ac_w270 | Blower high (circuit 270) | rubber_black | wire wire:elec.ac.w270
    elec.harness.ac_w913 | Blower motor feed (circuit 913) | rubber_black | wire wire:elec.ac.w913
    elec.harness.ac_blower_ground | Blower ground | rubber_black | wire wire:elec.ac.blower_ground
    elec.harness.ac_w348 | Clutch feed, blower switch (circuit 348) | rubber_black | wire wire:elec.ac.w348
    elec.harness.ac_w348a | Clutch feed, mode switch (circuit 348A) | rubber_black | wire wire:elec.ac.w348a
    elec.harness.ac_w348b | Clutch feed, de-icing switch (circuit 348B) | rubber_black | wire wire:elec.ac.w348b
    elec.harness.ac_clutch | Clutch lead (circuit 348) | rubber_black | wire wire:elec.ac.clutch
    elec.harness.speed_feed | Speed control feed | rubber_black | wire wire:elec.speed.feed
    elec.harness.speed_run | Speed control power | rubber_black | wire wire:elec.speed.run
    elec.harness.speed_w923 | Speed control, violet (circuit 923) | rubber_black | wire wire:elec.speed.w923
    elec.harness.speed_w924 | Speed control, red (circuit 924) | rubber_black | wire wire:elec.speed.w924
    elec.harness.speed_w925 | Speed control, white (circuit 925) | rubber_black | wire wire:elec.speed.w925
    elec.harness.speed_w914 | Speed control, brake signal (circuit 914) | rubber_black | wire wire:elec.speed.w914
    elec.harness.speed_w592 | Speed control, cut-off (circuit 592) | rubber_black | wire wire:elec.speed.w592
    elec.harness.acc_w40 | Lighter feed (circuit 40) | rubber_black | wire wire:elec.acc.w40
    elec.harness.acc_w54_clock | Clock feed (circuit 54) | rubber_black | wire wire:elec.acc.w54_clock
    elec.harness.acc_w137 | Radio feed (circuit 137) | rubber_black | wire wire:elec.acc.w137
```

### Fasteners

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.starter_relay.screw` | Starter relay to inner fender screws | 2 | Hex washer head tapping screw; size not published | No published torque (tapping screw) | any | B | S8517 | 1969 underhood hardware kit. The relay grounds through these screws. |
| `elec.regulator.screw` | Voltage regulator to inner fender screws | 3 | Hex washer head tapping screw; size not published | No published torque (tapping screw) | any | C | S8517 | From the 1968 kit, which lists the regulator alone. The 1969 kit lists five for the regulator and its splash shield together. |
| `elec.regulator_shield.screw` | Regulator splash shield screws | TBD | Hex washer head tapping screw; size not published | No published torque (tapping screw) | any | C | S8517 | Two, if the kits are read together |
| `elec.battery_tray.bolt` | Battery tray bolts | 4 | Not published; two go into clip-on U-nuts, two take nuts | Standard Grade 5/8 fastener torque by diameter | any | B | S8517 | 1965–70 mounting kit: 4 bolts, 2 U-nuts, 2 nuts |
| `elec.battery_clamp.nut` | Battery hold-down nuts, on hook bolts | 2 | Not published | No published torque (battery hold-down) | any | B | S8517 | 1967–70 kits: two hook bolts and two nuts |
| `elec.c1.bolt` | Firewall plug retaining bolt | TBD | Not published | No published torque | any | U | — | Look for one in the middle of the plug |
| `elec.fuse_panel.screw` | Fuse panel screws | TBD | Not published | No published torque (screw) | any | U | — | |
| `elec.horn_{lh,rh}.bolt` | {Left,Right} horn bracket bolt | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | |
| `elec.horn_relay.screw` | Horn relay screws | TBD | Not published | No published torque (screw) | any | U | — | |
| `elec.wiper_motor.bolt` | Wiper motor bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | |
| `elec.ignition_switch.nut` | Ignition switch bezel | TBD | Not published | No published torque (panel nut) | any | U | — | |
| `elec.light_switch.nut` | Headlight switch bezel nut | TBD | Not published | No published torque (panel nut) | any | U | — | |
| `elec.dimmer_switch.screw` | Dimmer switch screws | TBD | Not published | No published torque (screw) | any | U | — | |
| `elec.gauge_feed_strap.screw` | Gauge feed jumper strap screw | TBD | Not published | No published torque (screw) | any | U | — | |

### Wiring

Colors are Ford's: the base color first, then the stripe. Ford's 1969 charts print plain GREEN, BLUE and VIOLET. The color codes this app knows have no plain green or plain blue, so green is written `DG`, blue `DB` and violet `P`. The circuit numbers come from Ford's 1967 and 1968 Mustang lists, its 1969 truck wiring book and a 1969 cluster plug guide: Ford kept most circuits' numbers and colors across its cars and years. The exceptions met so far: 35 was white in 1967, 270 gained and lost a yellow stripe, and 977 is printed red in 1968.

#### Power

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.pwr.w37_main` | Power | Starter relay, battery stud | Firewall plug C1 | BK/Y | 37 | Main feed to the inside of the car, 10 gauge. Hot at all times; not fused. | A | S8501 S8505 S8506 |
| `elec.pwr.w21` | Power | Firewall plug C1, inside splice | Ignition switch B (C7) | Y | 21 | Ignition switch feed, hot at all times | A | S8501 S8505 S8506 |
| `elec.pwr.w25` | Power | Firewall plug C1, inside splice | Headlight switch B (C8) | BK/O | 25 | Headlight switch feed, 12 gauge, hot at all times | A | S8501 S8505 S8506 |
| `elec.pwr.w37a` | Power | Firewall plug C1, inside splice | Fuse panel, battery side | BK/Y | 37A | Feeds the lighter, courtesy and hazard fuses. The route is the 1969 Bronco drawing's. | B | S8505 |
| `elec.pwr.w297` | Power | Ignition switch A (C7) | Fuse panel, accessory side | BK/DG | 297 | Accessory feed, hot in ACC and RUN | A | S8501 S8505 S8506 |

#### Starting and grounds

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.start.cable_battery` | Starting | Battery positive | Starter relay, battery stud | BK | — | Battery cable | C | S8501 |
| `elec.start.cable_starter` | Starting | Starter relay, starter stud | Starter motor | BK | — | Starter cable | C | S8501 |
| `elec.start.cable_ground` | Starting | Battery negative | Engine block | BK | — | Battery ground cable | C | S8501 |
| `elec.start.w32_switch` | Starting | Ignition switch S (C7) | Plug C11 under the dash | R/DB | 32 | Start signal, hot in START only | B | S8501 S8506 S8504 |
| `elec.start.w32_relay` | Starting | Plug C11, through firewall plug C1 | Starter relay S | R/DB | 32 | Closes the relay. On a manual transmission car the two start wires are joined at C11. | B | S8501 S8506 S8504 |
| `elec.gnd.engine_body` | Grounds | Back of the engine | Firewall | BK | — | Engine-to-body ground strap | U | — |
| `elec.gnd.front` | Grounds | Headlight harness | Grille support bolt at the core support | BK | 57 | Lamps and horns at the front | C | S8504 |
| `elec.gnd.dash` | Grounds | Dash harness | Brace behind the cluster | BK | 57 | Switches, blower and lamps inside | C | S8504 |
| `elec.gnd.rear` | Grounds | Tail harness | Body beside the left tail lamp | BK | 57 | Rear lamps | C | S8504 |

#### Ignition

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.ign.w16_switch` | Ignition | Ignition switch C (C7) | Tachometer plug C6 | R/DG | 16 | Coil feed to the tachometer, 14 gauge. Hot in RUN and START. | B | S8501 S8506 S8504 |
| `elec.ign.w16_pink` | Ignition | Tachometer plug C6 | Firewall plug C4 | PK | 16A | Resistance wire, 1.30–1.40 ohm | A | S8501 S8505 S8506 S8510 |
| `elec.ign.w16_coil` | Ignition | Firewall plug C4 | Coil positive | R/DG | 16 | Coil feed on the engine | B | S8501 S8506 S8504 |
| `elec.ign.w262_relay` | Ignition | Starter relay I | Firewall plug C1 | BR | 262 | Full voltage to the coil while cranking | A | S8501 S8506 S8509 |
| `elec.ign.w262_dash` | Ignition | Firewall plug C1 | Firewall plug C4, coil cavity | BR | 262 | Joins the coil feed after the pink wire | B | S8501 |
| `elec.ign.points` | Ignition | Coil negative | Distributor | BK | — | Points lead, switched to ground by the points | B | S8501 S8511 |

#### Charging

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.chg.w38` | Charging | Alternator BAT, through plug C2 | Starter relay, battery stud | BK | 38 | Alternator output. Hot at all times. | A | S8511 S8505 S8501 |
| `elec.chg.w35` | Charging | Regulator F, through plugs C3 and C2 | Alternator FLD | O | 35 | Field | A | S8511 S8505 S8501 |
| `elec.chg.w4` | Charging | Alternator STA, through plug C2 | Regulator S (C3) | W/BK | 4 | Stator voltage, closes the field relay | A | S8511 S8506 S8508 |
| `elec.chg.w26` | Charging | Alternator GRD, through plug C2 | Regulator case | BK/R | 26 | Ground between alternator and regulator. Early 1969 cars ground it at the block instead. | A | S8511 S8505 |
| `elec.chg.w152` | Charging | Starter relay battery stud, at a splice | Regulator A (C3) | Y | 152 | Battery sense and field supply, hot at all times | A | S8505 S8506 |
| `elec.chg.w152a` | Charging | Regulator A (C3) | Radio noise capacitor | Y | 152A | Capacitor lead | A | S8505 S8504 |
| `elec.chg.w904` | Charging | Firewall plug C1 | Regulator I (C3) | DG/R | 904 | ALT lamp circuit, under the hood. On a car with an ammeter the same wire goes to S. | B | S8501 S8505 S8516 |
| `elec.chg.w643` | Charging | Cluster plug C5, cavity 7 | Firewall plug C1 | Y/BK | 643 | ALT lamp circuit, inside | B | S8501 S8502 S8503 |
| `elec.chg.w30_lamp` | Charging | Accessory feed 297 | Cluster plug C5, cavity 6 | BK/DG | 30 | ALT lamp feed, hot in ACC and RUN | B | S8502 S8505 S8508 |

#### Gauges and cluster

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.gauge.w30_resistor` | Gauges | Accessory feed 297 | Cluster plug C5, cavity 13 | P | 30 | Gauge limiter feed, a 12.1 ohm resistance wire | B | S8502 S8508 S8509 |
| `elec.gauge.w640` | Gauges | Ignition switch C circuit | Cluster plug C5, cavity 8 | R/Y | 640 | OIL and BRAKE lamp feed. It has to be hot in START as well as RUN, or the BRAKE lamp's bulb check could not work; where it joins was not found. | B | S8502 S8505 S8506 |
| `elec.gauge.w39_engine` | Gauges | Temperature sender | Firewall plug C4 | R/W | 39 | Temperature signal | A | S8501 S8505 S8504 |
| `elec.gauge.w39_dash` | Gauges | Firewall plug C4 | Cluster plug C5, cavity 16 | R/W | 39 | Temperature signal | A | S8501 S8502 S8505 |
| `elec.gauge.w31_engine` | Gauges | Oil pressure switch | Firewall plug C4 | W/R | 31 | OIL lamp. Owners of tachometer cars report this engine wire black. | B | S8501 S8505 S8516 |
| `elec.gauge.w31_dash` | Gauges | Firewall plug C4 | Cluster plug C5, cavity 11 | W/R | 31 | OIL lamp | A | S8501 S8502 S8505 |
| `elec.gauge.w29` | Gauges | Fuel sender in the tank | Cluster plug C5, cavity 15 | Y/W | 29 | Fuel signal, through the tail harness | A | S8501 S8502 S8505 |
| `elec.gauge.w977` | Gauges | Brake pressure warning switch | Cluster plug C5, cavity 12 | P | 977 | BRAKE lamp. A branch goes to the ignition switch PO terminal, which lights the lamp in START as a bulb check. | A | S8501 S8502 S8505 |
| `elec.gauge.w57` | Gauges | Cluster plug C5, cavity 4 | Inside ground | BK | 57 | Cluster ground | A | S8502 S8505 S8506 |
| `elec.gauge.w19` | Gauges | Instrument lamp fuse | Cluster plug C5, cavities 2 and 5 | DB/R | 19 | Cluster lighting | A | S8501 S8502 S8505 |
| `elec.gauge.w34` | Gauges | Dimmer switch, high side | Cluster plug C5, cavity 3 | DG/BK | 34 | High beam lamp | A | S8502 S8505 S8506 |

#### Lights

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.light.w15` | Lights | Headlight switch H (C8) | Dimmer switch (C9) | R/Y | 15 | Headlamp feed | B | S8501 S8504 S8506 |
| `elec.light.w12` | Lights | Dimmer switch (C9) | All four headlamps, through C1 | DG/BK | 12 | High beam | B | S8501 S8504 S8506 |
| `elec.light.w13` | Lights | Dimmer switch (C9) | Outer headlamps, through C1 | R/BK | 13 | Low beam | B | S8501 S8504 S8506 |
| `elec.light.w11` | Lights | Headlight switch P (C8) | Front park lamps, through C1 | BK/Y | 11 | Parking lamps | B | S8501 S8504 S8506 |
| `elec.light.marker` | Lights | Parking lamp circuit | Front side markers | BR | — | Side markers, as drawn | C | S8501 |
| `elec.light.w14` | Lights | Headlight switch R (C8) | Tail, license and rear marker lamps | BK | 14 | Tail lamps | A | S8501 S8506 S8508 |
| `elec.light.w19_switch` | Lights | Headlight switch I (C8) | Instrument lamp fuse | DB/R | 19 | Dimmed instrument lighting | A | S8501 S8504 S8505 |
| `elec.light.w54` | Lights | Courtesy fuse | Headlight switch D1, door switches, trunk lamp | DG/Y | 54 | Courtesy lamp feed, hot at all times | B | S8501 S8504 S8506 |
| `elec.light.w53` | Lights | Headlight switch D2 and door switches | Dome and courtesy lamps | BK/DB | 53 | Switched courtesy lamps | A | S8501 S8504 S8505 |
| `elec.light.w10` | Lights | Headlight switch breaker | Brake light switch (C28) | DG/R | 10 | Stop lamp feed, hot at all times. Painless feeds it from the fuse panel instead. | B | S8501 S8506 S8508 |
| `elec.light.w511` | Lights | Brake light switch (C28) | Turn signal switch (C10) | LG | 511 | Stop lamp signal. Ford prints it green. | B | S8501 S8504 S8506 |
| `elec.light.w140_feed` | Lights | Fuse panel, through plug C11 | Back-up lamp switch on the transmission | BK/R | 140 | Back-up lamp feed, hot in ACC and RUN | C | S8501 S8504 |
| `elec.light.w140` | Lights | Back-up lamp switch, through plug C11 | Back-up lamps | BK/R | 140 | Back-up lamps | B | S8501 S8504 S8506 |

#### Turn signals and hazard

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.turn.w8` | Turn signals | Fuse panel | Turn flasher | O/Y | 8 | Flasher feed, hot in ACC and RUN | A | S8505 S8506 |
| `elec.turn.w44` | Turn signals | Turn flasher | Turn signal switch (C10) | DB | 44 | Flashing feed. Ford prints it blue. | A | S8501 S8505 S8508 |
| `elec.turn.w383` | Turn signals | Fuse panel | Hazard flasher | R/W | 383 | Hazard feed, hot at all times | A | S8505 S8506 |
| `elec.turn.w385` | Turn signals | Hazard flasher | Turn signal switch (C10) | W/R | 385 | Hazard flashing feed | A | S8505 S8506 S8504 |
| `elec.turn.w2` | Turn signals | Turn signal switch (C10) | Right front lamp, through C1 | W/DB | 2 | Right front turn | A | S8501 S8506 S8508 |
| `elec.turn.w3` | Turn signals | Turn signal switch (C10) | Left front lamp, through C1 | DG/W | 3 | Left front turn | A | S8501 S8506 S8508 |
| `elec.turn.w5` | Turn signals | Turn signal switch (C10) | Right rear lamps | O/DB | 5 | Right rear stop and turn | B | S8501 S8504 S8506 |
| `elec.turn.w9` | Turn signals | Turn signal switch (C10) | Left rear lamps | DG/O | 9 | Left rear stop and turn | B | S8501 S8504 S8506 |
| `elec.turn.w49` | Turn signals | Right front turn circuit | Cluster plug C5, cavity 14 | W/DB | 49 | Right turn lamp in the cluster | A | S8502 S8505 S8508 |
| `elec.turn.w50` | Turn signals | Left front turn circuit | Cluster plug C5, cavity 17 | DG/W | 50 | Left turn lamp in the cluster | A | S8502 S8505 S8506 |
| `elec.turn.hood_rh` | Turn signals | Right front turn circuit | Right hood scoop indicator | W/DB | — | Right hood indicator | C | S8501 |
| `elec.turn.hood_lh` | Turn signals | Left front turn circuit | Left hood scoop indicator | DG/W | — | Left hood indicator | C | S8501 |

#### Horn

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.horn.feed` | Horn | Headlight switch breaker | Horn relay | DG/R | 10 | Horn relay feed, hot at all times. Only a chart says the headlight switch breaker feeds it; no drawing read shows the wire. | C | S8518 |
| `elec.horn.w482` | Horn | Horn relay coil | Turn signal switch (C10), to the rim switch | DB/Y | 482 | Horn relay control; the rim switch grounds it | B | S8501 S8504 S8506 |
| `elec.horn.w460` | Horn | Turn signal switch (C10), from the rim switch | Inside ground | Y | 460 | Rim switch ground | B | S8501 S8504 S8506 |
| `elec.horn.out` | Horn | Horn relay | Both horns | DB/Y | — | Horn feed | B | S8501 S8504 |

#### Wipers

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.wiper.feed` | Wipers | Fuse panel | Wiper switch (C12) | W/BK | — | Wiper feed, hot in ACC and RUN | C | S8501 |
| `elec.wiper.w58` | Wipers | Wiper switch (C12) | Wiper motor (C13) | W | 58 | Low speed | B | S8501 S8504 S8506 |
| `elec.wiper.w56` | Wipers | Wiper switch (C12) | Wiper motor (C13) | DB | 56 | High speed | B | S8501 S8504 S8506 |
| `elec.wiper.w63` | Wipers | Wiper switch (C12) | Wiper motor (C13) | R | 63 | Park switch | B | S8501 S8506 |
| `elec.wiper.w28` | Wipers | Wiper switch (C12) | Wiper motor (C13) | BK | 28 | Park return and ground | B | S8501 S8506 |
| `elec.wiper.washer` | Wipers | Wiper switch (C12), through C1 | Washer pump | DG | — | Washer pump feed | B | S8501 S8504 |

#### Air conditioning and blower

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.ac.w297b` | Air conditioning | Accessory feed 297 | Yellow accessory plug C14 | BK/DG | 297B | A/C feed, 12 gauge, hot in ACC and RUN | B | S8506 S8509 |
| `elec.ac.w257a` | Air conditioning | Yellow accessory plug C14 | A/C circuit breaker | Y | 257A | A/C feed | B | S8506 |
| `elec.ac.w257` | Air conditioning | A/C circuit breaker | Blower switch (C16) | Y | 257 | Blower switch feed | B | S8506 |
| `elec.ac.w268` | Air conditioning | Blower switch (C16) | Blower resistor (C17) | R | 268 | Low speed | B | S8506 S8507 S8504 |
| `elec.ac.w269` | Air conditioning | Blower switch (C16) | Blower resistor (C17) | DB | 269 | Medium speed | B | S8506 S8507 S8504 |
| `elec.ac.w270` | Air conditioning | Blower switch (C16) | Blower resistor (C17) | BK | 270 | High speed. Black in 1970; black with a yellow stripe in 1968. | C | S8508 S8504 S8506 |
| `elec.ac.w913` | Air conditioning | Blower resistor (C17) | Blower motor | Y | 913 | Blower motor feed, 12 gauge | B | S8506 |
| `elec.ac.blower_ground` | Air conditioning | Blower motor | Inside ground | BK | — | Blower ground lead | B | S8506 |
| `elec.ac.w348` | Air conditioning | Blower switch (C16) | A/C mode switch, rear tab | DG | 348 | Clutch feed, hot with the blower on | B | S8506 S8507 S8504 |
| `elec.ac.w348a` | Air conditioning | A/C mode switch, front tab | De-icing switch | DG | 348A | Clutch feed, hot in an A/C position. Painless makes it light green. | B | S8506 S8504 |
| `elec.ac.w348b` | Air conditioning | De-icing switch | Bullet plug C18 at the firewall | DG | 348B | Clutch feed, off when the evaporator ices | B | S8506 S8509 |
| `elec.ac.clutch` | Air conditioning | Bullet plug C18 at the firewall | Compressor clutch (C19) | DG | 348 | Clutch lead on the engine (Ford 19A885). Drawn black for 1968. | B | S8504 S8506 S8507 |

#### Speed control

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.speed.feed` | Speed control | Yellow accessory plug C14 | Dash on-off switch | BK/DG | — | Switch feed, hot in ACC and RUN. Color not found; drawn as the feed it comes from. | U | — |
| `elec.speed.run` | Speed control | Dash on-off switch | Speed control regulator (C21) | Y | — | Regulator power. Color not found. | U | — |
| `elec.speed.w923` | Speed control | Turn signal lever (C22) | Speed control regulator (C21) | P | 923 | Set. Colors are a Cougar owner's; the numbers are those Ford's 1967 list gives the same three colors. | C | S8515 S8507 |
| `elec.speed.w924` | Speed control | Turn signal lever (C22) | Speed control regulator (C21) | R | 924 | Common | C | S8515 S8507 |
| `elec.speed.w925` | Speed control | Turn signal lever (C22) | Speed control regulator (C21) | W | 925 | Hold | C | S8515 S8507 |
| `elec.speed.w914` | Speed control | Jumper C20 in the turn signal wiring | Brake release relay | DG | 914 | Brake light signal to the relay: two green wires, one to each half of the jumper | C | S8514 |
| `elec.speed.w592` | Speed control | Brake release relay | Speed control regulator (C21) | DB/W | 592 | Cut-off | C | S8514 S8507 |

#### Accessories

| Wire ID | Circuit | From | To | Color | Ckt # | Function | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `elec.acc.w40` | Accessories | Fuse panel | Cigar lighter | DB/W | 40 | Lighter feed, hot at all times | A | S8501 S8505 S8506 |
| `elec.acc.w54_clock` | Accessories | Courtesy fuse | Clock | DG/Y | 54 | Clock feed, hot at all times | C | S8501 S8518 |
| `elec.acc.w137` | Accessories | Fuse panel | Radio | Y/BK | 137 | Radio feed, hot in ACC and RUN | B | S8504 S8506 |

#### Circuits for the tracer

| Circuit | Wire ids that start with | Parts in it |
| --- | --- | --- |
| Ignition | `elec.ign.` | Ignition switch, tachometer, plugs C6, C7, C4 and C1, coil, distributor, starter relay |
| Charging | `elec.chg.` `elec.pwr.` | Alternator, regulator, starter relay, battery, plugs C2, C3, C1, C5 |
| Starting | `elec.start.` `elec.gnd.` | Battery, starter relay, starter, ignition switch, plugs C11, C7, C1 |
| Air conditioning | `elec.ac.` | Breaker, blower switch, mode switch, de-icing switch, resistor, blower, compressor clutch, plugs C14 to C19 |
| Speed control | `elec.speed.` | Dash switch, turn signal lever, brake light switch, release relay, regulator, plugs C14, C20 to C22 |
| Gauges | `elec.gauge.` | Cluster, limiter, senders, oil switch, plugs C4, C5 |
| Lights and the rest | `elec.light.` `elec.turn.` `elec.horn.` `elec.wiper.` `elec.acc.` | Switches, lamps, flashers, horns, wiper motor |

### Connectors

Ford's 1969 drawings mark connectors with circled letters that change from page to page, so the numbers C1 to C29 are this reference's own.

| Connector | Location | Body | Circuits | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| C1 | Firewall, driver's side | Two halves, about 30 cavities in a 6 by 5 grid, not all used | 37, 2, 3, 11, 12, 13, 32, 262, 904, 643 | C | S8501 |
| C2 | Beside the regulator, right inner fender | 4 wires in line: large black, orange, white/black, black/red | 38, 35, 4, 26 | A | S8511 |
| C3 | On the regulator | 4 cavities in line: I, A, S, F | 904, 152, 4, 35 | B | S8501 S8505 |
| C4 | Top of the firewall near the center | 3 cavities in line | 39, 31, 16 with 262 | B | S8501 S8504 S8511 |
| C5 | Behind the cluster | 18 cavities in two columns of 9 | See the cluster table below | B | S8502 S8503 S8504 |
| C6 | Behind the tachometer | 2 cavities | 16, 16A | B | S8501 S8502 |
| C7 | On the ignition switch | 5 cavities round, one spare | 297, 21, 16, 32, 977 | B | S8501 S8504 |
| C8 | On the headlight switch | 8 blades | 25, 10, 11, 14, 19, 15, 54, 53 | B | S8501 S8504 |
| C9 | On the dimmer switch | 3 blades | 15, 12 with 34, 13 | B | S8501 S8504 |
| C10 | Steering column, below the dash | Curved, 10 cavities in two columns | 482, 2, 3, 511, 460, 385, 9, 5, 44 | B | S8501 S8504 |
| C11 | Under the dash near the firewall | 4 cavities, 2 by 2 | 32, 32, 140 feed, 140 | B | S8501 |
| C12 | On the wiper switch | 7 blades | Wiper feed, 58, 56, 63, 28, washer | B | S8501 S8504 |
| C13 | At the cowl, by the wiper motor | 4 cavities, 2 by 2 | 56, 58, 63, 28 | B | S8501 S8504 |
| C14 | Behind the dash, over the A/C duct | Yellow, 3 cavities | 297B, 257A, speed control feed | B | S8506 S8515 |
| C15 | Behind the dash, by the A/C breaker | 2 cavities | 257 | B | S8506 |
| C16 | On the A/C blower switch | 5 blades | 257, 268, 269, 270, 348 | B | S8506 S8504 |
| C17 | On the blower resistor | 3 cavities | 268, 269, 270 | B | S8506 |
| C18 | Firewall, engine side | Bullet | 348B | B | S8506 |
| C19 | At the compressor clutch | Bullet | 348 | B | S8506 |
| C20 | Between the turn signal plug and the dash harness | A 6 in jumper with a plug at each end (Ford 9A840) | 511, 914 | C | S8514 |
| C21 | On the speed control regulator | Not found | 923, 924, 925, 592 | U | — |
| C22 | Steering column, from the turn signal lever | 3 wires | 923, 924, 925 | C | S8515 |
| C23 | Left kick panel | Not found | 14, 5, 9, 29, 53, 54, 140 | U | — |
| C24 | Left outer headlamp | 3 blades | 12, 13, ground | B | S8504 |
| C25 | Left inner headlamp | 2 blades | 12, ground | B | S8504 |
| C26 | Right outer headlamp | 3 blades | 12, 13, ground | B | S8504 |
| C27 | Right inner headlamp | 2 blades | 12, ground | B | S8504 |
| C28 | On the brake light switch | 2 blades | 10, 511 | B | S8501 S8504 |
| C29 | On the fuel sender | Push-on terminal | 29 | B | S8504 |

Wire sides are as a person sees the back of the plug with the wires coming toward them.

**C1, firewall plug, engine half, as a trade diagram draws it** (S8501, C; the two halves are mirror images, and nobody should trust these positions without looking):

| Row | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Top | 37 main feed | — | 2 right front turn | 3 left front turn | 11 parking lamps | 12 high beam |
| Second | 32 start | empty | 262 cranking bypass | 13 low beam | wire not labeled | 904 ALT lamp |
| Middle | empty | two ammeter cavities, empty on this car | empty | — | empty | empty |
| Fourth | empty | empty | empty | empty | wire not labeled | empty |
| Bottom | empty | wire not labeled | brown, side markers | green, washer | empty | empty |

On the inside half the 37 cavity carries two wires, yellow (21) and black with orange (25). The 904 cavity mates with the yellow and black wire (643) from the ALT lamp.

**C2, alternator plug**, from the large end: BK 38 output; O 35 field; W/BK 4 stator; BK/R 26 ground (S8511, A). The ground's terminal is the opposite sex to the other three, so the plug goes together one way.

**C3, regulator plug**, left to right with the plug below the regulator: I (904), A (152 and the capacitor's 152A), S (4), F (35) (S8501 S8505, B).

**C4, engine gauge feed plug**, left to right or top to bottom: R/W 39 temperature; W/R 31 oil; R/DG 16 coil, with pink 16A and brown 262 both on the inside half (S8501 S8504 S8516, B).

**C5, cluster plug, tachometer car.** Numbers are molded on the plug. Wire side: cavities 18 down to 10 in the left column, 1 down to 9 in the right (S8502 S8503 S8504, B). Diagrams for cars without the tachometer use a completely different order.

| Cavity | Color | Circuit | What it does |
| --- | --- | --- | --- |
| 1 | — | — | Empty |
| 2 | DB/R | 19 | Lighting |
| 3 | DG/BK | 34 | High beam lamp |
| 4 | BK | 57 | Ground |
| 5 | DB/R | 19 | Lighting |
| 6 | BK/DG | 30 | ALT lamp feed |
| 7 | Y/BK | 643 | ALT lamp, to the regulator |
| 8 | R/Y | 640 | OIL and BRAKE lamp feed |
| 9, 10 | — | — | Empty |
| 11 | W/R | 31 | OIL lamp, to the switch |
| 12 | P | 977 | BRAKE lamp, to the switch |
| 13 | P (resistance wire) | 30 | Gauge limiter feed. A black wire, 484, is crimped here too and goes nowhere. |
| 14 | W/DB | 49 | Right turn |
| 15 | Y/W | 29 | Fuel gauge, to the sender |
| 16 | R/W | 39 | Temperature gauge, to the sender |
| 17 | DG/W | 50 | Left turn |
| 18 | — | — | Empty |

**C7, ignition switch plug**, wire side: top left A (297); center B (21); left S (32); bottom C (16); top right PO (977); lower right empty (S8504, B). The switch connects B to A in ACC; B to A and C in RUN; B to S and C in START, with PO grounded (S8505, A).

**C10, turn signal plug**, wire side, top to bottom. Left column: DB/Y horn, W/DB 2, DG/W 3, LG 511, empty. Right column: Y 460, W/R 385, DG/O 9, O/DB 5, DB 44 (S8501 S8504, B).

**C11**, dash half: top left BK/R to the back-up lamps; top right the back-up feed; bottom left R/DB to the relay; bottom right R/DB from the switch (S8501, C).

**C13, wiper motor plug**, dash half: top left DB 56; top right W 58; bottom left R 63; bottom right BK 28 (S8501, C).

#### Fuse panel

Charts for 1969 disagree. The positions below are numbered clockwise from the middle fuse; the drawing and one owner's description fit that order (S8501 S8518 S8520). Read the car's own panel.

| Position | Where | Size | Feeds | Hot | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Middle, standing upright | 14 A (another chart 15 or 20 A) | Turn signals, back-up lamps, washer, radio | ACC, RUN | C | S8513 S8518 |
| 2 | Bottom right | 20 A | Accessories; the drawing puts the wipers and back-up lamps here | ACC, RUN | C | S8501 S8518 |
| 3 | Bottom left | 14 A (30 A with air conditioning in two charts) | Heater blower. An A/C car's blower has its own breaker. | ACC, RUN | C | S8513 S8518 |
| 4 | Left, third | — | Spare | — | C | S8518 |
| 5 | Left, second | 2.5 A (another chart 4 A) | Instrument lighting | Lights on | B | S8506 S8513 |
| 6 | Top left | 14 A (another chart 7.5 A) | Courtesy, trunk and glove box lamps, clock, lighter | Always | C | S8518 S8520 |
| 7 | Top right | 20 A | Hazard flasher | Always | C | S8513 S8518 |

Not on the panel: the headlamps, parking, tail and stop lamps run through circuit breakers inside the headlight switch (one chart rates the lamp breaker 15 A, S8518, C). The A/C feed has its own circuit breaker (S8506, B). The ignition, starter and charging wires have no fuse at all, and no drawing read shows a fuse link.

### Values for the meter

What the meter simulation needs, in the form the F-150's uses. The loads marked U are ordinary values for parts of the kind. The ignition, starting, charging, gauge and A/C rows were run through the app's own circuit solver, and the readings further down for those circuits come out of it.

#### Loads and wires

| Item | From | To | Ohms | When | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- |
| Battery, 12.6 V (14.1 V while charging) | battery + | battery − | 0.012 | always | U | — |
| Battery cable | battery + | relay battery stud | 0.0006 | always | U | — |
| Ground cable | battery − | block | 0.002 | always | U | — |
| Engine strap | block | body | 0.002 | always | U | — |
| Relay coil | relay S | body | 4 | always | U | — |
| Relay main contact | battery stud | starter stud | 0.0006 | relay S above 6 V | U | — |
| Relay I contact | battery stud | relay I | 0.01 | relay S above 6 V | U | — |
| Starter cable | starter stud | starter | 0.001 | always | U | — |
| Starter, cranking | starter | block | 0.06 | always | U | — |
| Main feed 37 | relay battery stud | dash splice | 0.01 | always | U | — |
| Wire 21 | dash splice | switch B | 0.02 | always | U | — |
| Ignition switch contacts | B | A, C or S | 0.01 | A: ACC, RUN. C: RUN, START. S: START | A | S8505 |
| Start wire 32 | switch S | relay S | 0.08 | always | U | — |
| Tachometer | C6 in | C6 out | 0.05 | always | U | — |
| Pink wire 16A | C6 out | C4 coil cavity | 1.35 | always | B | S8512 |
| Bypass 262 | relay I | C4 coil cavity | 0.05 | always | U | — |
| Coil primary | coil + | coil − | 1.47 | always | B | S8512 |
| Points | distributor | block | 0.03 | closed; open at each of 8 firings every two turns, closed about 60% of the time | U | — |
| Alternator, 14.6 V source | alternator BAT | block | 0.02 | running with field current | U | — |
| Alternator output wire 38 | alternator BAT | relay battery stud | 0.01 | always | U | — |
| Stator tap, 7.3 V source | alternator STA | block | 0.5 | running with field current | U | — |
| Field winding | alternator FLD | block | 4 | always | B | S8512 |
| Field relay coil | regulator S | body | 60 | always | U | — |
| Field relay contact | regulator A | regulator I | 0.05 | regulator S above 3 V | U | — |
| Voltage limiter | regulator I | regulator F | 0.05 stopped, 4 running | always | U | — |
| ALT lamp and its 15 ohm wire | C5-6 | C5-7 | 45 and 15 in parallel | always | C | S8516 |
| OIL lamp | C5-8 | C5-11 | 45 | always | U | — |
| Oil switch | oil wire | block | 0.1 | engine stopped | U | — |
| BRAKE lamp | C5-8 | C5-12 | 45 | always; grounded in START | U | — |
| Gauge feed wire 30 | accessory feed | C5-13 | 12.1 | always | B | S8502 |
| Fuel gauge, temperature gauge | limiter, 5 V average | C5-15, C5-16 | 13 each | key on | U | — |
| Fuel sender | C5-15 | body | 10 full, 30 half, 73 empty | always | B | S8502 S8503 |
| Temperature sender | C5-16 | block | 73 cold, 15 warm | always | B | S8502 S8503 |
| A/C breaker and its wires | C14 | blower switch | 0.05 | always | U | — |
| Blower resistor and its wires | blower switch | blower motor | 0.12 high, 0.75 medium, 1.8 low | by switch | U | — |
| Blower motor | blower motor | body | 1.1 | always | U | — |
| Clutch feed | blower switch | clutch | 0.15 | blower on, A/C position, de-icing switch warm | U | — |
| A/C clutch coil | clutch | block | 3.9 | always | U | — |
| Headlamp: outer low, outer high, inner high | lamp | front ground | 4.3, 3.0, 4.3 | by switch | U | — |
| Stop and turn filament, tail filament | lamp | rear ground | 6, 21 | by switch | U | — |
| Horn, each | horn | front ground | 2.5 | horn relay closed | U | — |
| Speed control regulator | C21 | body | 30 | always | U | — |
| Any other wire | — | — | 0.03 | always | U | — |

#### Wires a meter would probe

| Test point | Where to touch it | Wire there | Circuit |
| --- | --- | --- | --- |
| `bat+`, `bat-` | Battery posts | Cables | All |
| `block`, `body` | Engine, firewall | Strap | All |
| `relay_b`, `relay_m` | Starter relay, the two large studs | Cables; 37, 38 and 152 on the battery stud | Starting, charging |
| `relay_s` | Starter relay, small S terminal | R/DB 32 | Starting |
| `relay_i` | Starter relay, small I terminal | BR 262 | Starting, ignition |
| `starter` | Starter stud | Starter cable | Starting |
| `c11` | Plug C11 under the dash | R/DB 32 | Starting |
| `key_b`, `key_a`, `key_c`, `key_s` | Back of plug C7 | Y 21, BK/DG 297, R/DG 16, R/DB 32 | Ignition, starting, accessories |
| `tach_in`, `tach_out` | Plug C6 | R/DG 16, PK 16A | Ignition |
| `c4_16` | Plug C4 at the firewall | R/DG 16 | Ignition |
| `coil+`, `coil-` | Coil terminals | R/DG 16, BK | Ignition |
| `alt_b` | Alternator BAT stud | BK 38 | Charging |
| `alt_f`, `alt_s` | Alternator FLD and STA | O 35, W/BK 4 | Charging |
| `reg_i`, `reg_a`, `reg_s`, `reg_f` | Back of plug C3 | DG/R 904, Y 152, W/BK 4, O 35 | Charging |
| `c5_6`, `c5_7` | Cluster plug, cavities 6 and 7 | BK/DG 30, Y/BK 643 | Charging |
| `c5_4`, `c5_13` | Cluster plug, cavities 4 and 13 | BK 57, P 30 | Gauges |
| `fuel`, `fuel_sender` | Cluster plug cavity 15; tank sender | Y/W 29 | Gauges |
| `temp`, `oil` | Plug C4 | R/W 39, W/R 31 | Gauges |
| `acc_plug` | Yellow plug C14 | BK/DG 297B | A/C, speed control |
| `blower_sw` | Blower switch feed | Y 257 | A/C |
| `blower` | Blower motor lead | Y 913 | A/C |
| `mode_in`, `mode_out` | A/C mode switch tabs | DG 348, DG 348A | A/C |
| `c18`, `clutch` | Bullet C18; compressor clutch | DG 348B, DG 348 | A/C |
| `light_b`, `light_h` | Headlight switch | BK/O 25, R/Y 15 | Lights |
| `low`, `high` | Dimmer switch | R/BK 13, DG/BK 12 | Lights |
| `stop_in`, `stop_out` | Brake light switch | DG/R 10, LG 511 | Lights, speed control |
| `horn_ctl` | Horn relay coil | DB/Y 482 | Horn |
| `speed_feed`, `speed_run`, `speed_cut` | Dash switch in and out; brake release relay | Not found, not found, DB/W 592 | Speed control |

#### Normal readings

Volts, black lead on battery negative, healthy battery at 12.6 V. Figures rated U come from the loads above, not from a book.

| Test point | Key OFF | RUN, engine stopped | START, cranking | Engine running | Conf | Src |
| --- | --- | --- | --- | --- | --- | --- |
| `bat+` | 12.6 | 12.5 | 10.5, never under 9.6 | 14.2; 14.1–14.9 at 75 °F | B | S8512 |
| `relay_b` | 12.6 | 12.5 | 10.4 | 14.2 | U | — |
| `relay_m`, `starter` | 0 | 0 | 10.3, 10.2 | 0 | U | — |
| `relay_s` | 0 | 0 | 10.1 | 0 | U | — |
| `relay_i` | 0 | 6.5 (fed back from the coil circuit) | 10.4 | 7 to 10 | U | — |
| `key_b` | 12.6 | 12.4 | 10.4 | 14.0 | U | — |
| `key_a` | 0 (12.5 in ACC) | 12.4 | 0 | 14.0 | U | — |
| `key_c`, `tach_in` | 0 | 12.3 | 10.3 | 14.0 | U | — |
| `tach_out` | 0 | 12.0 | 10.3 | 13.8 | U | — |
| `c4_16` | 0 | 6.5 points closed; 12.5 open | 10.1 | 7 to 10 | U | — |
| `coil+` | 0 | 6.3 points closed (5 to 7 is good); 12.5 open | 9.9 | 8 to 10 on a slow meter | U | — |
| `coil-` | 0 | 0.1 to 0.3 points closed; 12.5 open | 0.1 to 0.7 closed | 5 to 7 on a slow meter | U | — |
| `alt_b` | 12.6 | 12.5 | 10.4 | 14.3 | U | — |
| `alt_s`, `reg_s` | 0 | 0 | 0 | 7.2; 6 or more | B | S8512 |
| `alt_f`, `reg_f` | 0 | 3.2 (3.2 in ACC too) | 0 | 3 to 12, falling as the battery fills | U | — |
| `reg_i`, `c5_7` | 0 | 3.3 | 0 | 14.0 | U | — |
| `reg_a` | 12.6 | 12.5 | 10.4 | 14.2 | U | — |
| `c5_6` | 0 | 12.3 | 0 | 14.0 | U | — |
| `c5_13` | 0 | 6 to 12, swinging | 0 | 7 to 13, swinging | U | — |
| `fuel` | 0 | 2.2 full, 3.5 half, 4.2 empty, swinging | 0 | the same | U | — |
| `temp` | 0 | 4.2 cold, 2.7 warm, swinging | 0 | the same | U | — |
| `oil` | 0 | 0 (lamp lit) | 0 | 14.0 (lamp out) | U | — |
| `acc_plug`, A/C off | 0 | 12.4 | 0 | 14.0 | U | — |
| `blower_sw`: low, medium, high | 0 | 11.5, 11.2, 10.9 | 0 | 13.1, 12.8, 12.4 | U | — |
| `blower`: low, medium, high | 0 | 4.5, 6.8, 9.8 | 0 | 5.0, 7.6, 11.2 | U | — |
| `mode_in`, `c18`, `clutch`, A/C on | 0 | 11 | 0 | 12 to 12.6 | U | — |
| `light_b`, `stop_in` | 12.6 | 12.5 | 10.4 | 14.0 | U | — |
| `stop_out`, pedal down | 12.4 | 12.3 | 10.3 | 13.8 | U | — |
| `horn_ctl` (0 with the rim squeezed) | 12.6 | 12.5 | 10.4 | 14.0 | U | — |
| `speed_run`, switch on | 0 | 12.4 | 0 | 14.0 | U | — |

Ohms, key OFF, with the thing being measured unplugged at one end:

| What | Good | Conf | Src |
| --- | --- | --- | --- |
| Coil, + to − | 1.40–1.54 | B | S8512 |
| Coil, + to the center tower | 7,600–8,800 | B | S8512 |
| Pink wire, `tach_out` to `c4_16` | 1.30–1.40 | B | S8512 |
| Tachometer, terminal to terminal | Near 0 | B | S8501 S8510 |
| Points closed, `coil-` to `block` | Under 0.2 | U | — |
| Alternator field, `alt_f` to its ground | About 4 | B | S8512 |
| Relay coil, `relay_s` to the relay's bracket | About 4 | U | — |
| A/C clutch, `clutch` to the compressor | 3 to 4.5 | U | — |
| Fuel sender, sender stud to ground | 10 full, 73 empty | B | S8502 S8503 |
| Temperature sender, stud to block | 73 cold, 10 hot | B | S8502 S8503 |
| Oil wire, plug C4 to the switch | 0 | C | S8510 |
| Any ground, to `bat-` | Under 0.5 | U | — |

### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `elec.battery` | `elec.battery_clamp elec.harness.start_cable_ground elec.harness.start_cable_battery` | — | Clamped in the tray; ground cable off first | U | — |
| `elec.battery_tray` | `elec.battery` | — | Under the battery | U | — |
| `elec.starter_relay` | `elec.harness.start_cable_ground elec.harness.start_cable_battery elec.harness.start_cable_starter elec.harness.start_w32_relay elec.harness.ign_w262_relay elec.harness.pwr_w37_main elec.harness.chg_w38 elec.harness.chg_w152` | — | The battery stud is always live, and six wires are on the studs | U | — |
| `elec.regulator` | `elec.harness.start_cable_ground elec.c3 elec.regulator_shield` | — | The plug, with a live wire in it, hangs from the regulator | U | — |
| `elec.harness.loom_gauge_feed` | `elec.c4` | — | Unplugs at the firewall | B | S8511 |
| `elec.gauge_limiter` | `cabin.dash.cluster` | — | Behind the cluster, which has to come out | U | — |

Other sections should list these for their own parts: plug C4 and the A/C bullet C19 come apart before the engine comes out; plug C2 before the alternator; plugs C5 and C6 before the gauge cluster; plugs C24 to C27 before the headlamps.

### Supplies

| Supply ID | When | Kind | Item | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `elec_meter` | `elec.regulator elec.starter_relay elec.battery` | tool | Volt-ohm meter and a 14 gauge jumper wire | B | S8512 |
| `elec_cleaner` | `elec.battery elec.c1` | fluid | Electrical contact cleaner; baking soda and water for the battery posts | U | — |
| `elec_tach_jumper` | `elec.c6` | tool | Two-wire jumper to run the engine with the tachometer unplugged | B | S8501 |

### Procedures

**Find which way the points sit, before any ignition test.** Turn the engine until `coil-` reads under 0.3 V with the key in RUN: the points are closed. Do not leave the key in RUN with the points closed for long; the coil and the pink wire heat up.

**Ignition feed.**

1. Key RUN, points closed. `coil+` to `bat-`: 5 to 7 V is good.
2. 12 V or more: the pink wire has been bypassed, or the points are open. The points will burn.
3. 0 V: go back along the feed. `c4_16`, then `tach_out`, `tach_in`, `key_c`. The fault is between the last dead point and the first live one.
4. `coil-` to `block`: under 0.3 V. More means dirty points or a bad ground.
5. Crank. `coil+` should rise to within about 1 V of battery voltage. If it stays near 5 V the bypass is dead: check `relay_i`.

**Coil polarity.** Hold a pencil point in the gap between a plug wire and ground with the engine running. The flare should be on the plug side. If it is on the wire side, swap the two small coil wires (S8512).

**Starting.**

1. `bat+` to `bat-` while cranking: 9.6 V or more.
2. Measure the drop across each joint while cranking: battery post to cable, cable to stud, stud to stud across the relay, stud to starter, block to `bat-`. Each 0.1 V or less (S8512).
3. Relay silent: `relay_s` in START. Voltage there and no click: bad relay or a bad ground at its two screws. No voltage: check C11, then `key_s`.
4. No more than 30 seconds of cranking at a time.

**Charging.**

1. Battery charged, belt tight. Engine at fast idle, everything off: `bat+` 14.1 to 14.9 V at 75 °F.
2. Low: key RUN, engine stopped. The ALT lamp should be lit and `reg_i` about 3 V. If not, the lamp circuit is open: bulb, cluster plug, C1, wire 904.
3. Running, `reg_s`: 6 V or more. None: stator wire 4, or the alternator.
4. `reg_a`: battery voltage. None: wire 152.
5. Unplug C3. Jumper A to F in the plug for a few seconds at fast idle, with the headlights on; watch that voltage does not pass 15. Output comes up: the regulator is bad. No change: the alternator or the field wire.
6. High: check the ground between alternator and regulator case (wire 26) first, then the regulator.
7. Drops at 20 A: `alt_b` to `bat+` 0.3 V or less; alternator frame to `bat-` under 0.1 V (S8512).

**Regulator or relay replacement.** Battery ground cable off. Unplug or unbolt the wires, noting the relay's S and I wires: crossing them leaves the starter silent. Two screws hold the relay and, by the hardware kits, three the regulator. Clean the paint under the screws. Ground cable back on last.

**Never** unhook the battery with the engine running, short the field wire to ground, or let the battery feed wire touch metal: it has no fuse.

**Gauges.** Both wrong the same way: the limiter or the cluster's ground. One wrong: its wire or sender. Unplug the sender wire: the gauge should drop to empty or cold. Touch the wire to ground for a moment: it should climb to full or hot. If it does, the sender is bad.

**A/C clutch.** Engine running, A/C position, blower on. Follow the voltage along: `blower_sw`, `mode_in`, `mode_out`, `c18`, `clutch`. The first dead point is after the fault. All live and no pull-in: the clutch coil or its ground. No drawing read shows a refrigerant pressure switch, so a low charge does not stop the clutch.

**Speed control.** Dash switch on, key RUN: `speed_run` live. Pedal up, `stop_out` 0 V; pedal down, 12 V, and the relay clicks. Then check the red vacuum hose at the regulator for engine vacuum, and the bellows for leaks.

### Common faults

| What the driver sees | Usual cause | How it is tested | How it is fixed | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| Fires while cranking, dies when the key springs back to RUN | Pink resistance wire open, or the tachometer open | Key RUN, points closed: `coil+` 0 V, but 9 to 10 V in START. Live at `tach_in`: bridge the tachometer; if `coil+` comes alive, it is the tachometer. | New pink wire, or repair the tachometer. Never plain wire in place of the pink. | B | S8512 S8510 |
| No spark after dash work | Tachometer plug C6 left off | `tach_in` 12 V, `tach_out` 0 V, with 0 V at the coil | Plug it in, or jumper its two wires | B | S8501 S8510 |
| Hard to start, catches just as the key is let go | Brown bypass wire dead: relay I contact or wire 262 | Cranking: `coil+` about 5 V instead of 10; `relay_i` 0 V or 10 V tells relay from wire | New relay, or mend the brown wire | U | — |
| Points burn every few hundred miles, coil runs hot | Pink wire bypassed | Key RUN, points closed: `coil+` 11 V or more | Put 1.35 ohm back in the feed | B | S8512 |
| Nothing at all at START, lights bright | Relay, its ground, or plug C11 | `relay_s` 10 V in START and no click: relay. 0 V: `c11`, then `key_s` | New relay; clean its screws; reseat C11 | B | S8512 S8504 |
| Relay clicks, starter does not turn | Relay's main contact burned, or bad cable | Cranking: `relay_m` 0 V with `relay_b` 12 V is the relay; 10 V at `starter` is the starter | Replace what fails | B | S8512 |
| Cranks slowly | Corroded cable or ground | Cranking drop over 0.1 V across a joint, or `block` to `bat-` over 0.2 V | Clean or replace the cable | B | S8512 |
| ALT lamp stays on, battery runs down | Stator wire, worn brushes, or the regulator's field relay | Running: `reg_s` under 6 V is the alternator or wire 4. 7 V with `reg_i` still at 3 V is the regulator. | Alternator, wire or regulator | B | S8512 |
| ALT lamp never lights, no charge until the engine is revved | Burned-out lamp or open lamp circuit | Key RUN: `reg_i` 0 V; `c5_7` 12 V means the break is between the cluster and the regulator, 0 V the lamp or its feed | Bulb, cluster plug, C1, or wire 904 | B | S8512 S8516 |
| Overcharges, bulbs burn out, battery boils | Regulator ground open, or the limiter stuck | Running: `bat+` over 15 V; regulator case to `bat-` over 0.1 V points to wire 26 | Mend the ground; new regulator | B | S8512 |
| Battery dead overnight | Field relay stuck closed | Key OFF: `alt_f` 12 V (should be 0). It draws 3 A. | New regulator | B | S8512 |
| Fuel and temperature gauges both read high, or both dead | Instrument voltage limiter, or the cluster's ground | `c5_13` live; both signal wires steady and high, not pulsing, is a stuck limiter; 0 V is a dead one | New limiter; clean the cluster ground | B | S8520 |
| One gauge reads empty or cold all the time | Sender, its wire, or its ground | Sender wire to ground: gauge climbs, so the sender is bad. Sender should read 10 to 73 ohm. | New sender or mend the wire | B | S8502 S8503 |
| Dash lights dim or odd, turn lamps glow together | Cluster ground or cracked printed circuit | `c5_4` to `body`: over 0.1 V with the lights on | Clean the ground; new printed circuit | C | S8520 |
| OIL lamp never lights | A gauge car's engine harness, with a 5 ohm wire, or a burned bulb | Oil wire end to end: should be 0 ohm. Ground it: the lamp should light. | Right harness, or a bypass wire | C | S8510 |
| Headlights go off and on by themselves | Headlight switch's breaker tripping: worn switch or extra lamp load | `light_b` steady 12 V while `light_h` cuts in and out | New switch; add relays for stronger lamps | C | S8518 |
| Dash dead now and then, smell at the firewall | Burned main feed terminal in C1 | With headlights and blower on: `relay_b` to `key_b` over 0.5 V | Clean or replace the terminal | U | — |
| Brake lights work, rear turn signals do not (or the reverse) | Turn signal switch contacts | `stop_out` 12 V, pedal down; at C10 the rear wires O/DB and DG/O dead | New turn signal switch | B | S8501 S8504 |
| Turn signals stay on without flashing, hood indicators dark | Bulb, hood lead bullet, or flasher | Volts at the lamp socket; swap the flasher | Bulb, lead or flasher | U | — |
| Horn dead, or blows by itself | Rim switch broken or stuck closed | `horn_ctl`: grounding it blows the horns, so the relay is good and the rim or column contact is bad. 0 V all the time: the rim is stuck closed. | New rim switch insert | B | S8501 S8504 |
| A/C blows but does not cool, clutch does not pull in | Mode switch, de-icing switch, or a bullet plug | Volts along `mode_in`, `mode_out`, `c18`, `clutch` | Replace what stops the voltage | B | S8506 |
| A/C blower works on high only | Blower resistor burned | Volts at the red and blue wires, none at `blower` | New resistor | B | S8506 |
| A/C blower dead on every speed | A/C breaker, or the yellow plug | `acc_plug` 12 V, `blower_sw` 0 V | New breaker; reseat the plug | B | S8506 |
| Speed control will not take hold | No power, brake relay stuck, or no vacuum | `speed_run` 12 V; `stop_out` 0 V with the pedal up; vacuum at the regulator | Brake light switch, relay, hose or bellows | C | S8514 S8515 |

### Check on the car

- Whether the speed control was ever fitted with a 4-speed, and the color of every speed control wire. None of the colors comes from a Ford 1969 drawing.
- The cavity positions in the firewall plug, the fuse sizes and what each feeds.
- Where the horn relay sits and what feeds it.
- Whether the oil wire in the engine harness is black or white with red, and that it reads 0 ohm.
- Whether the alternator's ground wire ends at the alternator (built after about 20 January 1969) or at the block.
- The alternator's output and the battery's rating: 42 and 55 A alternators were both used in 1969, and no source read says which the 351W with air conditioning had.
- Counts for the fasteners marked TBD.
- Ford's own 1969 Mustang wiring book was not readable here, only pieces quoted in search results. It would raise most B and C colors to A.

### Sources

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S8501 | 1969 Mustang circuit diagram, a trade diagram redrawn in color (no circuit numbers; its author notes that some colors were missing) | Trade diagram | 1969 | https://clanmcmuffin.com/69%20Mustang%20Wiring%20Diagram%20(Colorized).pdf |
| S8502 | Newrad Solutions, dash harness instructions, with Ford's 18-cavity cluster plug by circuit number | Parts maker's instructions | 1969–70 | https://static1.squarespace.com/static/63fe2b97f6a6db2030915656/t/65d0ef6be72f8b0e75dc11ca/1708191602017/69-70+Mustang+Install+Instructions.pdf |
| S8503 | New Vintage USA, 18-pin plug booklet | Parts maker's instructions | 1969–70 | https://www.newvintageusa.com/videos/PLUG-INST/NVU-18-PIN-PLUG-INSTRUCTIONS.pdf |
| S8504 | Painless Performance 20122, Mustang harness manual | Parts maker's instructions | 1969–70 | https://painlessperformance.com/wp-content/uploads/2024/06/20122.pdf |
| S8505 | 1969 Ford truck wiring diagrams, publisher's sample: Bronco alternator, instrument panel and ignition pages | Ford wiring book, reprinted | 1969 | https://www.forelpublishing.com/demo/Demo21690.pdf |
| S8506 | 1968 Mustang wiring and vacuum diagrams (Ford form 7760-68), publisher's sample | Ford wiring book, reprinted | 1968 | https://www.forelpublishing.com/demo/Demo10018.pdf |
| S8507 | 1967 Mustang wiring and vacuum diagrams (Ford form 7760-67), publisher's sample | Ford wiring book, reprinted | 1967 | https://www.forelpublishing.com/demo/demo10017.pdf |
| S8508 | 1969 and 1970 Mustang wiring diagrams (Ford forms 7760-69 and 7795P-70), publisher's samples; read only as search results | Ford wiring book, reprinted | 1969–70 | https://www.forelpublishing.com/demo/demo10019.pdf |
| S8509 | Bob's Garage Library, Mustang wiring color codes | Specialist site | 1964–73 | https://bzerob.com/library/mustang/mustang-wiring-color-codes-1.html |
| S8510 | boss302.com, fitting a tachometer cluster | Specialist site | 1969–70 | https://www.boss302.com/tach.php |
| S8511 | Dead Nuts On, 1969 alternator harness for the tachometer dash; alternator, regulator and gauge feed pages | Reproduction parts maker | 1969 | https://www.deadnutson.com/1969-alternator-wire-harness-tach-dash/ |
| S8512 | Motor's Auto Repair Manual, 32nd edition | Aftermarket manual | 1963–69 | https://archive.org/stream/motorsautorepairmanual32ndedition1963through1969ocr1181pages/Motor's%20Auto%20Repair%20Manual%20-%2032nd%20Edition%20-%201963%20through%201969%20-%20OCR%20-%201181%20pages_djvu.txt |
| S8513 | carfusebox.com, 1969 Mustang fuse chart | Website | 1969 | https://www.carfusebox.com/ford-mustang-1969-instrument-fuse-boxblock-circuit-breaker-diagram/ |
| S8514 | Concours Mustang forum, 1969 speed control wiring | Forum | 1969 | https://www.concoursmustang.com/forum/index.php?topic=30744.0 |
| S8515 | Classic Cougar Community, 1969 speed control installation, and two more threads on its parts | Forum | 1969 | https://forum.classiccougarcommunity.com/t/1969-speed-control-factory-installation-photos/15240 |
| S8516 | Vintage Mustang forum threads on charging without an ammeter and on the gauge feed harness; read only as search results | Forum | 1967–70 | https://www.vintage-mustang.com/threads/as-is-charging-system-wiring-diagram-for-1969-mustang-with-tachometer-no-ammeter.1183390/ |
| S8517 | CJ Pony Parts listings: AMK underhood hardware kits, battery tray and hold-down kits (piece counts read in search results) | Retailer | 1965–70 | https://www.cjponyparts.com/amk-products-underhood-detailing-kit-1969/p/UHDK5/ |
| S8518 | Fuse charts covering 1969–70: autogenius.info, mustangspecs.com, aboutthecars.com | Websites | 1964–73 | https://www.autogenius.info/ford-mustang-1969-1970-fuse-box-diagram/ |
| S8520 | mustangforums.com, fuse box layout, 1969 Mach 1 | Forum | 1969 | https://mustangforums.com/forum/classic-mustangs-tech/315894-fuse-box-layout.html |
