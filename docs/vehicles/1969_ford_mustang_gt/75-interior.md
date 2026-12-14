## Interior: 1969 Mustang, tachometer dash

Everything inside the cabin: dash, gauges, clock, radio and climate control faces, air outlets, steering wheel and column, the three pedals, seats, belts, console, door panels, carpet, headliner and trim. All of it is drawn in the car's own frame.

Three things to know first.

- **With the tachometer there is no oil gauge and no ammeter.** The four pods are, left to right, temperature, speedometer, tachometer, fuel. Oil pressure and charging are red lamps at the foot of the tachometer, and the clock is in the passenger's panel (S7501).
- **The ignition key is in the dash**, not on the column, and nothing locks the steering. 1969 was the last such year.
- **The air outlets are built into the dash**: one wide louver above the radio and a round one low at each end (S7518). Nothing hangs below it.

**What comes from where.** Ford's specification sheet gives the cabin's outside numbers: firewall, cowl, hip point, seat travel, wheel diameter (S7502). Gauges and dash take-down come from an owner's guide that reprints a page of Ford's 1969 body wiring manual (S7501). No dimensioned drawing of the dash, seats or console was found, so positions inside the cabin are estimates (U), worked out from photographs (S7506) and those Ford figures.

**Not here.** The flange coupling at the bottom of the column and the steering box (`60-front-end.md`). The shift lever (`40-transmission.md`). The booster, its push rod and the parking brake pedal (`80-chassis.md`). The switches behind the knobs, the flashers and the wiring (`85-electrical.md`). The case behind the dash (`30-accessories-cooling.md`).

### Where the sources disagree with the brief

| Item | The brief | The sources | What is modelled |
| --- | --- | --- | --- |
| Gauges | Oil, temperature and fuel gauges | With the tachometer only temperature and fuel stay gauges; oil and charging become lamps (S7501) | As Ford built it |
| Where the clock is | Not said | In the passenger's panel on a tachometer car (S7501 S7518) | There |
| Upholstery | Black leather | Vinyl, with cloth in the Grande; no leather is listed (S7505) | Black leather, as the brief asks |
| A/C vents | Under the dash | Ford's unit was combined with the heater (S7502), with its outlets in the dash itself (S7518) | In the dash |
| Dash and console | Part of the GT | The GT group was engine, exhaust, wheels, suspension and stripes. The woodgrain dash came with the interior decor group; high-back seats, console, tachometer and rim-blow wheel were each extra (S7505) | All fitted |
| Speed control switches | On the steering wheel | The Mustang's unit had a pull switch on the dash above the radio and a button in the end of the turn signal lever. Wheel switches belong to Ford's big cars (S7520) | Both: the brief's switches on the wheel and a plain button on the lever's end |
| Speed control at all | Fitted | One options list ties it to a V8 with the automatic (S7505) | Fitted |
| Horn | Not said | A rim-blow wheel has no horn button: squeezing a strip inside the rim sounds it | Strip in the rim |

### Specifications

| Dim ID | Dimension | Value | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `cabin.headroom_front` | Front headroom | 37.1 in | A | S7502 | SportsRoof. A magazine table prints 37.4 |
| `cabin.headroom_rear` | Rear headroom | 35.8 in | C | S7512 | |
| `cabin.legroom_front` | Front legroom | 41.1 in | C | S7512 | |
| `cabin.legroom_rear` | Rear legroom | 29.5 in | C | S7512 | |
| `cabin.shoulder_room` | Front shoulder room | 56.0 in | A | S7502 | |
| `cabin.hip_room` | Front hip room | 55.6 in | A | S7502 | |
| `cabin.hip_point` | Driver's hip point above the heel | 7.0 in | A | S7502 | |
| `cabin.seat_travel` | Front seat travel, at the hip point | 4.9 in | A | S7502 | |
| `cabin.rear_compartment` | Rear compartment room | 23.3 in | A | S7502 | |
| `cabin.wheel_diameter` | Steering wheel diameter | 16.0 in | A | S7502 | |
| `cabin.wheel_turns` | Steering wheel, lock to lock | 3.74 turns | A | S7502 | The Boss 302's 16:1 box |
| `cabin.speedometer_range` | Speedometer | 0–120 mph | C | S7501 | Marked every 10 |
| `cabin.tachometer_range` | Tachometer | 0–8000 rpm | C | S7513 | From replacement gauges; the factory face was not seen clearly |
| `cabin.gauge_low` | Temperature or fuel sender, cold or empty | 73 ohm | C | S7501 | |
| `cabin.gauge_high` | Temperature or fuel sender, hot or full | 10 ohm | C | S7501 | |
| `cabin.brake_pedal_height` | Brake pedal free height, pad to bare metal of the toe board, square to it | 5.56–6.25 in | A | S7516 | Power disc brakes |
| `cabin.brake_pedal_travel` | Brake pedal travel at 50 lb, engine running | 1.75 in maximum | A | S7516 | Measured along the line of the steering column |
| `cabin.clutch_free_play` | Clutch pedal free travel | 3/4 to 1-1/8 in | B | S7503 | 1967. At 3000 rpm at least 1/2 in must remain |

### Layout the model is built on

Datum: the car's own. X = 0 on the centerline and + to the left (the driver's side), Y = 0 at the front wheel centers and + to the rear, Z = 0 on the ground, inches. Positions are written X, Y, Z.

#### Cabin shell

The metal is the body's (`70-body.md`); the interior lies just inside it.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `cabin.layout.firewall` | Inside face of the firewall, behind its sound deadener | Y 18.9 in | U | — |
| `cabin.layout.cowl_point` | Cowl point, the foot of the windshield on the centerline | Y 29.9, Z 36.0 in | A | S7502 |
| `cabin.layout.toe_top` | Toe board carpet, top edge | Y 18.9, Z 15.8 in | U | — |
| `cabin.layout.toe_bottom` | Toe board carpet, foot | Y 27.5, Z 9.7 in | U | — |
| `cabin.layout.carpet` | Carpet under the driver's heel | Z 9.4 in | U | — |
| `cabin.layout.door_trim` | Face of the door panel at the shoulder | X 28.0 in | A | S7502 |
| `cabin.layout.headliner` | Headliner over the front seats | Z 49.3 in | U | — |
| `cabin.layout.hip_front` | Driver's hip point: rearmost, as drawn, foremost | Y 63.5, 61.0, 58.6 at Z 16.4 in | U | — |
| `cabin.layout.hip_rear` | Rear hip point | Y 90.0, Z 20.0 in | U | — |

#### Dash

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `cabin.layout.dash_width` | Dash, end to end | X 27.5 to -27.5 in | U | — |
| `cabin.layout.dash_bottom` | Lower edge of the dash | Y 39.7, Z 24.0 in | U | — |
| `cabin.layout.brow_lip` | Rear lip of each brow | Y 43.0, Z 36.3 in | U | — |
| `cabin.layout.brow_span_lh` | Driver's brow, inner leg to outer end | X 2.9 to 27.5 in | U | — |
| `cabin.layout.brow_span_rh` | Passenger's brow, inner leg to outer end | X -2.9 to -27.5 in | U | — |
| `cabin.layout.cluster_face` | Middle of the gauge panel's face | 14.6, 40.0, 32.5 in | U | — |
| `cabin.layout.cluster_tilt` | Gauge and passenger panels: top leans forward of square | 10 deg | U | — |
| `cabin.layout.cluster_size` | Gauge panel, wide by tall | 21.4 x 6.4 in | C | S7501 |
| `cabin.layout.pod_temp` | Temperature pod center, at the face | 23.4, 40.0, 32.5 in | C | S7501 |
| `cabin.layout.pod_speedo` | Speedometer pod center, at the face | 18.05, 40.0, 32.5 in | C | S7501 |
| `cabin.layout.pod_tach` | Tachometer pod center, at the face | 11.15, 40.0, 32.5 in | C | S7501 |
| `cabin.layout.pod_fuel` | Fuel pod center, at the face | 5.8, 40.0, 32.5 in | C | S7501 |
| `cabin.layout.pod_large` | Speedometer and tachometer pods: bright ring, opening, dial | 6.3, 5.9, 4.4 in across | U | — |
| `cabin.layout.pod_small` | Temperature and fuel pods: bright ring, opening, dial | 3.5, 3.2, 2.6 in across | U | — |
| `cabin.layout.pod_depth` | Dial face behind the panel's face | 3.0 in | U | — |
| `cabin.layout.pivot_temp` | Temperature needle pivot | 23.4, 37.05, 32.0 in | U | — |
| `cabin.layout.pivot_speedo` | Speedometer needle pivot | 18.05, 37.05, 32.0 in | U | — |
| `cabin.layout.pivot_tach` | Tachometer needle pivot | 11.15, 37.05, 32.0 in | U | — |
| `cabin.layout.pivot_fuel` | Fuel needle pivot | 5.8, 37.05, 32.0 in | U | — |
| `cabin.layout.pivot_clock` | Clock hands' pivot | -8.0, 37.55, 32.1 in | U | — |
| `cabin.layout.needle_axis` | Every needle's axis, pointing at the driver | 0, 0.985, 0.174 | U | — |
| `cabin.layout.clock` | Clock pod center, at the face | -8.0, 40.0, 32.5 in | U | — |
| `cabin.layout.clock_size` | Clock pod: bright ring, opening, dial | 4.6, 4.2, 3.6 in across | U | — |
| `cabin.layout.passenger_panel` | Passenger's woodgrain panel | X -3.9 to -25.3, Z 29.4 to 35.6 in | U | — |
| `cabin.layout.louver_center` | Center louver: center; wide by tall | 0, 40.0, 32.3 in; 5.6 x 2.4 in | U | — |
| `cabin.layout.louver_lh` | Driver's round louver: center; across | 24.8, 41.2, 27.0 in; 3.0 in | U | — |
| `cabin.layout.louver_rh` | Passenger's round louver: center; across | -24.5, 41.2, 26.8 in; 3.0 in | U | — |
| `cabin.layout.radio` | Radio face: center; wide by tall | 0, 40.2, 28.7 in; 6.8 x 1.9 in | U | — |
| `cabin.layout.radio_knobs` | Radio knobs, either side of the center | 2.9 in | U | — |
| `cabin.layout.ac_control` | Heater and A/C control face: center; wide by tall | 0, 40.2, 25.8 in; 7.6 x 2.4 in | U | — |
| `cabin.layout.center_bezel` | Bezel round radio and control: wide by tall | 8.6 x 5.8 in | U | — |
| `cabin.layout.glove_door` | Glove box door | X -8.0 to -21.0, Z 24.2 to 28.6, Y 41.0 in | U | — |
| `cabin.layout.glove_hinge` | Glove box door's hinge line, along X | Y 40.2, Z 24.2 in | U | — |
| `cabin.layout.ignition_key` | Ignition key | 8.5, 41.4, 28.0 in | C | S7518 |
| `cabin.layout.light_knob` | Headlight knob | 21.2, 41.6, 27.4 in | U | — |
| `cabin.layout.wiper_knob` | Wiper knob | 18.4, 41.6, 27.2 in | U | — |
| `cabin.layout.lighter` | Cigarette lighter | 6.2, 41.4, 27.4 in | U | — |
| `cabin.layout.speed_dash_switch` | Where the speed control switch sits (drawn by `85-electrical.md`): a pod under the dash's lower edge, right of the center stack, since the louver fills the place above the radio | -6.2, 38.9, 23.6 in | U | — |
| `cabin.layout.speaker` | Speaker under its grille in the pad: center; size | 0, 35.5, 35.6 in; 4 x 10 in | U | — |

#### Steering wheel and column

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `cabin.layout.wheel_center` | Center of the rim's plane | 14.4, 48.0, 30.9 in | U | — |
| `cabin.layout.column_angle` | Column above level | 21.9 deg | U | — |
| `cabin.layout.column_axis` | Wheel and shaft axis, pointing at the driver | 0.058, 0.926, 0.373 | U | — |
| `cabin.layout.rim_section` | Rim thickness | 0.95 in | U | — |
| `cabin.layout.wheel_nut` | Wheel nut, 2.5 in down the axis from the rim's plane | 14.3, 45.7, 30.0 in | U | — |
| `cabin.layout.column_collar` | Upper collar: along Y; across | Y 40.5 to 44.8; 3.4 in | U | — |
| `cabin.layout.column_tube` | Column tube: along Y; across | Y 18.5 to 41.0; 2.3 in | U | — |
| `cabin.layout.column_shaft` | Shaft diameter | 0.75 in | U | — |
| `cabin.layout.column_floor` | Column's center at the floor plate | 12.6, 18.9, 19.2 in | U | — |
| `cabin.layout.column_flange` | Shaft's lower end, where `60-front-end.md` takes over | 12.3, 14.5, 17.4 in | U | — |
| `cabin.layout.column_clamp` | Clamp to the pedal support | 13.5, 33.5, 25.1 in | U | — |
| `cabin.layout.turn_lever` | Turn signal lever: root; tip | 15.8, 44.3, 29.8 in; 22.4, 45.2, 31.2 in | U | — |
| `cabin.layout.turn_lever_swing` | Turn signal lever, each way about the column's axis | 12 deg | U | — |
| `cabin.layout.speed_switch` | Speed control switches: out from the hub's center; long by wide | 3.6 in; 1.6 x 0.6 in | U | — |

#### Pedals

Each pedal turns about a line parallel to X. Pressing is a **negative** turn about +X: the pad goes forward and slightly down.

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `cabin.layout.brake_pivot` | Brake pedal pivot | 12.0, 23.8, 26.4 in | U | — |
| `cabin.layout.brake_pad` | Brake pad center, at rest; wide by tall | 11.8, 28.2, 15.5 in; 3.8 x 2.3 in | U | — |
| `cabin.layout.brake_swing` | Brake pedal, full stroke as animated | -8.5 deg | U | — |
| `cabin.layout.brake_pin` | Push rod pin on the brake pedal | 12.3, 24.9, 23.6 in | U | — |
| `cabin.layout.clutch_pivot` | Clutch pedal pivot | 16.5, 24.5, 27.5 in | U | — |
| `cabin.layout.clutch_pad` | Clutch pad center, at rest; wide by tall | 17.2, 28.2, 15.5 in; 3.3 x 2.3 in | U | — |
| `cabin.layout.clutch_swing` | Clutch pedal, full stroke | -25 deg | U | — |
| `cabin.layout.clutch_free_swing` | Clutch pedal, free travel: the linkage begins to move after this | -4.3 deg | U | — |
| `cabin.layout.clutch_pin` | Rod pin on the clutch pedal, where the clutch linkage starts | 16.8, 25.4, 24.3 in | U | — |
| `cabin.layout.gas_pivot` | Gas pedal pivot | 7.0, 20.5, 20.5 in | U | — |
| `cabin.layout.gas_pad` | Gas pad center, at rest; wide by tall | 8.5, 26.6, 14.0 in; 2.3 x 5.0 in | U | — |
| `cabin.layout.gas_swing` | Gas pedal, idle to wide open | -14 deg | U | — |
| `cabin.layout.pedal_support` | Pedal support bracket | X 10.0 to 18.6, Y 18.9 to 33.5, Z 22.5 to 30.0 in | U | — |

The brake pad is set 6.3 in off the toe board `70-body.md` draws, at the top of Ford's range, and its 8.5 degrees are Ford's 1.75 in at the end of an 11.75 in arm. The clutch stroke (5.5 in at the pad) and the gas stroke (2.2 in) are estimates. The clutch's free travel is 0.94 in at the pad, the middle of Ford's range.

#### Seats, console and the rest

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `cabin.layout.seat_x` | Front seat centers | X 14.5 and -14.5 in | U | — |
| `cabin.layout.seat_width` | Front seat cushion and back, wide | 19.5 in | U | — |
| `cabin.layout.headrest` | Headrest part of the back: wide; top | 11.0 in; Z 41.3 in | U | — |
| `cabin.layout.seat_hinge` | Front seat back pivot | Y 69.0, Z 14.5 in | U | — |
| `cabin.layout.seat_tracks` | Front seat tracks, inner and outer | X 8.8 and 20.4 in | U | — |
| `cabin.layout.seat_studs` | Front seat studs through the floor, front and rear | Y 54.5 and 67.5, Z 8.6 in | U | — |
| `cabin.layout.rear_seat_width` | Rear seat, wide | 47.0 in | U | — |
| `cabin.layout.console` | Console: along Y; wide | Y 35.2 to 68.6; 8.4 in | U | — |
| `cabin.layout.console_plate` | Console top plate, front to rear | Z 19.6 to 18.9 in | U | — |
| `cabin.layout.boot_opening` | Opening in the console plate round the shift lever: center; long by wide | 1.65, 41.95, 19.5 in; 7.1 x 3.3 in | U | — |
| `cabin.layout.boot_floor` | Lower boot on the tunnel: middle of its flange; flange long by wide; hole in it and the carpet, long by wide (round X 1.6) | 1.55, 39.7 in; 5.0 x 3.5 in; 3.6 x 3.0 in | U | — |
| `cabin.layout.shift_lever` | Shift lever as `40-transmission.md` draws it, in neutral: where it passes the carpet; where it passes the console plate; the knob | 1.55, 39.7, 16.8 in; 1.5, 40.9, 19.5 in; 0.7, 46.5, 28.0 in | U | — |
| `cabin.layout.ash_tray` | Console ash tray | Y 48.5 to 52.5, Z 19.0 in | U | — |
| `cabin.layout.armrest` | Console box and padded lid | Y 54.4 to 68.6, top Z 23.0 in | U | — |
| `cabin.layout.armrest_hinge` | Lid's hinge line, along Y, on the left side | X 4.0, Z 22.0 in | U | — |
| `cabin.layout.console_screws` | Console screws, four a side | Y 37, 46, 56, 67 at X 4.6 and -4.6 in | U | — |
| `cabin.layout.belt_outer` | Front belt, outer anchor | X 26.9, Y 70.0, Z 12.0 in | U | — |
| `cabin.layout.belt_inner` | Front belt, inner anchor | X 6.4, Y 71.0, Z 10.7 in | U | — |
| `cabin.layout.belt_roof` | Shoulder belt, roof anchor | X 23.4, Y 77.0, Z 46.0 in | U | — |
| `cabin.layout.belt_rear` | Rear belt anchors, inner and outer | X 6.0 and 20.0, Y 95.0, Z 18.4 in | U | — |
| `cabin.layout.visor` | Sun visors: pivots; long by deep | X 19.0 and -19.0, Y 49.5, Z 46.6 in; 17 x 5.5 in | U | — |
| `cabin.layout.mirror` | Inside mirror: arm's foot; glass center; size | 0, 48.4, 47.4 in; 0, 49.6, 44.8 in; 10 x 2.4 in | U | — |
| `cabin.layout.pillar_lamp` | Courtesy lamps on the rear pillars, inside | X 24.2 and -24.2, Y 97.0, Z 41.0 in | U | — |
| `cabin.layout.window_crank` | Window crank's hub | X 27.8, Y 52.0, Z 24.5 in | U | — |
| `cabin.layout.door_handle` | Inside door handle | X 27.8, Y 60.0, Z 27.0 in | U | — |

#### Needles, hands and other moving parts

Angles on a dial are measured clockwise from straight up, as the driver sees it. Clockwise to the driver is a **negative** turn about the needle axis given above.

| Part | Rest | Full | How it moves | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| Speedometer needle | 0 mph, -130 deg | 120 mph, +130 deg | Even scale: 60 mph is straight up, 10 mph low on the left, 120 low on the right | C | S7501 |
| Tachometer needle | 0 rpm, -120 deg | 8000 rpm, +120 deg | Even scale, 30 deg per 1000 rpm; red above about 6000 | U | — |
| Fuel needle | E, -135 deg | F, +135 deg | Hangs down from its pivot and swings **through the bottom** of the dial: E is low left, F low right, half a tank points straight down | C | S7501 |
| Temperature needle | C, -135 deg | H, +135 deg | Taken to mirror the fuel gauge; normal is near straight down | U | — |
| Clock hands | — | — | Hour, minute and second hands on one pivot | U | — |
| Steering wheel and shaft | Spokes level | 1.87 turns each way | Positive about the column axis is a left turn | A | S7502 |
| Turn signal lever | Level | 12 deg | Positive about the column axis (lever down) is a left turn | U | — |
| Glove box door | Shut | 75 deg | Swings down about its bottom edge | U | — |
| Console lid | Shut | 80 deg | Opens toward the driver's left | U | — |
| Front seat backs | Up | 35 deg | Fold forward about the seat hinge; both also slide 4.9 in with the seat | U | — |

The fuel and temperature gauges work by heat, so their needles creep up over several seconds after the key is turned and sink back when it is off.

#### Curves

One table, in the body file's format: points in order along each curve, joined smoothly. A curve at X = 14.5 is drawn the same at X = -14.5.

| Curve | X | Y | Z | Conf |
| --- | --- | --- | --- | --- |
| `carpet.side` | 18 | 18.9 | 15.8 | U |
| `carpet.side` | 18 | 20.5 | 14.4 | U |
| `carpet.side` | 18 | 24.8 | 10.9 | U |
| `carpet.side` | 18 | 27.5 | 9.7 | U |
| `carpet.side` | 18 | 33 | 8.9 | U |
| `carpet.side` | 18 | 60 | 8.9 | U |
| `carpet.side` | 18 | 74 | 9.3 | U |
| `carpet.side` | 18 | 78 | 13.8 | U |
| `carpet.tunnel` | 0 | 18.9 | 20.3 | U |
| `carpet.tunnel` | 0 | 24 | 19.5 | U |
| `carpet.tunnel` | 0 | 32 | 17.9 | U |
| `carpet.tunnel` | 0 | 46 | 15.9 | U |
| `carpet.tunnel` | 0 | 70 | 15.1 | U |
| `carpet.tunnel` | 0 | 78 | 16.0 | U |
| `dash.front_edge` | 0 | 30.6 | 35.8 | U |
| `dash.front_edge` | 15 | 31.6 | 35.6 | U |
| `dash.front_edge` | 25 | 33.4 | 35.0 | U |
| `dash.front_edge` | 27.5 | 34.8 | 34.6 | U |
| `dash.brow` | 14.2 | 31.6 | 35.6 | U |
| `dash.brow` | 14.2 | 36 | 36.8 | U |
| `dash.brow` | 14.2 | 41 | 37.1 | U |
| `dash.brow` | 14.2 | 42.6 | 36.8 | U |
| `dash.brow` | 14.2 | 43 | 36.3 | U |
| `dash.brow` | 14.2 | 42.4 | 35.6 | U |
| `dash.brow` | 14.2 | 39.5 | 35.6 | U |
| `dash.waist` | 0 | 30.6 | 35.8 | U |
| `dash.waist` | 0 | 34 | 36.4 | U |
| `dash.waist` | 0 | 38 | 36.2 | U |
| `dash.waist` | 0 | 39.6 | 35.5 | U |
| `dash.waist` | 0 | 40 | 34.4 | U |
| `dash.waist` | 0 | 40.1 | 24.1 | U |
| `dash.lower` | 14.2 | 40.5 | 29.3 | U |
| `dash.lower` | 14.2 | 41.4 | 28.9 | U |
| `dash.lower` | 14.2 | 41.6 | 27.8 | U |
| `dash.lower` | 14.2 | 40.8 | 25.2 | U |
| `dash.lower` | 14.2 | 39.7 | 24 | U |
| `dash.lower` | 14.2 | 37.5 | 24.2 | U |
| `seat.cushion` | 14.5 | 51.2 | 12.6 | U |
| `seat.cushion` | 14.5 | 50.6 | 15 | U |
| `seat.cushion` | 14.5 | 51.4 | 17.4 | U |
| `seat.cushion` | 14.5 | 53.5 | 18.2 | U |
| `seat.cushion` | 14.5 | 58 | 17.4 | U |
| `seat.cushion` | 14.5 | 63 | 16 | U |
| `seat.cushion` | 14.5 | 66.5 | 15.2 | U |
| `seat.back` | 14.5 | 66.2 | 15.4 | U |
| `seat.back` | 14.5 | 67.6 | 20 | U |
| `seat.back` | 14.5 | 69.8 | 27 | U |
| `seat.back` | 14.5 | 72.2 | 33.5 | U |
| `seat.back` | 14.5 | 74.6 | 37.5 | U |
| `seat.back` | 14.5 | 76.2 | 40.4 | U |
| `seat.back` | 14.5 | 77.4 | 41.3 | U |
| `seat.back` | 14.5 | 78.6 | 40.5 | U |
| `seat.back` | 14.5 | 77.4 | 36 | U |
| `seat.back` | 14.5 | 75.2 | 28 | U |
| `seat.back` | 14.5 | 72.6 | 19 | U |
| `seat.back` | 14.5 | 70.6 | 14 | U |
| `rear_seat.cushion` | 14.5 | 77.8 | 14.4 | U |
| `rear_seat.cushion` | 14.5 | 77.2 | 17.5 | U |
| `rear_seat.cushion` | 14.5 | 78.4 | 19.4 | U |
| `rear_seat.cushion` | 14.5 | 84 | 19.4 | U |
| `rear_seat.cushion` | 14.5 | 93.5 | 18.6 | U |
| `rear_seat.back` | 14.5 | 93.2 | 18.4 | U |
| `rear_seat.back` | 14.5 | 95.5 | 23.5 | U |
| `rear_seat.back` | 14.5 | 98.5 | 29.5 | U |
| `rear_seat.back` | 14.5 | 101 | 33.6 | U |
| `rear_seat.back` | 14.5 | 102.5 | 34.2 | U |
| `rear_seat.back` | 14.5 | 104 | 33 | U |
| `rear_seat.back` | 14.5 | 101.5 | 24 | U |
| `rear_seat.back` | 14.5 | 99.8 | 21 | U |
| `console.top` | 0 | 35.2 | 17.9 | U |
| `console.top` | 0 | 36.5 | 19.2 | U |
| `console.top` | 0 | 38 | 19.6 | U |
| `console.top` | 0 | 54 | 18.9 | U |
| `console.top` | 0 | 54.4 | 22.4 | U |
| `console.top` | 0 | 56 | 23 | U |
| `console.top` | 0 | 67.5 | 22.6 | U |
| `console.top` | 0 | 68.6 | 20.5 | U |
| `console.top` | 0 | 68.6 | 15.4 | U |
| `door_panel.section` | 28.6 | 62 | 15 | U |
| `door_panel.section` | 28.2 | 62 | 18.5 | U |
| `door_panel.section` | 28 | 62 | 22.4 | U |
| `door_panel.section` | 25.4 | 62 | 23.2 | U |
| `door_panel.section` | 25.2 | 62 | 25.2 | U |
| `door_panel.section` | 27.8 | 62 | 26.2 | U |
| `door_panel.section` | 28 | 62 | 31.5 | U |
| `door_panel.section` | 28.8 | 62 | 33.4 | U |
| `headliner.center` | 0 | 47.8 | 47.6 | U |
| `headliner.center` | 0 | 52 | 48.7 | U |
| `headliner.center` | 0 | 60 | 49.3 | U |
| `headliner.center` | 0 | 70 | 49.2 | U |
| `headliner.center` | 0 | 80 | 48.5 | U |
| `headliner.center` | 0 | 92.5 | 46.6 | U |
| `headliner.edge` | 22.3 | 50.5 | 46.1 | U |
| `headliner.edge` | 23.5 | 60 | 46.6 | U |
| `headliner.edge` | 23.7 | 70 | 46.4 | U |
| `headliner.edge` | 23.7 | 80 | 45.6 | U |
| `headliner.edge` | 23.2 | 95 | 42.4 | U |
| `headliner.edge` | 22.8 | 105 | 39.8 | U |
| `tray.outline` | 0 | 102.5 | 34.2 | U |
| `tray.outline` | 25 | 102.5 | 34.2 | U |
| `tray.outline` | 21.5 | 119.4 | 37.2 | U |
| `tray.outline` | 0 | 120.3 | 37.8 | U |

| Name | What it draws |
| --- | --- |
| `carpet.side` | Top of the carpet, 18 in either side of the centerline: 0.32 in over the floor in `70-body.md`; it runs out to X 26 and up the sill to Z 14.6 |
| `carpet.tunnel` | Top of the carpet on the tunnel's crown, over the tunnel in `70-body.md` |
| `dash.front_edge` | Where the pad meets the windshield, left half |
| `dash.brow` | Section through either brow: windshield, over the top, round the lip, under to the gauge panel's top edge |
| `dash.waist` | Section on the centerline: pad, then straight down past louver, radio and control |
| `dash.lower` | Section below either panel: the rolled lower edge and its underside |
| `seat.cushion`, `seat.back` | Section through the middle of a front seat, seat drawn at the middle of its travel |
| `rear_seat.cushion`, `rear_seat.back` | Section through either rear place; between them the cushion rises 1.5 in over the tunnel |
| `console.top` | Upper outline on the centerline, front to rear; the base drops from it to the carpet |
| `door_panel.section` | Face of the door panel at Y 62: carpet strip, armrest, woodgrain insert, top rail |
| `headliner.center`, `headliner.edge` | Headliner on the centerline and above the side glass |
| `tray.outline` | Package tray, left half |

#### How it looks

**Dash.** A padded black top with two hooded brows, one in front of each seat, and a lower smooth saddle between them (S7506). Perforated speaker holes in the top of the saddle, near the glass. Each brow throws a deep shade over its panel. The driver's panel is dark woodgrain with four deep round wells; each well has a thin bright ring at its mouth and flat black walls down to the dial. The two large wells stand either side of the steering column, and the panel is notched at the bottom middle to clear it. The passenger's panel matches, with the clock in a fifth well at its inboard end and a small bright badge low at its outboard end. Between the brows, top to bottom: louver (one frame, two sections, six vanes), radio, climate control, in a black bezel with a slim trim cap down each side. Below the panels a rolled black edge; the glove box door sits in it on the right, the key and knobs on the left.

**Dials.** Black, white figures, white needles with a black hub. *Speedometer*: 120 in tens, the odometer window at the bottom. *Tachometer*: 0 to 8 and "RPM x 1000"; the blue high beam lamp at the top of the face, and along the bottom, left to right, BRAKE, OIL and ALT, red when lit. *Temperature*: TEMP, with the green left turn arrow on its left edge. *Fuel*: FUEL at the top, E low left, F low right, with the right turn arrow on its right edge. Drive all the lamps as separate small parts.

**Steering wheel.** 16 in, black rim with a woodgrain inlay, three flat brushed spokes: two level and one straight down. A soft rubber strip runs round the inside of the rim: that is the horn. A black pad covers hub and spokes, with a small round emblem in the middle. The speed control switches are two black rockers standing beside the pad: ON and OFF on the left spoke, SET-ACCEL over COAST on the right.

**Column.** Painted satin black, smooth, one straight tube; a wider collar at the top with the chrome turn signal lever on the left and a small hazard knob on the right. Nothing for the key. A two-piece cover closes the collar from below.

**Pedals.** Black arms hung from a bracket behind the dash. From the left: clutch, then the column, then brake, then gas. Ribbed rubber pads; the gas pad is a long black plastic plate hinged to its arm.

**Seats.** High-back buckets, one piece from cushion to headrest, the headrest only a narrowing of the back. Seven or so fluted panels run fore and aft up the middle of cushion and back, with smooth bolsters and piping along the edges. A hard black shell closes the back, and a hinge cover hides each side's hinge, with a chrome release on the outer one. The rear seat is a bench shaped like two buckets, fluted to match; it does not fold.

**Console.** A slim molded black box on the tunnel, not joined to the dash. A woodgrain plate with a bright edge on top; the shift boot comes up through its front, a lidded ash tray slides at its rear, and behind that the box steps up into a padded armrest lid between the seats.

**Doors.** Molded black panels from the glass to the sill. A woodgrain strip with a bright edge and a small running pony across the upper half, a pull cup at its lower front corner, the padded armrest under it, the window crank ahead, the inside handle above the armrest, a small rectangular courtesy lamp low at the rear, and a strip of carpet along the bottom. Chrome lock button at the rear of the sill.

**The rest.** Black cut-pile carpet, black headliner stretched on hidden bows, bright ribbed sill plates, black plastic kick panels, molded quarter trim with a round lamp on each rear pillar, and a flat black tray under the rear glass.

#### What must line up with other sections

| With | What |
| --- | --- |
| `40-transmission.md` | The lever, knob and their figures are that section's. Its sweep from first to fourth and over to reverse passes X 1.0 to 2.4, Y 38.7 to 40.7 at the carpet and X 0.9 to 2.5, Y 38.8 to 45.1 at the console plate: the holes above clear it, and the boots are shaped round it in neutral |
| `60-front-end.md` | The column runs straight from that section's flexible coupling (`cabin.layout.column_flange`) up to the wheel, leaning 2.1 in toward the middle of the car on the way down |
| `70-body.md` | The carpet lies on that file's floor and tunnel; the sill plates, kick panels, door panels, quarter trim and headliner stand on its sills, pillars, doors and roof |
| `80-chassis.md` | Push rod on `cabin.layout.brake_pin`; clutch rod on `cabin.layout.clutch_pin` |
| `85-electrical.md` | Its ignition, headlight and wiper switches go straight ahead (toward -Y) of the key and knobs above; its brake light switch goes on the brake pin. The turn signal switch is drawn here (`cabin.column.turn_switch`) |

### Part tree

```parttree
cabin | Interior | - | asset:mustang_interior
  cabin.wheel | Steering wheel | -
    cabin.wheel.rim | Rim and hub | woodgrain
    cabin.wheel.spokes | Spokes | paint_argent
    cabin.wheel.rim_blow | Rim-blow horn switch, in the rim | rubber_black
    cabin.wheel.pad | Steering wheel pad | leather_black
    cabin.wheel.emblem | Steering wheel emblem | chrome
    cabin.wheel.speed_switch_{lh,rh} | Speed control switch, {on and off,set and coast} | plastic_black
    cabin.wheel.cancel_cam | Turn signal canceling cam | plastic_natural
  cabin.column | Steering column | -
    cabin.column.tube | Column tube | paint_satin_black
    cabin.column.shaft | Steering shaft | steel_machined
    cabin.column.upper_bearing | Upper bearing | steel_machined
    cabin.column.bearing_sleeve | Bearing centering sleeve | plastic_natural
    cabin.column.bearing_spring | Upper bearing spring | steel_machined
    cabin.column.bearing_insulator | Upper bearing insulator | rubber_black
    cabin.column.lower_bearing | Lower bearing | steel_machined
    cabin.column.turn_switch | Turn signal switch | plastic_natural
    cabin.column.turn_lever | Turn signal lever, with the speed control button | chrome | threaded
    cabin.column.flasher_knob | Hazard flasher knob | plastic_black
    cabin.column.shroud | Column lower cover | paint_satin_black
    cabin.column.floor_seal | Column floor seal | rubber_black | gasket
    cabin.column.floor_plate | Column floor plate | paint_satin_black
  cabin.pedals | Pedals | -
    cabin.pedals.support | Pedal support bracket | paint_satin_black
    cabin.pedals.brace | Pedal support center brace | paint_satin_black
    cabin.pedals.brake | Brake pedal | paint_satin_black
      cabin.pedals.brake.pad | Brake pedal pad | rubber_black
    cabin.pedals.brake_shaft | Brake pedal shaft bolt | zinc_plated
    cabin.pedals.brake_spacer | Brake pedal shaft sleeve | steel_machined
    cabin.pedals.brake_bushing_{lh,rh} | Brake pedal bushing, {left,right} | plastic_natural
    cabin.pedals.wave_washer | Wave washer | steel_machined
    cabin.pedals.clutch | Clutch pedal and its shaft | paint_satin_black
      cabin.pedals.clutch.pad | Clutch pedal pad | rubber_black
    cabin.pedals.clutch_bushing_{lh,rh} | Clutch pedal bushing, {left,right} | plastic_natural
    cabin.pedals.assist_spring | Clutch assist spring | steel_machined
    cabin.pedals.assist_bracket | Clutch assist spring bracket | paint_satin_black
    cabin.pedals.clutch_bumper | Clutch pedal bumper | rubber_black
    cabin.pedals.gas | Gas pedal arm | paint_satin_black
      cabin.pedals.gas.pad | Gas pedal pad | plastic_black
    cabin.pedals.gas_bracket | Gas pedal mount | paint_satin_black
  cabin.dash | Dash | -
    cabin.dash.frame | Dash frame | paint_satin_black
    cabin.dash.pad | Dash pad | leather_black
    cabin.dash.cluster_bezel | Gauge panel, woodgrain | woodgrain
    cabin.dash.side_trim_{lh,rh} | {Left,Right} dash end trim | plastic_black
    cabin.dash.lower_trim | Lower dash trim | plastic_black
    cabin.dash.cluster | Instrument cluster | -
      cabin.dash.cluster.housing | Cluster housing | plastic_black
      cabin.dash.cluster.circuit | Printed circuit | copper
      cabin.dash.cluster.lens | Cluster lenses | lens_clear
      cabin.dash.cluster.temp | Temperature gauge | gauge_face
        cabin.dash.cluster.temp.needle | Temperature needle | gauge_white
      cabin.dash.cluster.speedometer | Speedometer | gauge_face
        cabin.dash.cluster.speedometer.needle | Speedometer needle | gauge_white
        cabin.dash.cluster.speedometer.odometer | Odometer drums | gauge_white
      cabin.dash.cluster.tachometer | Tachometer | gauge_face
        cabin.dash.cluster.tachometer.needle | Tachometer needle | gauge_white
      cabin.dash.cluster.fuel | Fuel gauge | gauge_face
        cabin.dash.cluster.fuel.needle | Fuel needle | gauge_white
      cabin.dash.cluster.lamp_brake | BRAKE lamp | lens_red
      cabin.dash.cluster.lamp_oil | OIL lamp | lens_red
      cabin.dash.cluster.lamp_alt | ALT lamp | lens_red
      cabin.dash.cluster.lamp_high_beam | High beam lamp | lens_clear
      cabin.dash.cluster.lamp_turn_{lh,rh} | {Left,Right} turn signal arrow | lens_clear
    cabin.dash.passenger_panel | Passenger's dash panel, woodgrain | woodgrain
    cabin.dash.badge | Passenger's dash badge | chrome
    cabin.dash.clock | Clock | gauge_face
      cabin.dash.clock.hour_hand | Clock hour hand | gauge_white
      cabin.dash.clock.minute_hand | Clock minute hand | gauge_white
      cabin.dash.clock.second_hand | Clock second hand | gauge_white
    cabin.dash.center_bezel | Radio and climate control bezel | paint_satin_black
    cabin.dash.radio_cap_{lh,rh} | {Left,Right} trim cap beside the radio | plastic_black
    cabin.dash.radio | AM radio | plastic_black | unit
    cabin.dash.speaker | Dash speaker | paint_satin_black | unit
    cabin.dash.ac_control | Heater and A/C control | plastic_black
      cabin.dash.ac_control.face | Control face | lens_clear
      cabin.dash.ac_control.lever | Temperature lever | chrome
    cabin.dash.louver_center | Center air louver | plastic_black
    cabin.dash.louver_{lh,rh} | {Left,Right} round air louver | plastic_black
    cabin.dash.vent_knob | Fresh air vent knob | chrome
    cabin.dash.light_knob | Headlight knob | chrome
    cabin.dash.wiper_knob | Wiper knob | chrome
    cabin.dash.ignition_bezel | Ignition switch bezel and key | chrome
    cabin.dash.lighter | Cigarette lighter | chrome
    cabin.dash.glove_door | Glove box door | plastic_black
    cabin.dash.glove_box | Glove box liner | plastic_black
    cabin.dash.glove_latch | Glove box latch | chrome
    cabin.dash.glove_catch | Glove box catch | zinc_plated
    cabin.dash.glove_cable | Glove box door cable | steel_machined
  cabin.seat_{lh,rh} | {Left,Right} front seat | -
    cabin.seat_{lh,rh}.cushion | Seat cushion | leather_black
    cabin.seat_{lh,rh}.back | High back | leather_black
    cabin.seat_{lh,rh}.back_panel | Seat back shell | plastic_black
    cabin.seat_{lh,rh}.hinge_cover | Seat hinge covers | plastic_black
    cabin.seat_{lh,rh}.release | Seat back release | chrome
    cabin.seat_{lh,rh}.stop | Seat back stops | zinc_plated
    cabin.seat_{lh,rh}.tracks | Seat tracks and slide lever | zinc_plated
    cabin.seat_{lh,rh}.floor_plugs | Floor pan plugs over the seat nuts | rubber_black
  cabin.rear_seat | Rear seat | -
    cabin.rear_seat.cushion | Rear seat cushion | leather_black
    cabin.rear_seat.back | Rear seat back | leather_black
  cabin.belt_front_{lh,rh} | {Left,Right} front seat belt | plastic_black
  cabin.belt_shoulder_{lh,rh} | {Left,Right} shoulder belt | plastic_black
  cabin.belt_rear_{lh,rh} | {Left,Right} rear seat belt | plastic_black
  cabin.console | Console | -
    cabin.console.base | Console base | plastic_black
    cabin.console.trim_plate | Console top plate | woodgrain
    cabin.console.ash_tray | Ash tray | chrome
    cabin.console.box | Console box liner | plastic_black
    cabin.console.lid | Padded armrest lid | leather_black
  cabin.shift_boot | Shift boot, upper and lower | rubber_black
  cabin.carpet | Carpet | carpet_black
  cabin.scuff_plate_{lh,rh} | {Left,Right} door sill plate | chrome
  cabin.kick_panel_{lh,rh} | {Left,Right} kick panel | plastic_black
  cabin.door_panel_{lh,rh} | {Left,Right} door panel | -
    cabin.door_panel_{lh,rh}.panel | Panel | plastic_black
    cabin.door_panel_{lh,rh}.insert | Woodgrain insert | woodgrain
    cabin.door_panel_{lh,rh}.emblem | Running pony emblem | chrome
    cabin.door_panel_{lh,rh}.armrest | Armrest | leather_black
    cabin.door_panel_{lh,rh}.rail | Upper door rail | paint_satin_black
    cabin.door_panel_{lh,rh}.crank | Window crank | chrome
    cabin.door_panel_{lh,rh}.handle | Inside door handle | chrome
    cabin.door_panel_{lh,rh}.lamp | Door courtesy lamp | lens_white
    cabin.door_panel_{lh,rh}.lock_button | Lock button | chrome | threaded
  cabin.quarter_trim_{lh,rh} | {Left,Right} rear quarter trim | plastic_black
  cabin.quarter_bracket_{lh,rh} | {Left,Right} quarter trim brackets | zinc_plated
  cabin.pillar_lamp_{lh,rh} | {Left,Right} rear pillar lamp | lens_white
  cabin.package_tray | Package tray | plastic_black
  cabin.headliner | Headliner | leather_black
  cabin.header_moulding | Windshield header moulding, inside | paint_satin_black
  cabin.headliner_retainer_{lh,rh} | {Left,Right} headliner retainer, rear pillar | zinc_plated
  cabin.headliner_strip | Headliner tack strip, rear | steel_stamped
  cabin.visors | Sun visors | leather_black
  cabin.mirror | Inside mirror | chrome
```

### Fasteners

Most counts here are from hardware kits sold by National Parts Depot, nearly all made by AMK to Ford's assembly manuals (S7519). Such a kit prints how many pieces it holds and which part they hold. A kit for both sides is split evenly, and the note says so. Where the pieces plainly cannot all be screws, the row stays `TBD` and the note gives the figure.

#### Steering wheel and column

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `cabin.wheel.nut` | Steering wheel nut | 1 | Ford 382412-S; thread not published | 20–30 ft-lb | single | B | S7503 S7519 | 1967 manual. Two drops of thread locker on the threads. An owner's guide gives a 15/16 in socket for an earlier car. |
| `cabin.wheel.pad.screw` | Steering wheel pad screws, from behind the spokes | 6 | Not published | No published torque (screw) | any | B | S7519 | The kit covers both joints, outer pad to inner pad and inner pad to spokes, without saying how many each. |
| `cabin.wheel.rim_blow.screw` | Rim-blow switch wire screws | TBD | Not published | No published torque (screw) | any | U | — | The switch's leads end in eyelets. |
| `cabin.wheel.speed_switch_{lh,rh}.screw` | {Left,Right} speed control switch screws | TBD | Not published | No published torque (screw) | any | U | — | A big-car part on this wheel. |
| `cabin.column.turn_switch.screw` | Turn signal switch screws | 3 | Ford 379203-S2; thread not published | No published torque (screw) | any | B | S7519 | |
| `cabin.column.shroud.screw` | Column lower cover screws | 2 | Not published | No published torque (screw) | any | B | S7519 | |
| `cabin.column.nut` | Column clamp nuts, at the pedal support | 2 | Not published | 9–13 ft-lb | any | B | S7503 S7516 | 1967 count and torque. The 1969 manual confirms studs. |
| `cabin.column.floor_plate.screw` | Column floor plate screws | 4 | Not published | No published torque (screw) | any | B | S7503 S7519 | 1967 manual and a kit agree. |

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `cabin.column.turn_lever` | Not published | No published torque | U | — | Taken to screw into the switch. With the speed control button a wire runs out of it: free that first. |
| `cabin.door_panel_{lh,rh}.lock_button` | Not published | No published torque | U | — | By hand. |

#### Pedals

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `cabin.pedals.support.cowl_screw` | Pedal support to the inner cowl bracket, top | 1 | Not published | Standard Grade 5/8 fastener torque by diameter | single | A | S7516 | Ford's 1968 table gives 9–13 ft-lb for "pedal support to instrument panel" (S7517) without saying which of these joints it means. |
| `cabin.pedals.support.brace_screw` | Pedal support to the upper cowl brace | 2 | Not published | Standard Grade 5/8 fastener torque by diameter | any | A | S7516 | See the row above. |
| `cabin.pedals.support.dash_screw` | Pedal support to the firewall, sheet metal screws | 2 | Not published | No published torque (tapping screw) | any | A | S7516 | The booster's stud nuts, which also hold the bracket, are in `80-chassis.md`. |
| `cabin.pedals.brace.screw` | Pedal support center brace screws | 3 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S7519 | |
| `cabin.pedals.brake_shaft.nut` | Brake pedal shaft lock nut | 1 | Not published | Standard Grade 5/8 fastener torque by diameter | single | A | S7516 S7519 | The bolt goes through the assist spring bracket as well; that bracket's two bolts are 12–17 ft-lb in 1967 (S7503). |
| `cabin.pedals.assist_bracket.bolt` | Assist spring bracket lower bolt | 1 | Not published | 12–17 ft-lb | single | B | S7516 S7503 | Count read off Ford's 1969 power brake figure: the upper bolt is the brake pedal's shaft. |
| `cabin.pedals.clutch.clip` | Clutch pedal shaft clip | 1 | Spring clip | No published torque | single | A | S7516 | |
| `cabin.pedals.gas_bracket.screw` | Gas pedal mount to firewall | 3 | Not published | No published torque (screw) | any | C | S7519 | A 1969 kit for the accelerator bellcrank; which engines is not stated. |

#### Dash

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `cabin.dash.pad.screw` | Dash pad screws | 11 | Not published | No published torque (screw) | any | B | S7519 S7524 | Owners account for all eleven: three along the windshield, three under each brow, two above the radio. A second kit maker sells 16. |
| `cabin.dash.cluster_bezel.screw` | Gauge panel screws, round its edge | 5 | Not published | No published torque (screw) | any | C | S7501 | A kit for this panel and its neighbors has 18 pieces (S7519). |
| `cabin.dash.cluster.screw` | Instrument cluster screws | 4 | Not published | No published torque (screw) | any | C | S7501 | One low at each side, two on top. The top two are also the cluster's grounds. |
| `cabin.dash.cluster.{temp,fuel}.nut` | {Temperature,Fuel} gauge nuts | 2 | Not published | No published torque | any | C | S7501 | One on each post, at the back. They carry the current. |
| `cabin.dash.cluster.{speedometer,tachometer}.screw` | {Speedometer,Tachometer} screws | TBD | Not published | No published torque (screw) | any | U | — | |
| `cabin.dash.cluster.lens.screw` | Cluster lens screws | TBD | Not published | No published torque (screw) | any | U | — | |
| `cabin.dash.passenger_panel.screw` | Passenger's dash panel screws | 14 | Not published | No published torque (screw) | any | B | S7519 | Owners say it is screwed to the pad from behind and lifts off with it (S7524). |
| `cabin.dash.clock.screw` | Clock screws | TBD | Not published | No published torque (screw) | any | U | — | |
| `cabin.dash.center_bezel.nut` | Radio and climate control bezel nuts, behind its lower edge | 2 | Not published | No published torque | any | B | S7519 S7524 | Kit of two; owners describe studs with nuts. |
| `cabin.dash.radio_cap_{lh,rh}.screw` | {Left,Right} radio trim cap screw, at the bottom | 1 | Not published | No published torque (screw) | single | C | S7524 | A kit for both has four pieces (S7519). |
| `cabin.dash.side_trim_{lh,rh}.screw` | {Left,Right} dash end trim screws | 4 | Not published | No published torque (screw) | any | B | S7519 | Kit of eight for both. |
| `cabin.dash.lower_trim.screw` | Lower dash trim screws | TBD | Not published | No published torque (screw) | any | U | — | |
| `cabin.dash.radio.nut` | Radio nuts and brace bolt | TBD | Not published | No published torque | any | U | — | |
| `cabin.dash.ac_control.screw` | Heater and A/C control screws | 6 | Not published | No published torque (screw) | any | C | S7523 | A six-piece kit, "heater control to dash"; whether the A/C control matches is not stated. |
| `cabin.dash.speaker.nut` | Speaker nuts | TBD | Not published | No published torque | any | U | — | An eight-piece kit (S7519), too many for screws alone. |
| `cabin.dash.louver_center.nut` | Center louver nuts | 2 | Speed nut | No published torque | any | C | S7524 S7518 | Owners' count; the A/C maker's drawing shows two mounting holes. |
| `cabin.dash.louver_{lh,rh}.nut` | {Left,Right} round louver fasteners | TBD | Not published | No published torque | any | U | — | |
| `cabin.dash.glove_box.screw` | Glove box liner screws | 5 | Not published | No published torque (screw) | any | B | S7519 | |
| `cabin.dash.glove_door.hinge_screw` | Glove box door hinge screws | 4 | Not published | No published torque (screw) | any | B | S7519 | Hinge to dash. |
| `cabin.dash.glove_latch.screw` | Glove box latch screws | 2 | Not published | No published torque (screw) | any | B | S7519 | |
| `cabin.dash.glove_catch.screw` | Glove box catch screws | 2 | Not published | No published torque (screw) | any | B | S7519 | Listed for 1969; the page's own text says 1970–73. |
| `cabin.dash.glove_cable.screw` | Glove box cable screws | TBD | Not published | No published torque (screw) | any | U | — | A four-piece kit of screws and wave washers (S7519). |
| `cabin.dash.frame.bolt` | Dash frame to body bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | Only seen with the pad off. An owner calls them 5/16 without saying whether that is the thread or the wrench (S7524). |

#### Seats and belts

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `cabin.seat_{lh,rh}.nut` | {Left,Right} front seat nuts, from under the car | 4 | Ford 378643-S2 nut and washer; thread not published | Standard Grade 5/8 fastener torque by diameter | any | B | S7503 S7508 S7519 | Kits for one seat and for both agree. Each is behind a plug in the floor. |
| `cabin.seat_{lh,rh}.tracks.screw` | {Left,Right} seat track to seat screws | 4 | Ford 379874-S; thread not published | Standard Grade 5/8 fastener torque by diameter | any | B | S7508 | A set of four; taken as one seat's. |
| `cabin.seat_{lh,rh}.hinge_cover.screw` | {Left,Right} seat hinge cover screws | 7 | Not published | No published torque (screw) | any | B | S7519 | Kit of 14 for both seats. Seven a seat does not split evenly between the two covers. |
| `cabin.seat_{lh,rh}.stop.screw` | {Left,Right} seat back stop screws | 4 | Ford 51786-S9; thread not published | No published torque (screw) | any | B | S7519 | Kit of eight for both seats. |
| `cabin.seat_{lh,rh}.back_panel.clip` | {Left,Right} seat back shell clips | 6 | Wire retainer | No published torque (trim clip) | any | B | S7519 | Kit of 12 for both seats. |
| `cabin.seat_{lh,rh}.back.bolt` | {Left,Right} seat back hinge bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | |
| `cabin.rear_seat.back.screw` | Rear seat back screws, along the bottom | 4 | Not published | No published torque (screw) | any | B | S7503 S7519 | Disputed: four in Ford's 1967 fastback text, and a 1968 kit has four; the 1969–73 kit has eight pieces. |
| `cabin.belt_front_{lh,rh}.bolt` | {Left,Right} front seat belt bolts, one at each end | 2 | Torx T50; thread not published | Standard Grade 5/8 fastener torque by diameter | any | B | S7503 S7519 | No Ford torque was found for any belt bolt. **Safety part: find one before relying on the standard table.** |
| `cabin.belt_rear_{lh,rh}.bolt` | {Left,Right} rear seat belt bolts, one at each end | 2 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S7503 | As above. The kit has eight pieces. |
| `cabin.belt_shoulder_{lh,rh}.bolt` | {Left,Right} shoulder belt bolt, at the roof | 1 | Torx; thread not published | Standard Grade 5/8 fastener torque by diameter | single | B | S7503 S7519 | As above. With a spacer, into a nut fixed in the roof rail. |

#### Console, doors and trim

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `cabin.console.screw` | Console to floor screws | 8 | Ford 55931-S8, pan head | No published torque (screw) | any | B | S7519 | With a wax sealer. Another seller's 1969–73 set has ten (S7507). |
| `cabin.console.box.screw` | Console box liner screws | 6 | Not published | No published torque (screw) | any | B | S7519 | Three a side. The three on the left also hold the lid's hinge. |
| `cabin.console.lid.screw` | Armrest lid to hinge screws | 3 | Not published | No published torque (screw) | any | B | S7519 | |
| `cabin.console.ash_tray.screw` | Ash tray screws | 2 | Not published | No published torque (screw) | any | B | S7519 | |
| `cabin.console.trim_plate.screw` | Console top plate screws | TBD | Not published | No published torque (screw) | any | U | — | |
| `cabin.shift_boot.screw` | Shift boot to floor screws | 4 | Not published | No published torque (screw) | any | B | S7519 | |
| `cabin.door_panel_{lh,rh}.clip` | {Left,Right} door panel clips | 15 | Push clip | No published torque (trim clip) | any | B | S7519 | Deluxe set of 30, taken as both doors. The standard panel's set is 20. |
| `cabin.door_panel_{lh,rh}.armrest.screw` | {Left,Right} armrest screws | 4 | Ford 374117-S2; thread not published | No published torque (screw) | any | B | S7519 | Deluxe kit of eight for both. |
| `cabin.door_panel_{lh,rh}.rail.screw` | {Left,Right} upper door rail screws | 4 | Not published | No published torque (screw) | any | B | S7519 | Kit of eight for both. |
| `cabin.door_panel_{lh,rh}.crank.screw` | {Left,Right} window crank screw | 1 | #8-32 x 5/8 in Phillips oval head | No published torque (screw) | single | B | S7503 S7519 | |
| `cabin.door_panel_{lh,rh}.handle.screw` | {Left,Right} inside handle screw | 1 | Not published | No published torque (screw) | single | B | S7503 S7519 | |
| `cabin.door_panel_{lh,rh}.lamp.screw` | {Left,Right} door lamp screws | 2 | Not published | No published torque (screw) | any | B | S7519 | Kit of four for both. |
| `cabin.scuff_plate_{lh,rh}.screw` | {Left,Right} sill plate screws | 4 | Not published | No published torque (screw) | any | B | S7519 | Kit of eight for both. |
| `cabin.kick_panel_{lh,rh}.screw` | {Left,Right} kick panel screws | 2 | Not published | No published torque (screw) | any | B | S7519 | Kit of four for both. |
| `cabin.visors.screw` | Sun visor bracket screws | 7 | Ford 55934-S9 and 55930-S9; threads not published | No published torque (screw) | any | B | S7519 | Side and center brackets together, fastback and coupe. |
| `cabin.mirror.screw` | Inside mirror screws | 2 | Not published | No published torque (screw) | any | B | S7519 | |
| `cabin.header_moulding.screw` | Windshield header moulding screws | 4 | Not published | No published torque (screw) | any | B | S7519 | |
| `cabin.headliner_retainer_{lh,rh}.screw` | {Left,Right} headliner retainer screws, rear pillar | 3 | Not published | No published torque (screw) | any | B | S7519 | Kit of six for both. |
| `cabin.headliner_strip.screw` | Headliner tack strip screws | 6 | Pan head | No published torque (screw) | any | C | S7523 | |
| `cabin.quarter_bracket_{lh,rh}.screw` | {Left,Right} quarter trim bracket screws | 12 | Phillips pan head | No published torque (screw) | any | C | S7523 | Fastback set of 24 for both. |
| `cabin.quarter_trim_{lh,rh}.screw` | {Left,Right} quarter trim panel screws | TBD | Not published | No published torque (screw) | any | U | — | Fastback sets for both sides hold 16 or 40 pieces (S7523). |
| `cabin.pillar_lamp_{lh,rh}.screw` | {Left,Right} rear pillar lamp screws | TBD | Not published | No published torque (screw) | any | U | — | |
| `cabin.package_tray.screw` | Package tray fasteners | 13 | Not published | No published torque (screw) | any | B | S7519 | |

No group is order-dependent. The rear seat cushion, carpet and headliner have no fasteners of their own: the cushion lifts out, the carpet is held by the sill plates and whatever stands on it, and the headliner hangs on bows and is glued at its edges.

### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `cabin.wheel` | `cabin.wheel.pad` | `cabin.wheel.rim_blow cabin.wheel.emblem cabin.wheel.speed_switch_lh cabin.wheel.speed_switch_rh` | The pad covers the nut | B | S7503 |
| `cabin.wheel.emblem` | `cabin.wheel.pad` | — | Set in the pad | U | — |
| `cabin.column.turn_switch` | `cabin.wheel cabin.column.turn_lever cabin.column.shroud elec.c10` | `cabin.column.flasher_knob` | Under the wheel; its plug is on the column below the dash | B | S7503 |
| `cabin.column.upper_bearing` | `cabin.wheel cabin.column.bearing_spring cabin.column.bearing_sleeve cabin.column.turn_switch` | — | Top of the column, under the switch | B | S7503 |
| `cabin.column` | `cabin.wheel cabin.column.floor_plate.screw elec.c10 elec.c22 steering.flex_coupling.shaft_bolt` | — | The column draws back into the cabin, off the flange coupling under the hood, with two plugs undone | B | S7503 |
| `cabin.pedals.support` | `cabin.column cabin.pedals.brace brakes.booster.nut brakes.push_rod.clip elec.brake_switch clutch.upper_rod.clip cruise.hose_dump` | `cabin.pedals.brake cabin.pedals.clutch cabin.pedals.brake_shaft cabin.pedals.brake_spacer cabin.pedals.brake_bushing_lh cabin.pedals.brake_bushing_rh cabin.pedals.wave_washer cabin.pedals.clutch_bushing_lh cabin.pedals.clutch_bushing_rh cabin.pedals.assist_spring cabin.pedals.assist_bracket cabin.pedals.clutch_bumper brakes.pin_spacer_inner brakes.pin_spacer_outer cruise.dump_valve` | Ford takes the pedals out on their bracket; the column is in the way and shares its studs, the booster's nuts hold it too, and both pedals' rods are unhooked | A | S7516 |
| `cabin.pedals.brake` | `cabin.pedals.brake_shaft brakes.push_rod.clip elec.brake_switch` | `cabin.pedals.brake_spacer cabin.pedals.brake_bushing_lh cabin.pedals.brake_bushing_rh cabin.pedals.wave_washer brakes.pin_spacer_inner brakes.pin_spacer_outer` | The pedal hangs on its shaft, with the push rod and switch on its pin | A | S7516 |
| `cabin.pedals.clutch` | `cabin.pedals.assist_spring clutch.upper_rod.clip` | `cabin.pedals.clutch_bushing_lh cabin.pedals.clutch_bushing_rh` | The spring pulls on it, and the rod hangs from it | A | S7516 |
| `cabin.pedals.assist_bracket` | `cabin.pedals.assist_spring cabin.pedals.brake_shaft` | — | The brake pedal's shaft is its upper bolt | A | S7516 |
| `cabin.pedals.gas_bracket` | `cabin.pedals.gas` | — | The pedal hangs on it | U | — |
| `cabin.dash.pad` | `cabin.dash.cluster_bezel cabin.dash.side_trim_lh cabin.dash.side_trim_rh cabin.dash.radio_cap_lh cabin.dash.radio_cap_rh cabin.dash.center_bezel` | `cabin.dash.passenger_panel cabin.dash.clock cabin.dash.badge` | The trim covers its lower screws; the passenger's panel is screwed to it from behind | C | S7501 S7524 |
| `cabin.dash.cluster` | `cabin.dash.pad cabin.dash.cluster_bezel elec.c5 elec.c6` | — | Its two top screws are under the pad | C | S7501 |
| `cabin.dash.center_bezel` | `cabin.dash.radio_cap_lh cabin.dash.radio_cap_rh` | — | The caps overlap its edges | C | S7524 |
| `cabin.dash.radio` | `cabin.dash.center_bezel` | — | Behind the bezel | U | — |
| `cabin.dash.ac_control` | `cabin.dash.center_bezel elec.c16` | `elec.blower_switch elec.ac_mode_switch` | Behind the bezel, with its switches on it | U | — |
| `cabin.dash.louver_center` | `cabin.dash.pad` | — | Its nuts are behind the dash face | C | S7524 |
| `cabin.dash.speaker` | `cabin.dash.pad` | — | Under the pad's grille | U | — |
| `cabin.dash.cluster.{temp,speedometer,tachometer,fuel}` | `cabin.dash.cluster.lens` | — | Behind the lenses | C | S7501 |
| `cabin.dash.glove_box` | `cabin.dash.glove_cable` | — | The cable is fixed inside it | U | — |
| `cabin.dash.frame` | `cabin.dash.pad cabin.dash.cluster cabin.dash.radio cabin.dash.ac_control cabin.dash.louver_center cabin.dash.glove_box cabin.column elec.ignition_switch elec.light_switch elec.wiper_switch elec.speed_switch` | `cabin.dash.glove_door cabin.dash.glove_latch cabin.dash.glove_catch cabin.dash.louver_lh cabin.dash.louver_rh cabin.dash.vent_knob cabin.dash.lighter cabin.dash.lower_trim cabin.dash.speaker` | Everything hangs on it | U | — |
| `cabin.seat_{lh,rh}` | `cabin.seat_{lh,rh}.floor_plugs` | — | The plugs cover the nuts | B | S7503 |
| `cabin.rear_seat.back` | `cabin.rear_seat.cushion` | — | Its screws are behind the cushion | B | S7503 |
| `cabin.belt_rear_{lh,rh}` | `cabin.rear_seat.cushion` | — | Anchored under the cushion | U | — |
| `cabin.console.box` | `cabin.console.lid` | — | Three of its screws go through the hinge | B | S7519 |
| `cabin.console` | `cabin.console.trim_plate` | — | The shift lever's boot comes up through the plate; unscrew the knob first (`40-transmission.md`) | U | — |
| `cabin.shift_boot` | `cabin.console` | — | Screwed to the floor under the console | U | — |
| `cabin.door_panel_{lh,rh}` | `cabin.door_panel_{lh,rh}.crank cabin.door_panel_{lh,rh}.handle cabin.door_panel_{lh,rh}.armrest cabin.door_panel_{lh,rh}.lock_button` | — | They pin the panel to the door | B | S7503 |
| `cabin.quarter_trim_{lh,rh}` | `cabin.rear_seat.back` | — | The seat back overlaps it | U | — |
| `cabin.quarter_bracket_{lh,rh}` | `cabin.quarter_trim_{lh,rh}` | — | Behind the panel | C | S7523 |
| `cabin.package_tray` | `cabin.rear_seat.back` | — | The seat back overlaps its front edge | U | — |
| `cabin.headliner` | `cabin.visors cabin.mirror cabin.header_moulding cabin.belt_shoulder_lh cabin.belt_shoulder_rh cabin.headliner_retainer_lh cabin.headliner_retainer_rh cabin.headliner_strip cabin.quarter_trim_lh cabin.quarter_trim_rh body.windshield body.rear_window` | — | Its edges are glued under the glass seals | U | — |
| `cabin.carpet` | `cabin.seat_lh cabin.seat_rh cabin.console cabin.shift_boot cabin.rear_seat.cushion cabin.scuff_plate_lh cabin.scuff_plate_rh cabin.kick_panel_lh cabin.kick_panel_rh cabin.belt_front_lh cabin.belt_front_rh elec.dimmer_switch` | — | They stand on it or pin its edges | U | — |

### Supplies

| Supply ID | When | Kind | Item | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `cabin_wheel_puller` | `cabin.wheel` | tool | Steering wheel puller | B | S7503 |
| `cabin_threadlocker` | `cabin.wheel.nut` | sealant | Thread locker, two drops | B | S7503 |
| `cabin_bearing_grease` | `cabin.column.upper_bearing` | fluid | White grease, for the bearing and the horn contact | B | S7503 |
| `cabin_pedal_oil` | `cabin.pedals.brake cabin.pedals.clutch` | fluid | SAE 10 engine oil, for the bushings | A | S7516 |
| `cabin_pedal_clamp` | `cabin.pedals.support cabin.pedals.assist_spring` | tool | C-clamp, to hold the clutch pedal to its stop | A | S7516 |
| `cabin_torx` | `cabin.belt_front_{lh,rh}` | tool | Torx T50 bit | B | S7519 |
| `cabin_sealer` | `cabin.console cabin.seat_{lh,rh}` | sealant | Body sealer, for the screws and studs through the floor | U | — |
| `cabin_panel_tool` | `cabin.door_panel_{lh,rh}` | tool | Trim clip fork | U | — |
| `cabin_clips` | `cabin.door_panel_{lh,rh}` | part | Door panel clips, with foam pads | B | S7519 |

### Procedures

**Steering wheel** (S7503, a 1967 without the rim switch).

1. Battery ground off. Wheels straight ahead; mark the wheel and shaft.
2. Pad screws out from behind the spokes; lift the pad and unplug the horn and switch wires.
3. Nut off. Draw the wheel with a puller. *Do not hammer on the shaft.*
4. Refit to the marks, with a little white grease on the horn contact. Two drops of thread locker, nut to 20–30 ft-lb.

**Rim-blow switch.** The rubber strip is the switch. Wheel off; free the strip's leads, peel it out of the rim and press a new one in all round. An old strip that has hardened either will not sound the horn or sounds it by itself.

**Turn signal switch.**

1. Wheel off; canceling cam with it.
2. Unscrew the lever and the hazard knob. Lower cover off: two screws.
3. Unplug the curved plug on the column under the dash. Tie a string to it.
4. Three screws; draw the switch and its wires up and out, leaving the string.

**Upper bearing** (S7503). Wheel, spring, centering sleeve and switch off in that order; lift the bearing out of its insulator. Grease the new one.

**Steering column** (S7503, 1967).

1. Battery ground off. Wheel off.
2. Under the hood, the one bolt at the flange coupling (`60-front-end.md`).
3. Turn signal plug apart. Four screws at the floor plate.
4. Hold the column. Two clamp nuts. Draw it up and back into the cabin.
5. Refit loose: start the coupling, then the clamp, then the floor plate. Clamp nuts 9–13 ft-lb.

**Instrument cluster** (S7501).

1. Battery ground off. *The cluster's plugs are live otherwise.*
2. Gauge panel: five screws round its edge.
3. End trims by the doors, radio trim caps, radio bezel. Unplug the clock.
4. Dash pad out.
5. Four cluster screws: one low at each side, two on top. Keep the top two apart; they are grounds.
6. Ease the cluster back. Push the speedometer cable toward it, release its catch and pull it off.
7. Release the catches on the large plug; unplug the tachometer's two wires. *With the tachometer unplugged the engine will not run.*

**A gauge or lamp.** Cluster out. Lamps twist out of the back. A fuel or temperature gauge comes off with the two nuts on its posts. *The gauges run on about 5 volts: never put 12 volts across one to test it.*

**Dash pad** (S7501 S7524). Gauge panel, end trims, radio caps and bezel off first. Three screws along the glass, three under each brow, two above the radio. Lift the pad with the passenger's panel still on it; unplug the clock. *Old pads crack: work warm, and do not bend it.*

**Glove box.** Open the door, unhook the cable. Five screws; fold the liner and draw it out. Gives the best view of the case behind the dash.

**Front seat** (S7503). Car raised safely. Four floor plugs out, four nuts off from below. Lift the seat out with its tracks. *The studs leave open holes in the floor: refit the plugs with sealer.*

**Rear seat** (S7503). Push the cushion's front edge back, lift it and pull it forward. Four screws along the bottom of the back; lift it off its upper hooks.

**Console.** Shift knob off. Armrest lid and box liner, ash tray, top plate, then eight screws to the floor. Lift it over the lever.

**Door panel.** Window crank, inside handle, armrest, lock button. Work round the edge with a clip fork: fifteen clips on the deluxe panel. Unplug the lamp as the panel comes away.

**Pedals** (S7516).

1. Battery ground off. Steering column out.
2. Two bolts from the booster to the firewall (`80-chassis.md`).
3. Clamp the clutch pedal to its stop with a C-clamp. *The assist spring is strong: leave the clamp on until the bracket is on the bench.*
4. Unhook the clutch rod. Unplug the brake light switch; pull its hairpin, the switch, push rod, bushing and washers.
5. One screw at the top, two sheet metal screws at the firewall, the nuts off the booster's studs, two screws at the upper cowl brace. Lower bracket and pedals off the column's studs.
6. Bench: clamp off slowly, spring out; nut and shaft out, brake pedal and bushings off. Clip off the clutch pedal's shaft, pedal out.
7. Refit with SAE 10 oil on every bushing.

**Pedal checks.**

- Brake pedal at rest: 5.56 to 6.25 in from the pad to bare metal (S7516).
- Brake, engine running, 50 lb: no more than 1.75 in of travel (S7516). More means worn or badly adjusted rear shoes, or air.
- Clutch free travel: 3/4 to 1-1/8 in, and at least 1/2 in at 3000 rpm (S7503). Set at the linkage under the car.

**Seat belts.** One bolt at each end; the shoulder belt's other bolt is at the roof. The bolt's shoulder lets the anchor swing: check that it still does when tight. *Never reuse a belt that has been in a crash.*

### Check on the car

- **Which wheel he has**: rim-blow three-spoke, and whether speed control switches are really on it, on the lever, or both.
- **Which cluster**: the order of the pods, the red line and top figure on the tachometer, and which way the temperature needle swings.
- **Where the headlight, wiper and lighter knobs are.** Estimated here.
- Every dash, pedal and console position. Six measurements would settle most of them: steering wheel center to the windshield's foot, to the floor and to the centerline; the pod spacing; brake pad to floor; lever to dash.
- Whether the rear seat folds. It is drawn fixed.
- Whether there are shoulder belts, and lap belts for two or three in the rear.
- **Belt bolt torque.** Ford's 1967 belt section prints none.
- Counts still `TBD`: radio, speaker, clock, speedometer and tachometer, cluster lens, round louvers, lower dash trim, glove box cable, dash frame, rim-blow and wheel switches, seat back hinges, console top plate, quarter trim, pillar lamps.
- Rear seat back screws: four or eight.
- Gas pedal mount: three screws, from a kit that does not name its engine.

### Sources

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S7501 | Owner's guide to the 1969–70 gauge clusters; reprints page E9-210-4 of Ford's 1969 Body Engineering Electrical manual | Forum/owner, with a Ford page | 1969–70 | https://docs.google.com/document/d/1-WmIOdc52z4Exd85YULQdsla9QBFIBGE |
| S7502 | AMA specifications, Mustang Boss 302 SportsRoof | Ford specification sheet | 1969 | https://over-drive-magazine.com/wp-content/uploads/2023/11/1969-FORD-Mustang-Boss-302-1-29.pdf |
| S7503 | Ford shop manual, Mustang, Fairlane, Falcon and Cougar: steering, clutch, seats, belts, doors | Ford manual | 1967 | https://archive.org/details/1967shopmanual |
| S7505 | 1969 Mustang fact sheet: equipment, options and prices | Magazine | 1969 | https://over-drive-magazine.com/2023/11/10/1969-ford-mustang-fact-sheet |
| S7506 | Photograph, 1969 Mach 1 front interior | Photograph | 1969 | https://commons.wikimedia.org/wiki/File:1969_Ford_Mustang_Mach_1,_front_interior,_Golden_Super_Cruise_2026-07-04.jpg |
| S7507 | Ecklers, console screw set | Retailer catalog | 1969–73 | https://www.ecklers.com/1969-1973-mustang-console-mounting-screw-set-10-piece-44-394660-1.html |
| S7508 | Scott Drake seat nuts 378643-SK and seat track screws 379874-SK | Retailer catalog | 1964–70 | https://www.cjponyparts.com/seat-retaining-nut-set-mustang/p/378643SK/ |
| S7512 | CJ Pony Parts, 1968 and 1969 Mustang compared | Retailer article | 1969 | https://www.cjponyparts.com/resources/1968-vs-1969-mustang |
| S7513 | Replacement gauge sets for 1969–70 | Maker instructions | 1969–70 | https://www.cjponyparts.com/dakota-digital-6-gauge-assembly-vhx-with-silver-alloy-style-face-1969-1970/p/VHX69S-V/ |
| S7516 | Ford car shop manual, volume one: brakes (sample pages) | Ford manual | 1969 | https://www.forelpublishing.com/demo/Demo10006.pdf |
| S7517 | Ford car shop manual (sample pages) | Ford manual | 1968 | https://www.forelpublishing.com/demo/Demo10005.pdf |
| S7518 | Vintage Air 554170 instructions, for cars with factory air | Parts maker instructions | 1969–70 | https://static.speedwaymotors.com/pdf/725554170.pdf |
| S7519 | National Parts Depot: interior and steering hardware kits, most by AMK, with their piece counts | Kit contents | 1969 | https://www.npdlink.com/1965-1973-mustang/interior |
| S7520 | Classic Cougar Community, the 1969 factory speed control | Forum | 1969 | https://forum.classiccougarcommunity.com/t/1969-speed-control-factory-installation-photos/15240 |
| S7523 | CJ Pony Parts listings of AMK kits F1086, F1019, F2140, HW338 and HW2419, read in search results | Kit contents | 1969–70 | https://www.cjponyparts.com/heater-control-to-dash-6-hardware-only-1969-1970/p/F1086/ |
| S7524 | Vintage Mustang Forums, taking off the 1969–70 dash pad and radio bezel, read in search results | Forum | 1969–70 | https://www.vintage-mustang.com/threads/69-70-dash-pad-removal.315573/ |
