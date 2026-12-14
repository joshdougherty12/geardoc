## Engine accessories, cooling and air conditioning

The front of the engine and everything it feeds: water pump, clutch fan, thermostat, starter, alternator, power steering pump, two-cylinder compressor and its magnetic clutch, three V-belts, the 24-inch radiator, heater plumbing, and the SelectAire refrigerant circuit from the condenser to the case under the dash.

Four things that may surprise:

- **Three belts, one job each.** The alternator belt and the power steering belt both turn the water pump. The air conditioning belt turns only the compressor and runs over an idler. Every pulley sits inside its belt's loop, so all of them turn the same way as the crankshaft: clockwise from the front.
- **The water pump inlet and both radiator necks are on the right (passenger) side.** Windsor pumps moved the inlet to the left in 1970.
- **The compressor is fixed.** The idler pulley sets its belt; the alternator and power steering pump swing to set theirs.
- **The compressor and the power steering pump share the left side.** The compressor stands high, in front of the left cylinder head, with the pump below it. No 1969 source read says so outright: Ford's 1980 manual for this engine bolts the pump's bracket to the left head and ties its mount to the compressor (S3014).

### Where the sources disagree with the brief

| Subject | The brief | The sources | Used here |
| --- | --- | --- | --- |
| Compressor make | York or Tecumseh | Ford used both (S3012 S3013 S3015). Only York's dimensions were found (S3016) | A York |
| Compressor insides | A unit with no internal parts, yet pistons that the clutch engages | — | The outside is a unit. Crankshaft, rods and pistons are drawn for the live view and come off only with the compressor |
| Vents | Under-dash A/C vents | Factory parts for this car are an integral system: one case behind the dash holds the evaporator, and its heater valve is listed "with integral A/C" (S3027 S3030) | The factory case |
| Thermostat housing | Blocks the intake manifold | It bolts to the manifold and lifts off with it (S3014) | Left to the manifold's own rows |

### Specifications

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.acc.belt_ac.size` | A/C belt, Ford C4ZE-8620-B | 1/2 × 54-1/2 in | B | S3001 |
| `eng.acc.belt_ps.size` | Power steering belt with A/C, Ford C9OE-8620-C | 15/32 × 48-3/4 in | B | S3002 |
| `eng.acc.belt_alternator.size` | Alternator belt, 351W with A/C: 1970's, Ford C4AE-8620-B. The 1969 belt was not found | 15/32 × 40-1/8 in | C | S3003 |
| `eng.acc.belt.tension_new` | Belt tension, new belt (1966) | 110–140 lb | B | S3012 |
| `eng.acc.belt.tension_used` | Belt tension, belt run more than 10 minutes (1966) | 80–110 lb | B | S3012 |
| `eng.acc.crank_pulley.diameter` | Crankshaft pulley, three grooves, outside diameter | 6.125 in | B | S3004 |
| `eng.acc.ps_pulley.diameter` | Power steering pulley, one groove, outside diameter | 5.25 in | B | S3005 |
| `eng.acc.clutch_pulley.diameter` | Compressor clutch pulley, outside diameter | 6.25 in | B | S3006 |
| `eng.acc.compressor.bore` | York compressor bore, all sizes | 1.875 in | A | S3016 |
| `eng.acc.compressor.stroke_209` | York 209 stroke, 8.69 cu in | 1.573 in | A | S3016 |
| `eng.acc.compressor.stroke_210` | York 210 stroke, 10.3 cu in | 1.866 in | A | S3016 |
| `eng.acc.compressor.oil` | Compressor oil held, York (Tecumseh 11 oz) | 10 oz | B | S3015 S3012 |
| `eng.acc.compressor.oil_min` | Least oil the compressor may run with, York | 6 oz | A | S3016 |
| `ac.charge` | Refrigerant charge, R-12 | 1.75 lb | C | S3031 |
| `ac.pressure_low` | Low-side pressure, 1500 rpm, full cooling | 10–20 psi | B | S3013 |
| `ac.pressure_high` | High-side pressure, 1500 rpm, full cooling | 180–225 psi | B | S3013 |
| `ac.pressure_limit` | Highest high-side pressure while charging | 240 psi | B | S3012 |
| `eng.cool.fan_clutch.height` | Fan clutch height, Ford C8OZ-8A616-B | 3.296 in | B | S3007 |
| `eng.cool.fan_clutch.offset` | Fan mounting face ahead of the pump's hub | 1.75 in | B | S3007 |
| `eng.cool.fan_clutch.pattern` | Fan bolt pattern on the clutch | 3 in | B | S3007 |
| `eng.cool.water_pump.height` | Water pump, timing cover face to hub face | 5.437 in | B | S3011 |
| `eng.cool.water_pump.pilot` | Water pump hub pilot | 0.625 in | B | S3011 |
| `eng.cool.bypass_hose.bore` | Bypass hose inside diameter, early cars (both ends; after November 1968, 3/4 in at one end) | 0.625 in | B | S3023 |
| `cooling.radiator.core_width` | Radiator core width, "24-inch" | 24.25 in | B | S3024 |
| `cooling.radiator.core_height` | Radiator core height | 16 in | B | S3024 |
| `cooling.radiator.core_thickness` | Radiator core thickness, three rows | 2 in | B | S3024 |
| `cooling.radiator.inlet` | Radiator inlet, right side | 1.5 in | B | S3024 |
| `cooling.radiator.outlet` | Radiator outlet, right side | 1.75 in | B | S3024 |
| `cooling.cap.pressure` | Radiator cap (a replacement listed for the car) | 13 psi | B | S3036 |
| `cooling.mix` | Coolant, antifreeze to water | 50–50 | B | S3012 |
| `ac.discharge_hose.length` | Discharge hose length | 20 in | B | S3029 |

### Layout the model is built on

**Which side.**

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.cool.layout.side_inlet` | Water pump inlet | Right | B | S3011 S3032 |
| `eng.acc.layout.side_alternator` | Alternator | Right | B | S3019 |
| `eng.acc.layout.side_ps` | Power steering pump | Left | B | S3014 |
| `eng.acc.layout.side_compressor` | Compressor | Left | C | S3014 |
| `eng.acc.layout.side_starter` | Starter | Right | U | — |
| `cooling.layout.side_necks` | Radiator inlet and outlet | Right | B | S3024 |
| `ac.layout.side_drier` | Receiver-drier | Left | U | — |

**Two frames.** Rows starting `eng.` use the engine's: the crankshaft center at the rear face of the block, front toward −Y. Rows starting `cooling.` or `ac.` use the car's. Both have +X to the car's left. Positions read X, Y, Z in inches.

**What fixes the front-to-rear places.** The block's front face is at Y −20.70 (`10-engine.md`). Ford gives the engine as 27.5 in long with the short water pump, which is the right-hand-inlet kind this car has; that is read here as the rear face of the block to the pump's hub. Everything on the belt drive follows from the hub.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `eng.cool.layout.pump_face` | Water pump mounting face on the timing cover, Y | -22.06 in | C | S1001 S3011 |
| `eng.cool.layout.hub_face` | Water pump hub face, Y | -27.5 in | C | S1001 |
| `eng.cool.layout.pump_shaft` | Water pump shaft, X, Z | 0, 6.5 in | U | — |
| `eng.cool.layout.hub_diameter` | Water pump hub, diameter | 3.0 in | U | — |
| `eng.cool.layout.hub_circle` | Water pump hub bolt circle | 2.25 in | U | — |
| `eng.cool.layout.pump_bolts` | Water pump bolts, X, Z each: 1 to 7. Lengths in that order 1-3/4, 1-3/4, 4, 5, 4, 4, 2-3/4 in. Only 3 to 6 reach the block, to Y -19.93 | -3.75, 4.95; -3.75, 7.25; 3.75, 7.5; 4.1, 6.35; -2.75, 8.6; 3.0, 8.5; -0.6, 8.9 in | U | — |
| `eng.cool.layout.pump_inlet` | Pump inlet neck, outer end, X, Y, Z | -4.2, -24.05, 4.8 in | U | — |
| `eng.cool.layout.pump_heater_nipple` | Pump heater nipple, outer end, X, Y, Z | -3.7, -23.3, 7.7 in | U | — |
| `eng.cool.layout.bypass_pump` | Bypass hose at the pump, X, Y, Z | -1.9, -22.9, 9.3 in | U | — |
| `eng.cool.layout.bypass_intake` | Bypass hose at the intake manifold, X, Y, Z. The nipple points straight forward | -2.2, -21.0, 10.4 in | U | — |
| `eng.cool.layout.thermostat_tilt` | Thermostat housing's pad on the manifold (`eng.intake.layout.water_outlet`), turned up from straight forward | 45 deg | U | — |
| `eng.cool.layout.outlet_neck` | Thermostat housing hose end, X, Y, Z | -2.9, -23.2, 14.2 in | U | — |
| `eng.cool.layout.outlet_bolts` | Thermostat housing bolt spacing | 3.2 in | U | — |
| `eng.cool.layout.thermostat_diameter` | Thermostat flange, diameter | 2.0 in | U | — |
| `eng.cool.layout.heater_fitting` | Heater fitting hose end on the intake, X, Y, Z | -2.5, -17.5, 13.0 in | U | — |
| `eng.cool.layout.fan_diameter` | Fan, seven blades, diameter (a 17.25 in clutch fan is listed for other 1969 engines) | 17.25 in | U | — |
| `eng.cool.layout.fan_blades` | Fan blades, width front to rear | 2.2 in | U | — |
| `eng.cool.layout.clutch_diameter` | Fan clutch body, diameter | 6.5 in | U | — |
| `eng.acc.layout.line_alternator` | Rear belt line (alternator), Y | -25.75 in | U | — |
| `eng.acc.layout.line_ps` | Middle belt line (power steering), Y | -26.45 in | U | — |
| `eng.acc.layout.line_ac` | Front belt line (A/C), Y | -27.15 in | U | — |
| `eng.acc.layout.groove_angle` | Pulley grooves, included angle | 36 deg | U | — |
| `eng.acc.layout.crank_center` | Crankshaft pulley center, X, Z | 0, 0 in | U | — |
| `eng.acc.layout.alternator_center` | Alternator shaft, X, Z | -8.3, 5.2 in | U | — |
| `eng.acc.layout.water_pump_pulley` | Water pump pulley, two grooves, diameter | 6.1 in | U | — |
| `eng.acc.layout.alternator_pulley` | Alternator pulley, one groove, diameter | 2.8 in | U | — |
| `eng.acc.layout.alternator_case` | Alternator case: diameter, length | 5.5, 3.8 in | U | — |
| `eng.acc.layout.alternator_pivot` | Alternator pivot bolt, X, Z | -8.6, 8.4 in | U | — |
| `eng.acc.layout.alternator_arm` | Adjusting arm, from the pump at X, Z to the alternator at X, Z | -2.9, 4.0; -7.6, 2.4 in | U | — |
| `eng.acc.layout.ps_center` | Power steering pump shaft, X, Z | 11.6, 3.8 in | U | — |
| `eng.acc.layout.ps_body` | Power steering pump and reservoir: diameter, length behind the pulley | 5.5, 5.0 in | U | — |
| `eng.acc.layout.compressor_center` | Compressor shaft, X, Z | 9.6, 10.0 in | U | — |
| `eng.acc.layout.compressor_mid` | Compressor, middle of its mounting holes, Y | -23.25 in | U | — |
| `eng.acc.layout.compressor_height` | Compressor, base to head (to the top of the valves, 9.9) | 8.33 in | A | S3016 |
| `eng.acc.layout.compressor_width` | Compressor, side to side | 5.62 in | A | S3016 |
| `eng.acc.layout.compressor_length` | Compressor, rear face to shaft tip | 6.84 in | A | S3016 |
| `eng.acc.layout.compressor_shaft_tip` | Compressor shaft tip ahead of the middle of the mounting holes | 4.13 in | A | S3016 |
| `eng.acc.layout.compressor_shaft_height` | Compressor shaft above its base | 2.67 in | A | S3016 |
| `eng.acc.layout.compressor_holes` | Mounting holes, front to rear, and side to side under the base | 3.37, 4.50 in | A | S3016 |
| `eng.acc.layout.compressor_side_holes` | Mounting holes in each side, front to rear, and up and down | 3.37, 4.50 in | A | S3016 |
| `eng.acc.layout.compressor_side_low` | Lower side holes below the shaft | 1.55 in | A | S3016 |
| `eng.acc.layout.compressor_ports` | Head ports, each side of the middle | 1.59 in | A | S3016 |
| `eng.acc.layout.coil_holes` | Clutch coil holes on the compressor's front, across, and up and down | 4.562, 3.396 in | A | S3016 |
| `eng.acc.layout.compressor_bores` | Compressor cylinders, front to rear spacing | 2.25 in | U | — |
| `eng.acc.layout.compressor_rod` | Compressor rod length, center to center | 2.75 in | U | — |
| `eng.acc.layout.compressor_throws` | Compressor crank throws, apart | 180 deg | U | — |
| `eng.acc.layout.clutch_length` | Clutch, coil face to front plate | 2.0 in | U | — |
| `eng.acc.layout.clutch_gap` | Clutch air gap, switched off | 0.04 in | U | — |
| `eng.acc.layout.idler_center` | Idler pulley, X, Z | -2.0, 11.25 in | U | — |
| `eng.acc.layout.idler_diameter` | Idler pulley, one groove, diameter | 4.0 in | U | — |
| `eng.acc.layout.idler_travel` | Idler travel in its slot | 1.5 in | U | — |
| `eng.acc.layout.bracket_plate` | Compressor bracket's top plate, underside of the compressor, Z | 7.33 in | U | — |
| `eng.acc.layout.starter_axis` | Starter shaft, X, Z | -6.7, -3.0 in | U | — |
| `eng.acc.layout.starter_body` | Starter: diameter, length ahead of the mounting face | 4.5, 8.5 in | U | — |
| `eng.acc.layout.starter_offset` | Starter, mounting face to ring gear, manual transmission | 0.375 in | B | S3022 |
| `eng.acc.layout.starter_register` | Starter register hole | 4.13 in | B | S3022 |
| `cooling.layout.core_rear` | Radiator core, rear face, Y | -20.4 in | U | — |
| `cooling.layout.core_bottom` | Radiator core, bottom, Z | 12.6 in | U | — |
| `cooling.layout.tank_height` | Radiator top and bottom tanks, height of each | 1.8 in | U | — |
| `cooling.layout.tank_depth` | Radiator tanks, front to rear | 2.5 in | U | — |
| `cooling.layout.inlet` | Radiator inlet, rear of the top tank, hose end, X, Y, Z | -9.0, -18.9, 29.5 in | U | — |
| `cooling.layout.outlet` | Radiator outlet, rear of the bottom tank, hose end, X, Y, Z | -9.5, -18.9, 11.7 in | U | — |
| `cooling.layout.cap` | Radiator cap, X, Y, Z | 5.0, -21.4, 31.0 in | U | — |
| `cooling.layout.drain` | Drain cock, rear of the bottom tank, X, Y, Z | 10.0, -19.9, 11.4 in | U | — |
| `cooling.layout.shroud_opening` | Shroud opening: diameter; center X, Z | 18.6; 0, 23.4 in | U | — |
| `cooling.layout.shroud_depth` | Shroud depth behind the core | 3.0 in | U | — |
| `cooling.layout.heater_tube_upper` | Heater core feed tube through the firewall, X, Y, Z | -9.0, 18.2, 28.5 in | U | — |
| `cooling.layout.heater_tube_lower` | Heater core return tube through the firewall, X, Y, Z | -9.0, 18.2, 26.5 in | U | — |
| `cooling.layout.heater_valve` | Heater control valve, X, Y, Z | -9.0, 15.0, 28.5 in | U | — |
| `cooling.layout.heater_core` | Heater core: width, height, depth | 8.0, 6.5, 2.0 in | U | — |
| `ac.layout.condenser` | Condenser core: width, height, depth | 24.0, 12.8, 1.0 in | U | — |
| `ac.layout.condenser_rear` | Condenser, rear face, Y; bottom, Z | -25.0, 15.9 in | U | — |
| `ac.layout.condenser_inlet` | Condenser inlet tube, left side, X, Y, Z | 12.6, -25.4, 28.0 in | U | — |
| `ac.layout.condenser_outlet` | Condenser outlet tube, left side, X, Y, Z | 12.6, -25.4, 26.4 in | U | — |
| `ac.layout.grommet` | Two-hole grommet in the radiator support, X, Y, Z | 14.0, -24.0, 27.4 in | U | — |
| `ac.layout.drier` | Receiver-drier: diameter, height | 2.75, 8.0 in | U | — |
| `ac.layout.drier_position` | Receiver-drier, bottom center, X, Y, Z | 17.3, -21.5, 21.3 in | U | — |
| `ac.layout.firewall_seal` | Hose seal in the firewall, right side, X, Y, Z | -13.9, 18.2, 29.2 in | U | — |
| `ac.layout.seal_plate` | Hose seal and retainer: width, height | 5.0, 3.0 in | U | — |
| `ac.layout.case_low` | Evaporator case, low corner, X, Y, Z | -21.0, 19.2, 19.0 in | U | — |
| `ac.layout.case_high` | Evaporator case, high corner, X, Y, Z | -4.0, 29.0, 30.0 in | U | — |
| `ac.layout.evaporator` | Evaporator core: width, height, depth | 10.0, 7.0, 3.0 in | U | — |
| `ac.layout.blower_motor` | Blower motor, engine side of the firewall, X, Y, Z | -16.5, 16.5, 25.0 in | U | — |
| `ac.layout.blower_wheel` | Blower wheel: diameter, width | 5.0, 2.5 in | U | — |
| `ac.layout.blower_resistor` | Blower resistor, on the rear of the evaporator case, X, Y, Z | -8.7, 25.0, 24.2 in | U | — |
| `ac.layout.washer` | Reinforcing washer on two firewall studs, diameter | 2.25 in | B | S3030 |
| `ac.layout.vacuum_tank` | Vacuum tank, right rear apron, X, Y, Z | -22.1, 15.4, 27.5 in | U | — |

**The belt drive, seen from the front.** The pulley positions were solved from the belts: with the centers above, the A/C loop measures 54.5 in, the power steering loop 48.7 and the alternator loop 40.2, against published lengths of 54-1/2, 48-3/4 and (1970) 40-1/8. The positions are still estimates, but any other set has to meet those lengths too. The idler gets 97 degrees of belt.

| Belt | Line | Goes around | Adjusted at |
| --- | --- | --- | --- |
| Alternator | Rear | Crankshaft pulley, water pump pulley, alternator | Alternator arm |
| Power steering | Middle | Crankshaft pulley, power steering pump, water pump pulley | Power steering pump |
| A/C | Front | Crankshaft pulley, compressor clutch, idler | Idler |

Which groove each belt uses is an estimate (U). The lengths decide the loops.

**Speeds for the app**, with the crankshaft at 1.00: water pump and fan 1.00, power steering pump 1.17, compressor 0.98, idler 1.53, alternator 2.19. With the A/C clutch off the clutch pulley keeps turning while the plate, compressor crankshaft and pistons stop. A fan clutch slips, so the fan may be shown slower than the pump.

**What to draw.**

- *Crankshaft pulley*: pressed steel, satin black, three grooves, on the front of the damper with three bolts. Draw it here and not with the engine.
- *Water pump*: cast iron, engine blue. A rounded body on the timing cover's front, the inlet neck curving out and down to the right, the heater nipple above it, a short bypass tube on top. The hub is a four-hole flange with a 5/8 in pilot.
- *Water pump pulley*: pressed steel, dished. It clamps between the hub and the clutch with its grooves behind the hub face. Keep the dish ahead of the middle groove under 4.2 in across: the A/C belt passes there.
- *Fan clutch*: finned aluminum drum, flange at the rear on the pump's four bolts, fan on the front face's four screws.
- *Thermostat housing*: a cast elbow on the front of the intake manifold with two ears, its neck leaning forward and to the right. Gasket between, thermostat in the manifold's recess with its spring end down.
- *Alternator*: Autolite, aluminum, slotted ends, its own fan behind the pulley. A cast adapter on the front of the right cylinder head carries the pivot. A slotted steel arm runs from the water pump to the alternator's lower ear.
- *Power steering pump*: black pressed-steel teardrop reservoir with the filler neck and dipstick cap at the top and two ports at the rear. A pressed steel plate with a curved slot holds it at the front, hung from the compressor's bracket.
- *Compressor*: an upright aluminum block with a square base and an eight-sided head, two service valves standing on the head, an oil plug in each side, nameplate on the upper front. Cylinders stand one behind the other along the shaft. Suction is drawn inboard and discharge outboard (U).
- *Clutch*: a ring-shaped coil fixed to the compressor with four screws; the grooved pulley on a bearing around it; a flat plate with three spring straps in front, on the tapered, keyed shaft.
- *Compressor bracket*: a ribbed casting made for the early 1969 351W (S3032); owners call it hard to find (S3021). It is drawn on three studs at the front of the left cylinder head. A flat steel brace ties the compressor's outboard side to the engine.
- *Idler*: a grooved pulley at top center, over the water pump and ahead of the thermostat housing, on a slotted steel bracket.
- *Starter*: the long Autolite positive-engagement type, right side, low, in the bellhousing.

**Hoses**, through these points in the car's frame. The ends on the engine follow the engine wherever `00-car.md` puts it:

| Hose | Runs through X, Y, Z | Outside diameter |
| --- | --- | --- |
| Upper radiator | Thermostat housing; -5.2, -13.3, 31.4; -8.6, -15.4, 30.6; radiator inlet | 1.9 in |
| Lower radiator | Water pump inlet; -5.7, -11.9, 17.0; -8.3, -13.7, 13.7; radiator outlet. It drops behind the belts and passes under the alternator's | 2.2 in |
| Heater feed, intake to valve | Heater fitting; -4.8, -1.4, 28.9; -4.8, 4.0, 28.4; -4.8, 7.2, 28.4; -6.3, 8.9, 29.4; -8.9, 11.4, 29.1; heater valve, -9.0, 13.9, 28.5. It runs between the carburetor and the right valve cover, then over the cover's rear end | 0.95 in |
| Heater feed, valve to core | -9.0, 16.1, 28.5; -9.0, 17.3, 28.5 | 0.95 in |
| Heater return, core to pump | -9.0, 17.3, 26.5; -11.3, 14.3, 27.4; -10.4, 11.4, 29.5; -7.6, 8.2, 29.8; -5.9, 7.0, 28.7; -5.9, -1.0, 29.0; -5.8, -7.9, 29.9; -5.6, -10.0, 28.4; pump's heater nipple | 0.95 in |
| Discharge, compressor to condenser | Discharge valve; 14.9, -16.6, 31.2; 14.3, -21.2, 29.4; 14.0, -23.8, 28.0; condenser inlet | 0.9 in |
| Condenser to drier | Condenser outlet; 14.0, -23.9, 26.8; 15.0, -22.6, 27.1; 15.1, -21.5, 28.9; 15.9, -21.5, 28.9 | 0.5 in |
| Liquid, drier to evaporator | 17.3, -20.2, 28.9; 17.3, -18.4, 28.9; 14.7, -9.5, 31.0; 14.3, 0, 31.2; 14.5, 7.4, 32.4; 5.9, 16.9, 32.3; 2.3, 17.4, 31.2; -10.6, 17.4, 31.0; -13.2, 17.3, 28.8. The sight glass is 4 in from the drier | 0.6 in |
| Suction, evaporator to compressor | -14.6, 17.3, 29.2; -14.6, 15.4, 29.2; -13.0, 15.8, 31.6; -8.0, 16.5, 31.7; 2.3, 16.4, 32.0; 5.2, 15.9, 32.3; 13.6, 6.7, 32.3; 12.4, 0, 31.5; 11.0, -4.6, 31.7; suction valve. It passes outside the air cleaner and under the Monte Carlo bar | 1.1 in |

The two long refrigerant lines ride on the cowl brace in four rubber straps and go through a sealed plate in the firewall (S3029). That, the 20 in discharge hose and the battery's place in the right front corner are why the drier is drawn on the left.

### Part tree

```parttree
eng
  eng.cool | Water pump, fan and thermostat | - | asset:351w_accessories
    eng.cool.fan | Cooling fan | steel_stamped
    eng.cool.fan_clutch | Fan clutch | aluminum_cast | unit
    eng.cool.pulley | Water pump pulley | paint_satin_black
    eng.cool.water_pump | Water pump | paint_ford_blue | unit
    eng.cool.water_pump_hub | Water pump hub and shaft | steel_machined
    eng.cool.water_pump_gasket | Water pump gasket | gasket_paper | gasket
    eng.cool.thermostat_housing | Thermostat housing | paint_ford_blue
    eng.cool.thermostat | Thermostat | brass
    eng.cool.thermostat_gasket | Thermostat housing gasket | gasket_paper | gasket
    eng.cool.bypass_hose | Bypass hose | rubber_black | hose
    eng.cool.heater_fitting | Heater fitting, intake manifold | zinc_plated | threaded
  eng.acc | Engine accessories | - | asset:351w_accessories
    eng.acc.crank_pulley | Crankshaft pulley, three grooves | paint_satin_black
    eng.acc.belt_alternator | Alternator belt | rubber_black
    eng.acc.belt_ps | Power steering belt | rubber_black
    eng.acc.belt_ac | A/C compressor belt | rubber_black
    eng.acc.alternator | Alternator | aluminum_cast | unit
    eng.acc.alternator_fan | Alternator fan | zinc_plated
    eng.acc.alternator_pulley | Alternator pulley | zinc_plated
    eng.acc.alternator_bracket | Alternator bracket, on the cylinder head | paint_ford_blue
    eng.acc.alternator_arm | Alternator adjusting arm | paint_satin_black
    eng.acc.ps_pump | Power steering pump | paint_satin_black | unit
    eng.acc.ps_pulley | Power steering pulley | paint_satin_black
    eng.acc.ps_bracket | Power steering pump bracket | paint_satin_black
    eng.acc.compressor | A/C compressor | aluminum_cast | unit
    eng.acc.compressor_crankshaft | Compressor crankshaft | steel_machined
    eng.acc.compressor_rod_{1,2} | Compressor rod, {front,rear} | aluminum_cast
    eng.acc.compressor_piston_{1,2} | Compressor piston, {front,rear} | aluminum_machined
    eng.acc.compressor_valve_suction | Suction service valve | brass | threaded
    eng.acc.compressor_valve_discharge | Discharge service valve | brass | threaded
    eng.acc.compressor_oil_plug_{lh,rh} | Compressor oil plug, {left,right} | zinc_plated | threaded
    eng.acc.clutch_coil | A/C clutch coil | copper
    eng.acc.clutch_pulley | A/C clutch pulley | paint_satin_black
    eng.acc.clutch_plate | A/C clutch plate | steel_machined
    eng.acc.compressor_bracket | Compressor bracket | paint_ford_blue
    eng.acc.compressor_brace | Compressor side brace | paint_satin_black
    eng.acc.idler_bracket | Idler bracket | paint_satin_black
    eng.acc.idler_pulley | Idler pulley | paint_satin_black
    eng.acc.starter | Starter motor | paint_satin_black | unit
```

```parttree
cooling | Cooling system | - | asset:mustang_cooling
  cooling.radiator | Radiator | paint_satin_black | unit
  cooling.cap | Radiator cap | zinc_plated
  cooling.drain_cock | Radiator drain cock | brass | threaded
  cooling.mount | Radiator mounting | -
    cooling.mount.upper | Radiator upper saddle bracket | paint_satin_black
    cooling.mount.lower_{lh,rh} | Radiator lower saddle bracket, {left,right} | paint_satin_black
    cooling.mount.upper_insulator_{lh,rh} | Radiator upper insulator, {left,right} | rubber_black
    cooling.mount.lower_insulator_{lh,rh} | Radiator lower insulator, {left,right} | rubber_black
  cooling.shroud | Fan shroud | plastic_black
  cooling.upper_hose | Upper radiator hose | rubber_black | hose
  cooling.lower_hose | Lower radiator hose | rubber_black | hose
  cooling.overflow_hose | Radiator overflow hose | rubber_black | hose
  cooling.heater_hose_intake | Heater hose, intake to control valve | rubber_black | hose
  cooling.heater_valve | Heater control valve | plastic_black | unit
  cooling.heater_hose_core | Heater hose, control valve to heater core | rubber_black | hose
  cooling.heater_hose_return | Heater hose, heater core to water pump | rubber_black | hose
  cooling.heater_core | Heater core | copper | unit
```

```parttree
ac | Air conditioning | - | asset:mustang_cooling
  ac.condenser | Condenser | aluminum_machined | unit
  ac.condenser_tube | Tube, condenser to receiver-drier | aluminum_machined | hose
  ac.condenser_grommet | Condenser tube grommet | rubber_black
  ac.drier | Receiver-drier | paint_satin_black | unit
  ac.discharge_hose | Discharge hose | rubber_black | hose
  ac.suction_hose | Suction hose | rubber_black | hose
  ac.liquid_hose | Liquid hose | rubber_black | hose
  ac.sight_glass | Sight glass | brass
  ac.hose_strap_{1..4} | A/C hose strap {1,2,3,4} | rubber_black
  ac.hose_clamp | A/C hose clamp, firewall | zinc_plated
  ac.hose_seal | A/C hose seal, firewall | rubber_black
  ac.hose_seal_retainer | A/C hose seal retainer | paint_satin_black
  ac.case | Evaporator and heater case | plastic_black
  ac.case_lower | Evaporator case, lower half | plastic_black
  ac.case_washer_{1,2} | Case stud washer {1,2} | steel_black_oxide
  ac.evaporator | Evaporator core | aluminum_machined | unit
  ac.expansion_valve | Expansion valve | brass | unit
  ac.blower_motor | Blower motor | paint_satin_black | unit
  ac.blower_wheel | Blower wheel | plastic_black
  ac.blower_resistor | Blower resistor | phenolic | unit
  ac.drain_hose | Evaporator drain hose | rubber_black | hose
  ac.vacuum_tank | Vacuum reservoir | paint_satin_black | unit
  ac.vacuum_hose_tank | Vacuum hose, intake manifold to reservoir | rubber_black | hose
  ac.vacuum_hose_valve | Vacuum hose, A/C control to heater valve | rubber_black | hose
```

### Fasteners

Most counts are the piece counts of AMK's concours kits, which the maker says follow Ford's assembly manuals (S3008 S3017). A piece can be a washer or a nut; a note says so where it may matter.

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `eng.cool.fan.bolt` | Fan to fan clutch bolts | 4 | Not published; hex head with lock washer | Standard Grade 5/8 fastener torque by diameter | any | B | S3007 S3033 | Two four-piece kits cover the clutch. |
| `eng.cool.fan_clutch.bolt` | Fan clutch and pulley to water pump bolts | 4 | Hex head with lock washer (7/16 in wrench) | Standard Grade 5/8 fastener torque by diameter | any | B | S3007 S3033 | They hold the pulley too. |
| `eng.cool.water_pump.bolt` | Water pump bolts | 7 | 5/16-18: one 5 in, three 4 in, one 2-3/4 in, two 1-3/4 in | 12–18 ft-lb | any | B | S3010 S3014 S3009 S3035 | Disputed: a pump maker lists seven; AMK's kit for a 1969 351W with A/C has 13 pieces and Scott Drake's 15 for a car without it, which must include brackets or the timing cover. The four long ones go through the cover into the block, judging by their length. |
| `eng.cool.thermostat_housing.bolt` | Thermostat housing bolts | 2 | Not published; hex head with lock washer | 12–15 ft-lb | any | C | S3023 S3033 | Two ears on the housing; no source prints the count. |
| `eng.cool.bypass_hose.clamp` | Bypass hose clamps | 2 | Not published | No published torque | any | C | S3023 | One at each end. |
| `eng.acc.crank_pulley.bolt` | Crankshaft pulley to damper bolts | 3 | Not published; hex head | Standard Grade 5/8 fastener torque by diameter | any | B | S3004 S3033 | |
| `eng.acc.alternator.pivot_bolt` | Alternator pivot bolt | 1 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S3014 S3018 | |
| `eng.acc.alternator_arm.alternator_bolt` | Adjusting arm to alternator bolt | 1 | Not published | 24–40 ft-lb | any | B | S3014 | Leave it loose to set the belt. |
| `eng.acc.alternator_arm.pump_bolt` | Adjusting arm to water pump bolt | 1 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S3014 | |
| `eng.acc.alternator_bracket.bolt` | Alternator bracket to cylinder head bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | C | S3018 | Likely two: the five-piece kit, less the three bolts above. |
| `eng.acc.alternator_pulley.nut` | Alternator pulley nut | 1 | Not published | 60–100 ft-lb | any | B | S3012 | |
| `eng.acc.ps_pump.bolt` | Power steering pump and bracket bolts | 7 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S3020 | All of the 1969 351W kit, which does not say whether it is for a car with A/C. How the seven divide between pump and engine is drawn by estimate. |
| `eng.acc.compressor.bolt` | Compressor to bracket bolts | 4 | 3/8-16 | 20–30 ft-lb | any | B | S3013 S3015 S3016 S3017 | Disputed: 14–17 ft-lb in 1966, 20–30 in 1973. |
| `eng.acc.compressor_bracket.nut` | Compressor bracket nuts | 3 | Not published; lock nuts on studs | Standard Grade 5/8 fastener torque by diameter | any | B | S3017 | |
| `eng.acc.compressor_brace.bolt` | Side brace to compressor bolts | 3 | 3/8-16 | 20–30 ft-lb | any | B | S3013 S3015 S3016 S3017 | Disputed: 14–17 ft-lb in 1966, 20–30 in 1973. |
| `eng.acc.compressor_brace.engine_bolt` | Side brace to engine bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | |
| `eng.acc.idler_bracket.bolt` | Idler bracket and pulley bolts | 4 | Not published; serrated flange head | Standard Grade 5/8 fastener torque by diameter | any | B | S3017 S3015 | Disputed: another AMK kit for the same years has seven pieces. Two of them hold the sliding arm. |
| `eng.acc.clutch_plate.bolt` | A/C clutch bolt | 1 | 5/16-24 hex, with a flat washer | 20–25 ft-lb | any | B | S3016 S3012 S3013 S3017 | Disputed: York 20–25 ft-lb; Ford 15–22 in 1966, 20–30 in 1973. |
| `eng.acc.clutch_coil.screw` | A/C clutch coil screws | 4 | 1/4-20 hex flange | 6–12 ft-lb | any | B | S3013 S3016 S3017 | Disputed: Ford 6–12 ft-lb in 1973; York 13–19. |
| `eng.acc.starter.bolt` | Starter bolts | 2 | 3/8 in hex head with lock washer | 15–20 ft-lb | any | A | S3012 S3022 | Ford's figure for two-bolt starters. |
| `cooling.mount.bolt` | Radiator saddle bracket bolts | 6 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S3024 | For all the brackets. Drawn as two at the top and two at each lower bracket, by estimate. |
| `cooling.shroud.screw` | Fan shroud screws | 4 | Not published; into U-nuts | No published torque | any | B | S3025 | The kit is four screws and four U-nuts. |
| `cooling.upper_hose.clamp` | Upper radiator hose clamps | 2 | Wire clamp | No published torque | any | C | S3026 | One at each end. |
| `cooling.lower_hose.clamp` | Lower radiator hose clamps | 2 | Wire clamp | No published torque | any | C | S3026 | One at each end. |
| `cooling.heater_hose_intake.clamp` | Heater hose clamps, intake to control valve | 2 | Tower clamp | No published torque | any | C | S3027 | One at each end. |
| `cooling.heater_hose_core.clamp` | Heater hose clamps, control valve to core | 2 | Tower clamp | No published torque | any | C | S3027 | One at each end. |
| `cooling.heater_hose_return.clamp` | Heater hose clamps, core to water pump | 2 | Tower clamp | No published torque | any | C | S3027 | One at each end. |
| `ac.condenser.screw` | Condenser to radiator support screws | 4 | Not published | No published torque | any | B | S3028 | |
| `ac.drier.screw` | Receiver-drier screws | 3 | Not published | No published torque | any | B | S3028 | |
| `ac.hose_clamp.screw` | A/C hose clamp screw | 1 | Not published | No published torque | any | B | S3028 | Above the blower motor. |
| `ac.hose_seal_retainer.screw` | A/C hose seal retainer screws | 6 | Not published | No published torque | any | B | S3029 | Disputed: the listing carries a wrong-size warning; a buyer with a 351W says it is right. |
| `ac.discharge_hose.nut` | Discharge hose nuts | 2 | Not published; O-ring seat | No published torque | any | C | S3029 | One at each end. Recover the refrigerant first. |
| `ac.suction_hose.nut` | Suction hose nuts | 2 | Not published; O-ring seat | No published torque | any | C | S3029 | One at each end. Recover the refrigerant first. |
| `ac.liquid_hose.nut` | Liquid hose nut, evaporator end | 1 | Not published; O-ring seat | No published torque | any | C | S3029 | The other end is a quick-disconnect at the drier. Recover the refrigerant first. |
| `ac.condenser_tube.nut` | Condenser tube nuts | 2 | Not published; O-ring seat | No published torque | any | C | S3029 | One at each end. Recover the refrigerant first. |
| `ac.case.nut` | Evaporator case nuts, at the firewall | 3 | Not published; stamped, with sealing washers | No published torque | any | B | S3030 | Two have a 2-1/4 in reinforcing washer. |
| `ac.case_lower.screw` | Case halves screws | TBD | Not published | No published torque | any | U | — | |
| `ac.blower_motor.screw` | Blower motor screws | TBD | Not published | No published torque | any | U | — | |
| `ac.vacuum_tank.screw` | Vacuum reservoir screws | 2 | Not published | No published torque | any | B | S3030 | To the rear of the fender apron. |

Threaded parts:

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `eng.cool.heater_fitting` | 1/2 NPT | No published torque | B | S3027 | Points to the right rear. |
| `eng.acc.compressor_valve_suction` | 1-14 nut | 35 ft-lb maximum | B | S3012 S3016 | Disputed: Ford 35 ft-lb maximum in 1966; York 35–40. Recover the refrigerant first. |
| `eng.acc.compressor_valve_discharge` | 1-14 nut | 35 ft-lb maximum | B | S3012 S3016 | Disputed: Ford 35 ft-lb maximum in 1966; York 35–40. Recover the refrigerant first. |
| `eng.acc.compressor_oil_plug_{lh,rh}` | 3/8-24 hex | 18–22 ft-lb | B | S3012 S3016 | Disputed: Ford 18–22 ft-lb in 1966; York 5–10. New O-ring. |
| `cooling.drain_cock` | Not published | No published torque | U | — | |

### Vacuum hoses

| Vac ID | From | To | Inside diameter | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `ac.vacuum_hose_tank` | Intake manifold | Vacuum reservoir | Not published | U | — |
| `ac.vacuum_hose_valve` | A/C control at the dash | Heater control valve | Not published | U | — |

**A/C clutch circuit, in outline.** Accessory current reaches the blower switch, then the mode switch, then the de-icing switch on the evaporator, then one wire to the clutch coil, which grounds through the compressor. The de-icing switch opens when the evaporator nears freezing and closes as it warms, so the clutch cycles on and off in normal use (S3012 S3013). The electrical section owns the switches and the wires (circuit 348). It runs the clutch lead along the right valve cover; the compressor here is on the left, so the lead's front end has to cross over.

### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `eng.cool.fan` | `in the truck: cooling.shroud.screw` | — | Water pump: the shroud unscrewed and laid back over the fan | B | S3014 |
| `eng.cool.fan_clutch` | `in the truck: cooling.shroud.screw` | `eng.cool.fan` | The fan and clutch lift out together | B | S3014 |
| `eng.cool.pulley` | `eng.cool.fan_clutch eng.acc.belt_alternator eng.acc.belt_ps` | — | Water pump: belts and fan off, then the pulley | B | S3014 |
| `eng.cool.water_pump` | `eng.cool.pulley eng.cool.bypass_hose eng.acc.alternator_arm eng.acc.idler_bracket eng.acc.ps_pump in the truck: cooling.lower_hose cooling.heater_hose_return` | `eng.cool.water_pump_hub` | Water pump: pulley, hoses and the brackets bolted to it off first | B | S3014 |
| `eng.cool.water_pump_hub` | `eng.cool.water_pump` | — | Part of the pump | C | S3011 |
| `eng.cool.water_pump_gasket` | `eng.cool.water_pump` | — | Under the pump | B | S3014 |
| `eng.cool.thermostat_housing` | `eng.vac.carb_port_hose eng.vac.manifold_hose eng.ign.vacuum_hose in the truck: cooling.upper_hose` | `eng.vac.control_valve` | The upper hose is on it, and the distributor vacuum control valve is screwed into it | B | S3014 S2003 |
| `eng.cool.thermostat` | `eng.cool.thermostat_housing` | — | Under the housing | B | S3014 |
| `eng.cool.thermostat_gasket` | `eng.cool.thermostat_housing` | — | Under the housing | B | S3014 |
| `eng.cool.heater_fitting` | `in the truck: cooling.heater_hose_intake` | — | The heater hose is on it | B | S3014 |
| `eng.acc.belt_ps` | `eng.acc.belt_ac` | — | The A/C belt runs in front of it | U | — |
| `eng.acc.belt_alternator` | `eng.acc.belt_ac eng.acc.belt_ps` | — | The other two belts run in front of it | U | — |
| `eng.acc.crank_pulley` | `eng.acc.belt_ac eng.acc.belt_ps eng.acc.belt_alternator` | — | All three belts run on it | B | S3004 |
| `eng.acc.alternator` | `eng.acc.belt_alternator eng.acc.alternator_arm.alternator_bolt in the truck: elec.c2` | `eng.acc.alternator_fan eng.acc.alternator_pulley` | Alternator: belt off, both bolts out | B | S3012 |
| `eng.acc.alternator_pulley` | `eng.acc.belt_alternator` | — | The belt runs on it | B | S3012 |
| `eng.acc.alternator_fan` | `eng.acc.alternator_pulley` | — | Behind the pulley | C | S3012 |
| `eng.acc.alternator_bracket` | `eng.acc.alternator` | — | The alternator hangs on it | C | S3018 |
| `eng.acc.ps_pump` | `eng.acc.belt_ps` | `eng.acc.ps_pulley` | Belt off, then pump and pulley together | C | S3014 |
| `eng.acc.ps_pulley` | `eng.acc.belt_ps` | — | The belt runs on it | C | S3014 |
| `eng.acc.ps_bracket` | `eng.acc.ps_pump` | — | The pump bolts to it | C | S3020 |
| `eng.acc.clutch_plate` | `eng.acc.belt_ac` | — | Clutch: belt off first | B | S3013 |
| `eng.acc.clutch_pulley` | `eng.acc.clutch_plate` | — | Behind the plate | B | S3016 |
| `eng.acc.clutch_coil` | `eng.acc.clutch_pulley` | — | Behind the pulley | B | S3016 |
| `eng.acc.compressor` | `eng.acc.belt_ac eng.acc.compressor_brace in the truck: elec.c19` | `eng.acc.compressor_crankshaft eng.acc.compressor_rod_1 eng.acc.compressor_rod_2 eng.acc.compressor_piston_1 eng.acc.compressor_piston_2 eng.acc.compressor_valve_suction eng.acc.compressor_valve_discharge eng.acc.compressor_oil_plug_lh eng.acc.compressor_oil_plug_rh eng.acc.clutch_coil eng.acc.clutch_pulley eng.acc.clutch_plate` | Compressor: belt and brace off, then four bolts. With its hoses on it is only tied aside; the refrigerant is recovered before they come off | B | S3015 |
| `eng.acc.compressor_crankshaft` | `eng.acc.compressor` | — | Inside the compressor, which is replaced whole | C | S3016 |
| `eng.acc.compressor_rod_{1,2}` | `eng.acc.compressor` | — | Inside the compressor, which is replaced whole | C | S3016 |
| `eng.acc.compressor_piston_{1,2}` | `eng.acc.compressor` | — | Inside the compressor, which is replaced whole | C | S3016 |
| `eng.acc.compressor_valve_suction` | `in the truck: ac.suction_hose` | — | The hose is on the valve | B | S3013 |
| `eng.acc.compressor_valve_discharge` | `in the truck: ac.discharge_hose` | — | The hose is on the valve | B | S3013 |
| `eng.acc.compressor_bracket` | `eng.acc.compressor eng.acc.ps_pump eng.acc.ps_bracket eng.ign.coil_bracket` | — | It carries the compressor, the pump and the ignition coil | C | S3017 S3020 |
| `eng.acc.idler_bracket` | `eng.acc.belt_ac` | `eng.acc.idler_pulley` | Idler: belt off, then pulley and bracket together | B | S3014 |
| `eng.acc.idler_pulley` | `eng.acc.belt_ac` | — | The belt runs on it | B | S3014 |
| `eng.acc.starter` | `in the truck: elec.harness.start_cable_ground elec.harness.start_cable_starter` | — | Battery disconnected, then the cable at the starter | B | S3012 |
| `cooling.radiator` | `cooling.upper_hose cooling.lower_hose cooling.overflow_hose cooling.shroud.screw cooling.mount.upper` | `cooling.cap cooling.drain_cock` | Radiator: hoses off, shroud laid back, upper bracket off | B | S3014 |
| `cooling.mount.upper` | `cooling.mount.bolt` | `cooling.mount.upper_insulator_lh cooling.mount.upper_insulator_rh` | Bolted to the radiator support | C | S3024 |
| `cooling.mount.upper_insulator_{lh,rh}` | `cooling.mount.upper` | — | Under the bracket | C | S3024 |
| `cooling.mount.lower_insulator_{lh,rh}` | `cooling.radiator` | — | Under the radiator | C | S3024 |
| `cooling.mount.lower_{lh,rh}` | `cooling.radiator cooling.mount.bolt cooling.mount.lower_insulator_{lh,rh}` | — | The radiator stands in it | C | S3024 |
| `cooling.shroud` | `cooling.radiator` | — | It lifts out once the radiator is out of its way | C | S3014 |
| `cooling.heater_valve` | `cooling.heater_hose_intake cooling.heater_hose_core ac.vacuum_hose_valve` | — | Held by its hoses | C | S3027 |
| `cooling.heater_core` | `cooling.heater_hose_core cooling.heater_hose_return ac.case` | — | Inside the case | C | S3030 |
| `ac.condenser_tube` | `ac.condenser_tube.nut` | — | Refrigerant recovered first | C | S3029 |
| `ac.condenser` | `ac.discharge_hose ac.condenser_tube` | — | Condenser: refrigerant recovered and lines off first | B | S3013 |
| `ac.condenser_grommet` | `ac.discharge_hose ac.condenser_tube` | — | Both lines pass through it | B | S3029 |
| `ac.drier` | `ac.condenser_tube ac.liquid_hose` | — | Drier: refrigerant recovered and lines off first | B | S3013 |
| `ac.liquid_hose` | `ac.hose_strap_{1..4} ac.hose_clamp` | `ac.sight_glass` | Strapped to the cowl brace | B | S3029 |
| `ac.suction_hose` | `ac.hose_strap_{1..4} ac.hose_clamp` | — | Strapped to the cowl brace | B | S3029 |
| `ac.sight_glass` | `ac.liquid_hose` | — | Part of the liquid hose | B | S3029 |
| `ac.hose_seal` | `ac.hose_seal_retainer ac.suction_hose ac.liquid_hose` | — | The hoses pass through it | B | S3029 |
| `ac.case` | `ac.suction_hose ac.liquid_hose cooling.heater_hose_core cooling.heater_hose_return ac.drain_hose ac.blower_motor in the truck: cabin.dash.glove_box elec.c17` | `ac.blower_wheel ac.blower_resistor elec.deice_switch` | Case: refrigerant recovered, coolant drained, glove box, lines and hoses off, three nuts. What is inside it then comes out piece by piece | C | S3030 |
| `ac.case_washer_{1,2}` | `ac.case.nut` | — | Under the nuts | B | S3030 |
| `ac.case_lower` | `ac.case` | — | Split with the case on the bench | C | S3030 |
| `ac.evaporator` | `ac.case_lower` | — | Between the case halves | C | S3030 |
| `ac.expansion_valve` | `ac.case_lower` | — | At the evaporator's inlet | C | S3030 |
| `ac.blower_wheel` | `ac.blower_motor` | — | On the motor's shaft | C | S3030 |

### Supplies

| Supply ID | When | Kind | Item | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `coolant_mix` | `cooling.radiator cooling.upper_hose cooling.lower_hose cooling.drain_cock cooling.heater_hose_intake cooling.heater_hose_core cooling.heater_hose_return eng.cool.water_pump eng.cool.thermostat_housing` | fluid | Coolant, antifreeze and water 50–50 | B | S3012 |
| `refrigerant_machine` | `ac.discharge_hose.nut ac.suction_hose.nut ac.liquid_hose.nut ac.condenser_tube.nut ac.condenser ac.drier ac.case eng.acc.compressor_valve_suction eng.acc.compressor_valve_discharge` | tool | Refrigerant recovery machine and gauges, certified technician | A | S3037 |
| `refrigerant` | `ac.discharge_hose.nut ac.suction_hose.nut ac.liquid_hose.nut ac.condenser_tube.nut ac.condenser ac.drier ac.case` | fluid | Refrigerant R-12, about 1.75 lb | C | S3031 |
| `compressor_oil` | `ac.discharge_hose.nut ac.suction_hose.nut eng.acc.compressor_oil_plug_{lh,rh}` | fluid | Compressor oil, refrigerant grade: York 10 oz, Tecumseh 11 oz | B | S3015 |
| `ac_o_rings` | `ac.discharge_hose.nut ac.suction_hose.nut ac.liquid_hose.nut ac.condenser_tube.nut` | part | New O-rings, dipped in compressor oil | B | S3029 S3016 |
| `drier_new` | `ac.drier` | part | New receiver-drier if the system has been open | B | S3013 |
| `seal_water_pump_69` | `eng.cool.water_pump` | sealant | Water-resistant sealer, both sides of the gasket | B | S3014 |
| `seal_thermostat` | `eng.cool.thermostat_housing` | sealant | Water-resistant sealer, gasket | B | S3014 |
| `gasket_water_pump` | `eng.cool.water_pump` | part | Water pump gasket | B | S3014 |
| `gasket_thermostat` | `eng.cool.thermostat_housing` | part | Thermostat housing gasket | B | S3014 |
| `belt_gauge` | `eng.acc.belt_alternator eng.acc.belt_ps eng.acc.belt_ac` | tool | Belt tension gauge T63L-8620-A | B | S3012 |
| `clutch_bolt` | `eng.acc.clutch_pulley eng.acc.clutch_plate` | tool | 5/8-11 bolt, to push the clutch off | B | S3013 S3016 |
| `puller_ps_69` | `eng.acc.ps_pulley` | tool | Power steering pulley puller | C | S3015 |

### Procedures

**Refrigerant: read this first.** This system holds R-12 under pressure, 180 psi and more when running. Federal law forbids letting it out (Clean Air Act section 608), and liquid refrigerant freezes skin and eyes on contact. Before any refrigerant line, service valve, condenser, drier, evaporator or compressor is opened, a technician certified under section 609 must **recover** the charge with an approved machine (S3037). Cap every open end at once. Old Ford manuals say to bleed the charge into the air: do not.

**Drive belts**

1. Loosen the idler bracket's two sliding bolts; take off the A/C belt.
2. Loosen the power steering pump; take off its belt.
3. Loosen the alternator's pivot and arm bolts; take off its belt.
4. Install in reverse: alternator, power steering, A/C.
5. Set each with a gauge: new 110–140 lb, used 80–110 lb. Do not pry on the alternator's rear housing or the pump's reservoir.

**Fan and fan clutch**

1. Unscrew the shroud from the radiator and lay it back over the fan.
2. Remove the four bolts at the water pump hub. Lift out the fan and clutch together.
3. Separate the fan from the clutch. Keep the clutch upright.
4. Test: engine hot and off, turn the fan by hand. If it spins with little effort, replace the clutch (S3012).

**Thermostat**

1. Drain the coolant below the housing.
2. Take off the upper hose, the two bolts and the housing.
3. Lift out the thermostat and gasket. Clean both faces.
4. Fit the thermostat with its valve end outward and any TOP mark up (S3012).
5. Sealer on a new gasket; bolts to 12–15 ft-lb. Fill and bleed.

**Water pump**

1. Drain the coolant. Lay the shroud back; take off the belts, fan, clutch and pulley.
2. Take off the lower, heater and bypass hoses.
3. Take off the idler bracket. Move the power steering pump aside with its hoses on. Swing the alternator's arm clear.
4. Remove the seven bolts, noting where each length goes. Remove the pump.
5. Clean both faces; sealer on both sides of a new gasket; bolts to 12–18 ft-lb.
6. Refit everything, set the belts, fill and bleed.

**Radiator**

1. Drain the coolant. Take off both hoses and the overflow hose.
2. Lay the shroud back over the fan.
3. Take off the upper saddle bracket; lift the radiator out of the lower saddles.
4. Check the rubber insulators before refitting.

**Starter**

1. Disconnect the battery's ground cable, then the starter cable.
2. Support the starter; remove its two bolts; work it out downward.
3. Refit square to the bellhousing; both bolts snug, then 15–20 ft-lb.

**Alternator**

1. Disconnect the battery's ground cable, then the alternator's wires.
2. Take off the belt, the arm bolt and the pivot bolt.
3. Refit with the pivot finger-tight, set the belt, then tighten the arm and pivot (S3012).

**Power steering pump**

1. Take off the belt. Catch the fluid and take off both hoses.
2. Remove the pump bolts; lift out the pump and pulley.
3. Refit, fill and turn the wheel lock to lock, engine running, to bleed.

**A/C clutch** (no refrigerant is lost)

1. Take off the A/C belt.
2. Hold the clutch (switching it on will do) and remove the center bolt.
3. Run a 5/8-11 bolt into the hub until the clutch comes off its taper.
4. Remove the four coil screws and the coil.
5. Refit with the key in place: coil 6–12 ft-lb, center bolt 20–25 ft-lb. Check that the pulley spins free.

**Compressor**

1. Have the refrigerant recovered.
2. Take off both hoses; cap them and the valves.
3. Take off the A/C belt and the clutch wire.
4. Remove the three brace bolts, then the four mounting bolts.
5. Match the new compressor's oil to what came out: never under 6 oz.
6. Refit with new O-rings; have the system evacuated, charged and leak-tested.

**Condenser and receiver-drier**

1. Have the refrigerant recovered.
2. Take off the lines, then the four condenser or three drier screws.
3. Fit the new drier last, so it is open as short a time as possible. Replace it whenever the system has been opened three times (S3013).

**Charge check**

1. 1500 rpm, full cooling, windows open.
2. Low side 10–20 psi, high side 180–225 psi. Stop at 240.
3. Bubbles in the sight glass mean low charge; have it added until clear, plus 1/4 lb.

### Check on the car

- **Compressor's side**: left, by inference. If it is on the right, the idler, the steering pump's bracket and three refrigerant lines move too.
- **Fan**: clutch, or a 3 in spacer? A parts catalog lists a clutch for the 351W with A/C; AMK's kit for the same engine has the spacer. The blade count and diameter are unknown too.
- **Pulleys**: the diameters of the water pump, alternator and idler pulleys, and which crankshaft groove drives which belt.
- **Alternator belt**: the 1969 part number and length.
- **Counts**: alternator bracket bolts; side brace to engine; case and blower screws; how the water pump, power steering and radiator bracket pieces divide.
- **Compressor**: York or Tecumseh, which size, and which valve is suction.
- **Drier**: left or right of the radiator.
- **Bypass hose**: 5/8 in throughout, or 3/4 at one end (changed November 1968).
- **Cooling capacity, thermostat temperature, the 1969 charge**: no Ford figure for 1969 was read.
- **Torque**: nothing in this section comes from a 1969 Ford manual. The nearest are 1966 and 1973.

### Sources

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S3001 | National Parts Depot, A/C belt C4ZE-8620-B | Retailer catalog | 1969 | https://www.npdlink.com/product/air-conditioning-belt-c4ze-8620-b-jc-544-autolitelogo-eb368-date-code/208093/202832 |
| S3002 | National Parts Depot, power steering belt C9OE-8620-C | Retailer catalog | 1969 | https://www.npdlink.com/product/power-steering-belt-c9oe-8620-c-jb-486la-autolite-logo-eb368-date-coded/106517/202833 |
| S3003 | National Parts Depot, alternator belt C4AE-8620-B (with C7AE-8620-E, 1969 without A/C) | Retailer catalog | 1969–70 | https://www.npdlink.com/product/alternator-belt-c4ae-8620-b-jb-401-autolite-logo-eb369-date-code/106488/202830 |
| S3004 | National Parts Depot, three-groove crankshaft pulley and three-bolt mounting kit | Retailer catalog | 1968–73 | https://www.npdlink.com/product/crankshaft-pulley-billet-aluminum-three-sheave/105279/200900 |
| S3005 | National Parts Depot, power steering pulley C7AZ-3A733-A | Retailer catalog | 1969 | https://www.npdlink.com/product/power-steering-pump-pulley/149189/200900 |
| S3006 | National Parts Depot, A/C compressor clutch | Retailer catalog | 1968–73 | https://www.npdlink.com/product/ac-compressor-clutch/217847/203283 |
| S3007 | National Parts Depot, fan clutch C8OZ-8A616-B, its mounting kits and clutch fans | Retailer catalog | 1966–73 | https://www.npdlink.com/product/thermostatic-fan-clutch/106610/202120 |
| S3008 | AMK 351W master engine kits, with and without A/C (National Parts Depot) | Kit contents | 1969 | https://www.npdlink.com/product/concours-engine-fastener-kit/104937/202835 |
| S3009 | AMK water pump kits (National Parts Depot) | Kit contents | 1969 | https://www.npdlink.com/product/water-pump-mounting-kit/106391/202829 |
| S3010 | JEGS WP311R water pump instructions, bolt list | Parts maker instructions | 221–302 and 351W | https://www.jegs.com/InstallationInstructions/600/680/680-WP311R_i.pdf |
| S3011 | National Parts Depot, right-hand-inlet water pumps | Retailer catalog | 1965–69 | https://www.npdlink.com/product/water-pump-tuff-stuff-super-cool-cast-iron-rh-inlet-black-finish/106365/202827 |
| S3012 | 1966 Ford Comet, Falcon, Fairlane and Mustang Shop Manual | Ford shop manual | 1966 | https://archive.org/details/1966-falcon-shop-manual |
| S3013 | 1973 Ford Truck Shop Manual | Ford shop manual | 1973 | https://archive.org/details/1973-ford-truck-shop-manual-ford-motor-company |
| S3014 | 1980 Ford Truck Shop Manual, engine volume (302 and 351W sections) | Ford shop manual | 1980 | https://archive.org/details/1980-ford-truck-bce-shop-manual |
| S3015 | 1980 Ford Truck Shop Manual, body, chassis and electrical volume (A/C sections) | Ford shop manual | 1980 | https://archive.org/details/1980-ford-truck-bce-shop-manual |
| S3016 | Climate Control (York) compressor service manual, models 206, 209 and 210, 1998 edition | Component maker manual | — | https://www.240.se/litteratur/york.pdf |
| S3017 | AMK A/C kits: compressor and brackets, side brace, idler, clutch (National Parts Depot) | Kit contents | 1968–73 | https://www.npdlink.com/product/ac-components-to-engine-mounting-kit/103258/203282 |
| S3018 | National Parts Depot, 351W alternator bracket and AMK mounting kit F-1307 | Retailer catalog | 1969–70 | https://www.npdlink.com/product/alternator-mounting-kit/100874/209710 |
| S3019 | CVF Racing, 1969 351W alternator bracket | Parts maker page | 1969 | https://cvfracing.com/ford-small-block-alternator-bracket-351w-1969 |
| S3020 | National Parts Depot, power steering pump brackets and AMK mounting kit F-3892 | Retailer catalog | 1969 | https://www.npdlink.com/product/power-steering-pump-mounting-kit/149015/200374 |
| S3021 | Mustangs and More forum, fitting a newer compressor to a 1969 351W | Forum | — | https://mustangsandmore.com/ubb/Forum1/HTML/015765.html |
| S3022 | National Parts Depot, starter and starter mounting kit | Retailer catalog | 1965–73 | https://www.npdlink.com/product/starter-rebuilt-38-inch-offset/150546/203268 |
| S3023 | National Parts Depot, thermostat housing, its kit and the bypass hose | Retailer catalog | 1969 | https://www.npdlink.com/product/thermostat-housing-mounting-kit/106427/200384 |
| S3024 | National Parts Depot, 24-inch radiator, saddle brackets and mounting kit | Retailer catalog | 1969–70 | https://www.npdlink.com/product/radiator-oe-style-brass-copper-standard-core/106094/202823 |
| S3025 | National Parts Depot, fan shroud and its kit | Retailer catalog | 1969–70 | https://www.npdlink.com/product/engine-cooling-fan-shroud-mounting-kit/106155/200380 |
| S3026 | National Parts Depot, radiator hose set C9ZE-8B274-C and C9ZE-8B273-C | Retailer catalog | 1969 | https://www.npdlink.com/product/radiator-hose-set-upper-and-lower-autolite-with-a-y-and-rad-c9ze-8b274-c-c9ze-8b273-c/106623/200382 |
| S3027 | National Parts Depot, heater hoses, control valve and fittings, with A/C | Retailer catalog | 1969–73 | https://www.npdlink.com/product/heater-hose-concours/103065/200460 |
| S3028 | National Parts Depot, condenser kit, receiver-drier and its kit | Retailer catalog | 1969–70 | https://www.npdlink.com/product/ac-condenser-mounting-kit/211563/209615 |
| S3029 | National Parts Depot, A/C hoses, straps, grommet and firewall seal | Retailer catalog | 1969–70 | https://www.npdlink.com/product/ac-liquid-line-sight-glass-hose/208656/209614 |
| S3030 | National Parts Depot, evaporator, case, expansion valve and vacuum reservoir | Retailer catalog | 1969–70 | https://www.npdlink.com/product/ac-lower-case-mounting-kit/211565/203287 |
| S3031 | 7173mustangs.com thread quoting Ford charge figures for 1968 and 1971 | Forum | 1968–71 | https://7173mustangs.com/posts/454130 |
| S3032 | Old Air Products, early 1969 351W compressor bracket (right-side water inlet) | Parts maker page | 1969 | https://www.oldairproducts.com/product/40-735l-compressor-bracket-fits-1969-ford-early-351w |
| S3033 | East Coast Bolts, AMK master engine kit contents | Kit contents | 1968–69 | https://www.eastcoastbolts.com/product-page/1969-ford-302hp-master-engine-bolt-kit-with-ac-69o-sba |
| S3035 | Scott Drake water pump bolt kit (Mustang Depot listing) | Retailer catalog | 1969 | https://www.mustangdepot.ca/scott-drake-69-sb-w-o-ac-water-pump-bolts-wpb-c9oe |
| S3036 | National Parts Depot, radiator caps | Retailer catalog | 1965–73 | https://www.npdlink.com/1965-1973-mustang/heating-cooling/radiator-fan-shroud-and-components/radiator-caps |
| S3037 | U.S. EPA, requirements for servicing vehicle air conditioning (Clean Air Act sections 608 and 609) | Federal agency | — | https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing |
