## Body: 1969 Mustang SportsRoof

The unibody, every panel that bolts to it, glass, bumpers, grille, lamps, trim, hood scoop and pins, louvers, pedestal spoiler, stripes, export brace and Monte Carlo bar. All of it is drawn in the car's own frame.

Two things to know first. The car has two spoilers: the pressed ducktail lip every SportsRoof has, and the black wing on two pedestals standing on the deck lid. And the quarter scoops are mouths that face forward, high on the quarter panel just behind the door.

**How the shape was measured.** Ford's specification sheet for the 1969-1/2 Boss 302 gives the car's lengths, widths, heights, windshield slope, lamp positions and glass areas (S7001); it is the same fastback body. The rest was read off a painted side, front and rear view of a 1969 Mach 1 in a Ford buyer's digest (S7003), corrected for perspective, and off a small four-view line drawing (S7009). Both are pictures, not dimension drawings. The wheelbase, length and height were used to set the scale, so agreement with those proves nothing. Checks that came out well: the cowl point, the windshield slope, and the glass areas (5 to 8 per cent out). **Checks that missed:** on the picture the deck point read 40.1 in high against Ford's 38.2, the front bumper's underside 15.9 against 17.8, and the rear side marker 21.3 against 19.4. Ford's nose-up loaded stance explains most of that, not all, so the height of the tail is the least certain main dimension. Points read from a picture are rated C and are probably good to 0.5 in, or 1 in at the corners of the nose and tail.

**Ride height.** Ford's heights are for a car with three people aboard, so its rockers stand 8.4 in off the ground in front and 7.4 in behind. The model is drawn level, rockers at 8.6 in, with the roof still at Ford's 50.4 in. Leveling it is a choice, and it lifts the tail 1 to 2 in and drops the nose 1 to 1.5 in against Ford's figures. The published figures are in "Specifications" as printed; the drawn ones are rows of their own in "Layout".

### Where the sources disagree with the brief

The brief decides what is on the car. These are the differences.

| Item | The brief | The sources | What is modelled |
| --- | --- | --- | --- |
| Headlights | Outer pair in the grille, inner pair in the fender bezels | The other way round: inner pair in the grille, outer pair in the fender extensions (S7003) | As in Ford's pictures. The brief's wording reads like a slip; nothing else fits the car |
| Side stripe | Black reflective C-stripe / rocker stripe, GT emblem | Ford's picture of a 1969 GT has only a straight stripe from wheel opening to wheel opening, with no C and no emblem in it (S7003) | The owner's choice (2026-12-11): the rocker stripe only, a black band between two pinstripes, plain. No C-stripe and no GT in it; the only GTs are on the wheel caps and the gas cap |
| Louvers and pedestal spoiler | On the car | Not in Ford's description of the GT group (S7002) | On the car |
| Paint | Laser Red Pearl, `#9B111E` | Not a 1969 color. Whether Ford's code is E9 or EL was not settled | The brief's value; the clearcoat is in the palette as `paint_laser_red` |
| Hood locks | Twist-locks or pins | The GT had pin-type locks (S7002) | Pins, with clips and lanyards |
| Export brace, Monte Carlo bar | On the car | Neither is listed as GT equipment (S7002) | On the car |
| Gas cap | Not mentioned | The GT had a pop-open cap (S7002) | Pop-open cap |
| Exhaust | Dual tips through the valance | "Quad outlets" with the larger engines (S7002): a pair of tips each side | Two pairs of cut-outs. The tips belong to the exhaust section |

One difference that is not the brief's: the quarter windows are **not fixed**. Ford lists swing-out quarter windows as standard on the SportsRoof (S7001 S7002).

### Specifications

| Dim ID | Dimension | Value | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `body.wheelbase` | Wheelbase | 108.0 in | A | S7001 S7002 S7004 |  |
| `body.length` | Overall length | 187.4 in | A | S7001 S7002 S7004 |  |
| `body.width` | Maximum width | 71.8 in | A | S7001 S7004 | 71.7 in on the FIA form; Ford's brochure prints 71.3 in |
| `body.width_pillar` | Body width at the lock pillar | 69.7 in | A | S7001 |  |
| `body.height` | Overall height | 50.4 in | A | S7001 S7004 | The brochure's 51.3 in is the hardtop's |
| `body.overhang_front` | Front wheel centers to the front of the bumper | 38.9 in | A | S7001 |  |
| `body.overhang_rear` | Rear wheel centers to the rear of the bumper | 40.5 in | A | S7001 |  |
| `body.tread_front` | Front tread, 1969 351 fastback | 59.0 in | A | S7004 | 58.5 in in the brochure (S7002); 59.5 in is the Boss 302's |
| `body.tread_rear` | Rear tread | 58.5 in | A | S7002 S7004 |  |
| `body.dash_front` | Front wheel centers to the front of the dash panel | 18.2 in | A | S7001 | Worked out: 108.0 less 88.5 less 1.3 |
| `body.cowl_station` | Front wheel centers to the cowl point | 29.9 in | A | S7001 | Worked out: 108.0 less 88.5 plus 10.4 |
| `body.cowl_height` | Cowl point to ground, three aboard | 36.0 in | A | S7001 | Heights here are the Boss 302's, on its own tires |
| `body.deck_station` | Front wheel centers to the deck point | 123.1 in | A | S7001 | Cowl point plus 93.2 |
| `body.deck_height` | Deck point to ground, three aboard | 38.2 in | A | S7001 |  |
| `body.rocker_front` | Rocker to ground, front, three aboard | 8.4 in | A | S7001 |  |
| `body.rocker_rear` | Rocker to ground, rear, three aboard | 7.4 in | A | S7001 |  |
| `body.windshield_slope` | Windshield slope from vertical | 54.7 deg | A | S7001 |  |
| `body.bumper_front_height` | Front bumper to ground, three aboard | 17.8 in | A | S7001 |  |
| `body.bumper_rear_height` | Rear bumper to ground, three aboard | 14.7 in | A | S7001 |  |
| `body.headlamp_height` | Headlamp centers to ground, three aboard | 24.9 to 25.2 in | A | S7001 |  |
| `body.headlamp_inner` | Centerline to inner headlamp | 18.8 in | A | S7001 |  |
| `body.headlamp_outer` | Centerline to outer headlamp | 29.8 in | A | S7001 |  |
| `body.tail_lamp_height` | Tail lamp bulb to ground, three aboard | 24.7 in | A | S7001 |  |
| `body.tail_lamp_offset` | Centerline to tail lamp bulb | 23.1 in | A | S7001 | Taken as the middle lens |
| `body.turn_lamp_offset` | Centerline to front turn lamp | 20.9 in | A | S7001 |  |
| `body.marker_front_height` | Front side marker to ground, three aboard | 16.3 in | A | S7001 |  |
| `body.marker_rear_height` | Rear side marker to ground, three aboard | 19.4 in | A | S7001 |  |
| `body.glass_windshield` | Windshield, exposed area | 1128 sq in | A | S7001 |  |
| `body.glass_side` | Side glass, exposed area | 945 sq in | A | S7001 |  |
| `body.glass_rear` | Rear glass, exposed area | 1250 sq in | A | S7001 | The three add up to 3323, but the sheet prints a total of 3288, so one of them is misprinted or misread |
| `body.shoulder_room` | Front shoulder room | 56.0 in | A | S7001 |  |
| `body.upper_opening` | Upper body opening to ground at the driver | 45.5 in | A | S7001 |  |
| `body.rail_width` | Over the front rails | 33.75 in | B | S7006 | From a frame-shop chart for 1970, the same underbody |
| `body.rail_holes` | Between the front rail gauge holes | 30 in | B | S7006 |  |
| `body.rail_length` | Front crossmember to the rear gauge hole | 64.625 in | B | S7006 |  |
| `body.rear_rail_width` | Over the rear rails at the tail | 44.5 in | B | S7006 |  |
| `body.floor_width` | Floor, between the flanges | 54.75 in | B | S7006 |  |
| `body.lower_arm_pivots` | Between the lower control arm pivots | 19.125 in | B | S7006 |  |
| `body.subframe_height` | Subframe to ground behind the front wheel | 6.25 in | A | S7004 |  |
| `body.spoiler.stud_spacing` | Pedestal studs, center to center | 1.78 in | B | S7007 |  |
| `body.spoiler.front_hole` | Deck lid front edge to the front stud hole | 9.44 in | B | S7007 | 3.5 in in from the lid's side edge |
| `body.spoiler.rear_hole` | Deck lid front edge to the rear stud hole | 11.125 in | B | S7007 | 3.375 in in from the side edge |
| `body.spoiler.mount_width` | Between the pedestals | 36 in | B | S7018 |  |

### Layout the model is built on

Datum: the car's own. X = 0 on the centerline and + to the left, Y = 0 at the front wheel centers and + to the rear, Z = 0 on the ground, inches. Everything is the left half; mirror it unless a row says otherwise.

**For the program.** Three plain tables below hold the shape: `Curve`, `Section` and `Plan`. Each is a Markdown table recognised by its first header cell. A curve's rows are in order along the curve; join them with a smooth line except where a curve is named `outline`, `opening`, `panel`, `frame`, or `inside`, which have real corners. The sections are the body's skin, center top to sill.

#### Key figures as drawn

| Dim ID | Dimension | Value | Conf | Src |
| --- | --- | --- | --- | --- |
| `body.layout.rocker_height` | Underside of the rocker, front and rear | 8.6 in | U | — |
| `body.layout.roof_peak` | Roof peak, at Y 65 | 50.4 in | C | S7001 S7003 |
| `body.layout.waist_door` | Half width at the door crease | 34.85 in | A | S7001 |
| `body.layout.waist_rear` | Half width at the rear wheel opening, the widest point | 35.9 in | A | S7001 |
| `body.layout.waist_front` | Half width at the front wheel opening | 35.2 in | C | S7009 |
| `body.layout.tail_width` | Half width of the tail panel | 32.0 in | C | S7003 S7009 |
| `body.layout.tumblehome` | Side glass leans in from foot to head | 5.4 in | C | S7009 |
| `body.layout.headlamp_z` | Headlamp centers above the ground | 24.0 in | U | — |
| `body.layout.headlamp_outer_x` | Outer headlamp as drawn, 0.5 in inboard of the published line so its ring stays inside the skin | 29.3 in | U | — |
| `body.layout.headlamp_outer_y` | Outer headlamp lens | -25.5 in | U | — |
| `body.layout.headlamp_inner_y` | Inner headlamp lens | -32.6 in | U | — |
| `body.layout.headlamp_diameter` | Sealed beam, all four | 5.75 in | U | — |
| `body.layout.grille_recess` | Grille mesh behind the bright surround | 3.2 in | U | — |
| `body.layout.grille_cell` | Grille mesh cell, wide by tall | 1.9 x 0.95 in | C | S7003 |
| `body.layout.grille_emblem_x` | Tri-bar pony emblem, on the left side | 12.3 in | C | S7003 |
| `body.layout.grille_emblem_z` | The same, above the ground (2.0 in wide, 4.0 in tall) | 24.2 in | C | S7003 |
| `body.layout.bumper_front_z` | Front bumper blade, bottom to top | 16.4 to 19.6 in | C | S7003 |
| `body.layout.bumper_rear_z` | Rear bumper, bottom to top | 16.5 to 23.0 in | C | S7003 |
| `body.layout.turn_lamp` | Front turn lamp, centre Y, Z | -33.0, 15.7 in | C | S7003 |
| `body.layout.turn_lamp_size` | Front turn lamp, wide by tall | 5.6 x 1.8 in | C | S7003 |
| `body.layout.marker_front` | Front side marker, centre Y, Z (3.8 x 1.6 in) | -17.6, 15.1 in | C | S7003 |
| `body.layout.marker_rear` | Rear side marker, centre Y, Z (3.5 x 1.5 in) | 137.7, 20.3 in | C | S7003 |
| `body.layout.tail_lens_x` | Tail lens centers, inner, middle, outer | 19.4, 23.1, 26.9 in | C | S7003 |
| `body.layout.tail_lens_z` | Tail lens centers above the ground | 26.0 in | U | — |
| `body.layout.tail_lens_size` | Tail lens with its bright bezel, wide by tall; the bezel stands 0.9 in proud | 2.8 x 6.0 in | C | S7003 |
| `body.layout.gas_cap` | Gas cap on the centerline, diameter; Z | 5.4 in; 26.0 in | C | S7003 |
| `body.layout.trunk_lock_z` | Trunk lock above the ground | 29.4 in | C | S7003 |
| `body.layout.letters` | MUSTANG letters on the lid face, total width; Z; letter height | 29 in; 33.2 in; 0.8 in | C | S7003 |
| `body.layout.backup_lamp` | Back-up lamp, X, Z, diameter | 24.6, 15.4, 3.3 in | C | S7003 |
| `body.layout.exhaust_x` | Exhaust tip centers, each side | 17.0 and 19.4 in | C | S7003 |
| `body.layout.exhaust_z` | Exhaust tips above the ground | 13.8 in | C | S7003 |
| `body.layout.exhaust_cutout` | Valance cut-out for each pair, wide by tall | 5.6 x 2.4 in | U | — |
| `body.layout.plate_recess` | License plate recess in the rear bumper, wide | 13.5 in | C | S7003 |
| `body.layout.door_handle` | Door handle, front and rear Y; Z | 75.3, 81.7; 31.2 in | C | S7003 |
| `body.layout.door_lock` | Door lock, Y, Z | 80.6, 28.4 in | C | S7003 |
| `body.layout.mirror` | Left mirror, centre X, Y, Z (6 x 3.5 in) | 36.5, 44, 35.6 in | C | S7003 |
| `body.layout.emblem_pillar` | Round pony emblem on the sail, X, Y, Z; diameter | 26.6, 93, 40.3 in; 3.1 in | C | S7003 |
| `body.layout.hood_pin` | Hood pins, X, Y | 14.3, -21.7 in | C | S7009 |
| `body.layout.hood_pin_plate` | Hood pin scuff plate, diameter | 2.4 in | U | — |
| `body.layout.hood_gap` | Panel gaps: hood, doors, lid | 0.18 in | U | — |
| `body.layout.hood_hinge_y` | Hood's hinge line, along X: Y. One line stands in for the real four-bar hinge | 19.0 in | U | — |
| `body.layout.hood_hinge_z` | The same, Z | 36.0 in | U | — |
| `body.layout.door_hinge_x` | Door hinge axis, upright, X | 33.0 in | U | — |
| `body.layout.door_hinge_y` | The same, Y | 34.6 in | U | — |
| `body.layout.door_hinge_z` | Door hinges above the ground, lower and upper | 17.5, 27.5 in | U | — |
| `body.layout.door_thickness` | Door, skin to inner panel | 4.5 in | U | — |
| `body.layout.deck_hinge_x` | Deck lid hinge arms, from the centerline | 18.0 in | U | — |
| `body.layout.deck_hinge_y` | Deck lid's hinge line, along X: Y. One line stands in for the real gooseneck arms | 126.7 in | U | — |
| `body.layout.deck_hinge_z` | The same, Z | 37.2 in | U | — |
| `body.layout.spoiler_pedestal_x` | Pedestals, from the centerline | 18.0 in | B | S7018 |
| `body.layout.spoiler_pedestal_y` | Pedestal stud holes, front and rear | 136.0, 137.7 in | B | S7007 |
| `body.layout.spoiler_height` | Wing above the lid at the pedestal | 4.6 in | U | — |
| `body.layout.spoiler_chord` | Wing, chord and thickness | 6.2 x 0.7 in | C | S7009 |
| `body.layout.louver_slats` | Louver slats | 6 | C | S7008 |
| `body.layout.louver_standoff` | Louver frame above the glass | 0.9 in | U | — |
| `body.layout.louver_hinge_x` | Louver hinges from the centerline | 14 in | U | — |
| `body.layout.stripe_rocker` | Rocker stripe, bottom to top: 0.18 in pinstripe, 0.22 in red, 1.5 in black band, 0.22 in red, 0.18 in pinstripe | 13.25 to 15.55 in | U | — |
| `body.layout.script_y` | Chrome Mustang script on each front fender, front end to back end | 18.8 to 26.4 in | U | — |
| `body.layout.script_z` | The same, height of its baseline | 25.4 in | U | — |
| `body.layout.arch_moulding` | Bright moulding round each wheel opening, face wide by proud | 0.45 x 0.14 in | U | — |

#### Curves

| Curve | X | Y | Z | Conf |
| --- | --- | --- | --- | --- |
| `silhouette.top` | 0 | -38.2 | 28.6 | C |
| `silhouette.top` | 0 | -36.8 | 29.7 | C |
| `silhouette.top` | 0 | -34.9 | 30.6 | C |
| `silhouette.top` | 0 | -32.9 | 32.3 | C |
| `silhouette.top` | 0 | -30 | 33.2 | C |
| `silhouette.top` | 0 | -26 | 33.8 | C |
| `silhouette.top` | 0 | -20 | 34.35 | C |
| `silhouette.top` | 0 | -15 | 34.7 | C |
| `silhouette.top` | 0 | -10 | 35 | C |
| `silhouette.top` | 0 | -5 | 35.2 | C |
| `silhouette.top` | 0 | 0 | 35.35 | C |
| `silhouette.top` | 0 | 5 | 35.45 | C |
| `silhouette.top` | 0 | 10 | 35.55 | C |
| `silhouette.top` | 0 | 15 | 35.6 | C |
| `silhouette.top` | 0 | 18.8 | 35.6 | C |
| `silhouette.top` | 0 | 25 | 35.8 | C |
| `silhouette.top` | 0 | 29.9 | 36 | C |
| `silhouette.top` | 0 | 33 | 38.2 | C |
| `silhouette.top` | 0 | 36 | 40.3 | C |
| `silhouette.top` | 0 | 39 | 42.4 | C |
| `silhouette.top` | 0 | 42 | 44.6 | C |
| `silhouette.top` | 0 | 45 | 46.7 | C |
| `silhouette.top` | 0 | 47.3 | 48.3 | C |
| `silhouette.top` | 0 | 48.5 | 48.9 | C |
| `silhouette.top` | 0 | 50.8 | 49.5 | C |
| `silhouette.top` | 0 | 54.8 | 50.05 | C |
| `silhouette.top` | 0 | 60 | 50.3 | C |
| `silhouette.top` | 0 | 65 | 50.4 | C |
| `silhouette.top` | 0 | 70 | 50.3 | C |
| `silhouette.top` | 0 | 75 | 50 | C |
| `silhouette.top` | 0 | 80 | 49.55 | C |
| `silhouette.top` | 0 | 85 | 49 | C |
| `silhouette.top` | 0 | 90 | 48.2 | C |
| `silhouette.top` | 0 | 92.5 | 47.7 | C |
| `silhouette.top` | 0 | 95 | 47.2 | C |
| `silhouette.top` | 0 | 100 | 46 | C |
| `silhouette.top` | 0 | 105 | 44.6 | C |
| `silhouette.top` | 0 | 108 | 43.7 | C |
| `silhouette.top` | 0 | 110 | 43.15 | C |
| `silhouette.top` | 0 | 115 | 41.6 | C |
| `silhouette.top` | 0 | 120 | 40.15 | C |
| `silhouette.top` | 0 | 122 | 39.6 | C |
| `silhouette.top` | 0 | 126.6 | 38 | C |
| `silhouette.top` | 0 | 130 | 36.95 | C |
| `silhouette.top` | 0 | 135 | 35.2 | C |
| `silhouette.top` | 0 | 138 | 34.45 | C |
| `silhouette.top` | 0 | 140 | 34.1 | C |
| `silhouette.top` | 0 | 141.3 | 34.1 | C |
| `silhouette.top` | 0 | 142.2 | 34.5 | C |
| `silhouette.top` | 0 | 143.2 | 35.2 | C |
| `silhouette.top` | 0 | 144.1 | 35.8 | C |
| `silhouette.tail` | 0 | 144.1 | 35.8 | C |
| `silhouette.tail` | 0 | 145.5 | 31.3 | C |
| `silhouette.tail` | 0 | 148.2 | 23.3 | C |
| `silhouette.tail` | 0 | 148.5 | 23 | C |
| `silhouette.tail` | 0 | 148.5 | 20.8 | C |
| `silhouette.tail` | 0 | 146.2 | 16.5 | C |
| `silhouette.tail` | 0 | 145 | 16.3 | C |
| `silhouette.tail` | 0 | 143 | 13.6 | C |
| `silhouette.nose` | 0 | -38.2 | 28.6 | C |
| `silhouette.nose` | 0 | -37 | 28.2 | C |
| `silhouette.nose` | 0 | -36.4 | 24 | C |
| `silhouette.nose` | 0 | -36.8 | 19.9 | C |
| `silhouette.nose` | 0 | -38.4 | 19.6 | C |
| `silhouette.nose` | 0 | -38.9 | 18 | C |
| `silhouette.nose` | 0 | -38.4 | 16.4 | C |
| `silhouette.nose` | 0 | -36 | 16.2 | C |
| `silhouette.nose` | 0 | -34.2 | 13.6 | C |
| `silhouette.nose` | 0 | -32 | 11.2 | C |
| `side.crease` | 30 | -31 | 27 | C |
| `side.crease` | 32.92 | -24.7 | 26.4 | C |
| `side.crease` | 33.7 | -20 | 26.8 | C |
| `side.crease` | 34.3 | -15 | 27.1 | C |
| `side.crease` | 34.9 | -8 | 27.29 | C |
| `side.crease` | 35.2 | 0 | 27.5 | C |
| `side.crease` | 35.03 | 8 | 27.55 | C |
| `side.crease` | 34.85 | 17 | 27.6 | C |
| `side.crease` | 34.85 | 33 | 27.53 | C |
| `side.crease` | 34.85 | 48 | 27.42 | C |
| `side.crease` | 34.85 | 60 | 27.3 | C |
| `side.crease` | 34.85 | 72 | 27.24 | C |
| `side.crease` | 34.85 | 80 | 27.2 | C |
| `side.crease` | 34.9 | 84 | 27.08 | C |
| `side.crease` | 35.3 | 90 | 26.9 | C |
| `side.shoulder` | 29 | -32 | 28.35 | C |
| `side.shoulder` | 31.3 | -27 | 28.6 | C |
| `side.shoulder` | 31.8 | -20 | 29.2 | C |
| `side.shoulder` | 32.5 | -15 | 29.8 | C |
| `side.shoulder` | 33 | -10 | 30.2 | C |
| `side.shoulder` | 33.4 | 0 | 30.8 | C |
| `side.shoulder` | 33.5 | 10 | 31.4 | C |
| `side.shoulder` | 33.6 | 20 | 31.8 | C |
| `side.shoulder` | 33.6 | 40 | 32 | C |
| `side.shoulder` | 33.6 | 60 | 31.9 | C |
| `side.shoulder` | 33.6 | 75 | 31.8 | C |
| `side.shoulder` | 33.7 | 84 | 32.2 | C |
| `side.shoulder` | 34.3 | 87 | 33.9 | C |
| `side.shoulder` | 34.5 | 90 | 34.9 | C |
| `side.shoulder` | 34.6 | 95 | 35.3 | C |
| `side.shoulder` | 35 | 100 | 35.4 | C |
| `side.shoulder` | 35.1 | 108 | 35.4 | C |
| `side.shoulder` | 34.7 | 115 | 35.3 | C |
| `side.shoulder` | 33.6 | 122 | 35.05 | C |
| `side.shoulder` | 32.6 | 130 | 34.75 | C |
| `side.shoulder` | 31.9 | 135 | 34.55 | C |
| `side.shoulder` | 31.3 | 138 | 34.45 | C |
| `side.shoulder` | 31 | 141 | 34.35 | C |
| `side.shoulder` | 30.5 | 143.5 | 34.4 | C |
| `side.tuck` | 34.4 | 16.5 | 14.8 | C |
| `side.tuck` | 34.4 | 33 | 15 | C |
| `side.tuck` | 34.4 | 58 | 15 | C |
| `side.tuck` | 34.4 | 83 | 15 | C |
| `side.tuck` | 34.8 | 92.5 | 15 | C |
| `side.sill` | 32 | 16.8 | 8.6 | C |
| `side.sill` | 32 | 92.2 | 8.6 | C |
| `side.front_lower` | 33.2 | -14.4 | 10.8 | U |
| `side.front_lower` | 32.2 | -19.2 | 11 | U |
| `side.front_lower` | 30.6 | -22.2 | 11.6 | U |
| `side.front_lower` | 28.6 | -25.2 | 12.3 | U |
| `side.front_lower` | 26.5 | -28 | 11.9 | U |
| `side.front_lower` | 18 | -30.8 | 11.3 | U |
| `side.front_lower` | 0 | -32 | 11.2 | U |
| `side.rear_lower` | 33.4 | 122.4 | 11.8 | C |
| `side.rear_lower` | 33 | 125 | 11.8 | C |
| `side.rear_lower` | 32.4 | 130 | 12.1 | C |
| `side.rear_lower` | 31.8 | 135 | 12.5 | C |
| `side.rear_lower` | 31.2 | 138.2 | 13.8 | C |
| `side.rear_lower` | 30.2 | 141 | 15.9 | C |
| `side.rear_lower` | 25 | 142.4 | 14.4 | C |
| `side.rear_lower` | 14 | 143 | 13.7 | C |
| `side.rear_lower` | 0 | 143 | 13.6 | C |
| `arch.front` | 33.4 | -14.6 | 10.8 | C |
| `arch.front` | 33.7 | -15 | 13.4 | C |
| `arch.front` | 34.1 | -14.8 | 16.2 | C |
| `arch.front` | 34.4 | -13.5 | 19.4 | C |
| `arch.front` | 34.7 | -11.4 | 22.2 | C |
| `arch.front` | 34.95 | -7.5 | 24.9 | C |
| `arch.front` | 35.15 | -3.5 | 25.9 | C |
| `arch.front` | 35.2 | 0 | 26.1 | C |
| `arch.front` | 35.15 | 4 | 25.9 | C |
| `arch.front` | 34.95 | 8 | 24.6 | C |
| `arch.front` | 34.8 | 11.5 | 22 | C |
| `arch.front` | 34.7 | 13.4 | 19.2 | C |
| `arch.front` | 34.5 | 14.6 | 16 | C |
| `arch.front` | 34 | 15.4 | 12.4 | C |
| `arch.front` | 32.6 | 16.2 | 8.6 | C |
| `arch.rear` | 32.4 | 92.6 | 8.6 | C |
| `arch.rear` | 34.4 | 93.4 | 12 | C |
| `arch.rear` | 35.2 | 94 | 16 | C |
| `arch.rear` | 35.5 | 95.2 | 19.2 | C |
| `arch.rear` | 35.7 | 97.4 | 22.4 | C |
| `arch.rear` | 35.85 | 100.4 | 24.8 | C |
| `arch.rear` | 35.9 | 104 | 26.2 | C |
| `arch.rear` | 35.9 | 108 | 26.6 | C |
| `arch.rear` | 35.8 | 112 | 26.2 | C |
| `arch.rear` | 35.4 | 116 | 24.7 | C |
| `arch.rear` | 34.9 | 119 | 22.3 | C |
| `arch.rear` | 34.5 | 121 | 19 | C |
| `arch.rear` | 34.1 | 122.1 | 15.6 | C |
| `arch.rear` | 33.4 | 122.4 | 11.8 | C |
| `roof.rail` | 22.8 | 50 | 46.9 | C |
| `roof.rail` | 23.9 | 55 | 47.3 | C |
| `roof.rail` | 24.2 | 60 | 47.4 | C |
| `roof.rail` | 24.3 | 65 | 47.4 | C |
| `roof.rail` | 24.4 | 70 | 47.2 | C |
| `roof.rail` | 24.4 | 75 | 46.9 | C |
| `roof.rail` | 24.4 | 80 | 46.4 | C |
| `roof.rail` | 24.3 | 85 | 45.7 | C |
| `roof.rail` | 24.2 | 90 | 44.6 | C |
| `roof.rail` | 24 | 95 | 43.2 | C |
| `roof.rail` | 23.8 | 100 | 41.9 | C |
| `roof.rail` | 23.5 | 105 | 40.6 | C |
| `roof.rail` | 23.3 | 108 | 39.8 | C |
| `roof.rail` | 22.9 | 115 | 38.1 | C |
| `roof.rail` | 22.6 | 122 | 36.6 | C |
| `roof.rail` | 22.4 | 130 | 35.3 | C |
| `roof.rail` | 22.2 | 135 | 34.3 | C |
| `sail.base` | 29.6 | 89.5 | 35.3 | C |
| `sail.base` | 28.4 | 100 | 35.5 | C |
| `sail.base` | 27.2 | 108 | 35.4 | C |
| `sail.base` | 26.2 | 115 | 35.1 | C |
| `sail.base` | 25.3 | 122 | 34.6 | C |
| `sail.base` | 24.2 | 130 | 34 | C |
| `sail.base` | 23.4 | 135.7 | 33.6 | C |
| `belt` | 30.2 | 36.5 | 33.2 | C |
| `belt` | 29.9 | 40 | 33.6 | C |
| `belt` | 29.8 | 50 | 33.7 | C |
| `belt` | 29.8 | 60 | 33.8 | C |
| `belt` | 29.8 | 70 | 33.8 | C |
| `belt` | 29.8 | 80 | 33.9 | C |
| `belt` | 29.7 | 86 | 34.6 | C |
| `belt` | 29.6 | 89.5 | 35.3 | C |
| `hood.outline` | 0 | -38.2 | 28.6 | C |
| `hood.outline` | 10 | -36.3 | 28.6 | C |
| `hood.outline` | 20.6 | -32.8 | 28.5 | C |
| `hood.outline` | 21.2 | -27 | 31.3 | C |
| `hood.outline` | 22 | -20 | 32.4 | C |
| `hood.outline` | 22.5 | -10 | 33.4 | C |
| `hood.outline` | 22.9 | 0 | 33.8 | C |
| `hood.outline` | 23.7 | 10 | 34.2 | C |
| `hood.outline` | 24.5 | 17 | 34.5 | C |
| `hood.outline` | 25 | 20.4 | 34.6 | C |
| `hood.outline` | 12 | 19.2 | 35.4 | C |
| `hood.outline` | 0 | 18.8 | 35.6 | C |
| `cowl.outline` | 0 | 19.1 | 35.6 | C |
| `cowl.outline` | 12 | 19.5 | 35.4 | C |
| `cowl.outline` | 25 | 20.7 | 34.6 | C |
| `cowl.outline` | 26.5 | 27 | 34.6 | C |
| `cowl.outline` | 28.6 | 34.6 | 34.5 | C |
| `cowl.outline` | 25 | 32.8 | 35.1 | C |
| `cowl.outline` | 15 | 31 | 35.8 | C |
| `cowl.outline` | 0 | 29.9 | 36 | C |
| `glass.windshield` | 0 | 30.4 | 36.3 | C |
| `glass.windshield` | 15 | 31.4 | 36.1 | C |
| `glass.windshield` | 25 | 33.3 | 35.4 | C |
| `glass.windshield` | 28.4 | 34.9 | 34.9 | C |
| `glass.windshield` | 25.6 | 42 | 40.7 | C |
| `glass.windshield` | 22.3 | 50 | 46.6 | C |
| `glass.windshield` | 20 | 49.2 | 47.2 | C |
| `glass.windshield` | 12 | 47.9 | 48 | C |
| `glass.windshield` | 0 | 47.3 | 48.3 | C |
| `glass.rear` | 0 | 92.8 | 47.6 | C |
| `glass.rear` | 12 | 92.8 | 47.1 | C |
| `glass.rear` | 19.5 | 93.4 | 45.9 | C |
| `glass.rear` | 20.1 | 108 | 42.2 | C |
| `glass.rear` | 20.8 | 120.6 | 38.3 | C |
| `glass.rear` | 12 | 121.4 | 39.2 | C |
| `glass.rear` | 0 | 121.6 | 39.7 | C |
| `glass.door` | 29.9 | 39.5 | 33.6 | C |
| `glass.door` | 27.2 | 46.8 | 39.8 | C |
| `glass.door` | 24.9 | 54.2 | 45.4 | C |
| `glass.door` | 24.5 | 60 | 45.8 | C |
| `glass.door` | 24.4 | 70 | 45.6 | C |
| `glass.door` | 24.6 | 79 | 45 | C |
| `glass.door` | 27.5 | 79.9 | 39.5 | C |
| `glass.door` | 29.8 | 80.9 | 33.9 | C |
| `glass.quarter` | 29.8 | 81.8 | 34 | C |
| `glass.quarter` | 27.5 | 81 | 39.4 | C |
| `glass.quarter` | 24.7 | 80.4 | 44.8 | C |
| `glass.quarter` | 24.9 | 83.2 | 44.3 | C |
| `glass.quarter` | 26.2 | 86.6 | 41 | C |
| `glass.quarter` | 28 | 89.4 | 37.6 | C |
| `glass.quarter` | 28.7 | 89.6 | 36.4 | C |
| `glass.quarter` | 29.2 | 88.4 | 35.5 | C |
| `glass.quarter` | 29.6 | 85 | 34.7 | C |
| `door.outline` | 31.2 | 36.5 | 33 | C |
| `door.outline` | 33.6 | 34.6 | 31.2 | C |
| `door.outline` | 34.85 | 33 | 27.5 | C |
| `door.outline` | 33.9 | 32.3 | 23 | C |
| `door.outline` | 33.9 | 33 | 19.5 | C |
| `door.outline` | 34.4 | 34 | 15 | C |
| `door.outline` | 33.7 | 34.8 | 11.8 | C |
| `door.outline` | 33.7 | 83.2 | 11.8 | C |
| `door.outline` | 34.4 | 83.2 | 15 | C |
| `door.outline` | 33.7 | 83.2 | 21 | C |
| `door.outline` | 34.85 | 83.2 | 27.2 | C |
| `door.outline` | 33.7 | 83 | 31.8 | C |
| `door.outline` | 30.8 | 82.4 | 34 | C |
| `decklid.outline` | 0 | 126.6 | 38 | C |
| `decklid.outline` | 12 | 126.6 | 37.6 | C |
| `decklid.outline` | 21.9 | 126.6 | 36.2 | C |
| `decklid.outline` | 22 | 135 | 34.4 | C |
| `decklid.outline` | 22 | 140 | 33.5 | C |
| `decklid.outline` | 22 | 142.2 | 33.9 | C |
| `decklid.outline` | 22 | 143.8 | 35.3 | C |
| `decklid.outline` | 22 | 145.2 | 30.9 | C |
| `decklid.outline` | 0 | 145.5 | 31.3 | C |
| `ducktail.lip` | 0 | 144.1 | 35.8 | C |
| `ducktail.lip` | 12 | 144.1 | 35.7 | C |
| `ducktail.lip` | 22 | 143.8 | 35.3 | C |
| `ducktail.lip` | 27 | 143.4 | 35 | C |
| `ducktail.lip` | 29.6 | 143.2 | 34.65 | C |
| `ducktail.lip` | 31 | 143.4 | 34.5 | C |
| `tail.panel` | 0 | 145.5 | 31.3 | U |
| `tail.panel` | 22 | 145.2 | 30.9 | U |
| `tail.panel` | 29.6 | 144.6 | 30.2 | U |
| `tail.panel` | 30.9 | 146.4 | 24 | U |
| `tail.panel` | 22 | 147.8 | 23.3 | U |
| `tail.panel` | 0 | 148.2 | 23.3 | U |
| `grille.opening` | 0 | -37.4 | 28.5 | C |
| `grille.opening` | 14 | -35.7 | 28.5 | C |
| `grille.opening` | 24.6 | -33.4 | 28.4 | C |
| `grille.opening` | 26 | -32.8 | 27 | C |
| `grille.opening` | 26 | -32.6 | 21.2 | C |
| `grille.opening` | 24.6 | -33.2 | 19.6 | C |
| `grille.opening` | 14 | -35.4 | 19.5 | C |
| `grille.opening` | 0 | -37 | 19.5 | C |
| `headlamp.scoop` | 26.2 | -32.8 | 28.2 | U |
| `headlamp.scoop` | 30 | -31 | 27.2 | U |
| `headlamp.scoop` | 32.9 | -27 | 24.8 | U |
| `headlamp.scoop` | 33 | -26.4 | 22.6 | U |
| `headlamp.scoop` | 32.6 | -27 | 20.4 | U |
| `headlamp.scoop` | 26.2 | -32.4 | 19.8 | U |
| `fender.extension_seam` | 21.1 | -29.8 | 30.2 | C |
| `fender.extension_seam` | 26 | -27.2 | 29.6 | C |
| `fender.extension_seam` | 30.6 | -24.1 | 28.2 | C |
| `fender.extension_seam` | 33 | -24 | 26.4 | C |
| `fender.extension_seam` | 33 | -24 | 19.6 | C |
| `bumper.front` | 0 | -38.4 | 19.6 | C |
| `bumper.front` | 10 | -36.6 | 19.5 | C |
| `bumper.front` | 18.5 | -34.8 | 19.4 | C |
| `bumper.front` | 25 | -32.6 | 19.3 | C |
| `bumper.front` | 30.5 | -29.4 | 19.2 | C |
| `bumper.front` | 34 | -25.4 | 19 | C |
| `bumper.front` | 35.4 | -21 | 18.4 | C |
| `bumper.front` | 35.6 | -19 | 17.6 | C |
| `bumper.rear` | 0 | 148.4 | 22 | C |
| `bumper.rear` | 22 | 148 | 22 | C |
| `bumper.rear` | 29.5 | 147 | 22 | C |
| `bumper.rear` | 32.4 | 145.4 | 21.9 | C |
| `bumper.rear` | 33.4 | 143.2 | 21.6 | C |
| `bumper.rear` | 33.4 | 141 | 21.1 | C |
| `scoop.quarter` | 34 | 84 | 32.3 | C |
| `scoop.quarter` | 34.6 | 88 | 33 | C |
| `scoop.quarter` | 35.2 | 91.4 | 33 | C |
| `scoop.quarter` | 35.6 | 92.2 | 31.6 | C |
| `scoop.quarter` | 35.6 | 92.2 | 29.4 | C |
| `scoop.quarter` | 35.5 | 91.6 | 27.6 | C |
| `scoop.quarter` | 35.3 | 89.6 | 26.9 | C |
| `scoop.quarter` | 34.9 | 84 | 27.1 | C |
| `scoop.hood` | 0 | -8.5 | 35.1 | U |
| `scoop.hood` | 5.5 | -7.5 | 35 | U |
| `scoop.hood` | 8.2 | -3 | 35 | U |
| `scoop.hood` | 8 | 6 | 35.2 | U |
| `scoop.hood` | 7.2 | 14 | 35.4 | U |
| `scoop.hood` | 5.5 | 17 | 35.4 | U |
| `scoop.hood` | 0 | 17.4 | 35.6 | U |
| `scoop.hood_top` | 0 | -8.5 | 35.1 | U |
| `scoop.hood_top` | 0 | -8.2 | 37.3 | U |
| `scoop.hood_top` | 0 | -5 | 37.7 | U |
| `scoop.hood_top` | 0 | 2 | 37.6 | U |
| `scoop.hood_top` | 0 | 10 | 36.9 | U |
| `scoop.hood_top` | 0 | 17.4 | 35.6 | U |
| `louver.frame` | 0 | 91.4 | 48.6 | U |
| `louver.frame` | 19.8 | 92.2 | 46.9 | U |
| `louver.frame` | 20.7 | 108 | 42.9 | U |
| `louver.frame` | 21.5 | 121.6 | 38.9 | U |
| `louver.frame` | 0 | 122.6 | 40.1 | U |
| `spoiler.wing` | 0 | 136.4 | 39.3 | U |
| `spoiler.wing` | 22 | 136.4 | 39.3 | U |
| `spoiler.wing` | 26.6 | 137.4 | 39.2 | U |
| `spoiler.wing` | 27.2 | 139.5 | 39.5 | U |
| `spoiler.wing` | 26.6 | 142 | 40 | U |
| `spoiler.wing` | 0 | 142.6 | 40.1 | U |
| `stripe.rocker` | 34.3 | 15 | 14.4 | C |
| `stripe.rocker` | 34.35 | 17 | 14.4 | C |
| `stripe.rocker` | 34.4 | 33 | 14.4 | C |
| `stripe.rocker` | 34.4 | 83 | 14.4 | C |
| `stripe.rocker` | 34.7 | 92.4 | 14.4 | C |
| `stripe.rocker` | 35 | 93.6 | 14.4 | C |
| `inside.firewall` | 0 | 18.2 | 33.6 | U |
| `inside.firewall` | 25 | 18.2 | 33.2 | U |
| `inside.firewall` | 26.5 | 18.2 | 24 | U |
| `inside.firewall` | 26.5 | 18.2 | 12 | U |
| `inside.firewall` | 20 | 18.2 | 16 | U |
| `inside.firewall` | 8.5 | 18.2 | 18.6 | U |
| `inside.firewall` | 0 | 18.2 | 20.3 | U |
| `inside.front_rail` | 15 | -26.3 | 13.2 | C |
| `inside.front_rail` | 15 | 5 | 13 | C |
| `inside.front_rail` | 15 | 16 | 11.6 | C |
| `inside.front_rail` | 15 | 24 | 6.8 | C |
| `inside.front_rail` | 15 | 38.3 | 6.6 | C |
| `inside.front_rail` | 15 | 42 | 6.8 | C |
| `inside.rear_rail` | 18.5 | 80 | 6.8 | C |
| `inside.rear_rail` | 18.6 | 84 | 8 | U |
| `inside.rear_rail` | 18.7 | 87 | 10 | U |
| `inside.rear_rail` | 18.8 | 93 | 13.4 | U |
| `inside.rear_rail` | 19.4 | 99 | 18 | U |
| `inside.rear_rail` | 20.8 | 104 | 20 | U |
| `inside.rear_rail` | 21.2 | 111 | 20 | U |
| `inside.rear_rail` | 21.2 | 122 | 18.9 | U |
| `inside.rear_rail` | 21.4 | 132 | 17.4 | U |
| `inside.rear_rail` | 21.5 | 139.3 | 16.9 | U |
| `inside.rear_rail` | 21.5 | 143.5 | 16.9 | U |
| `inside.rocker` | 27.4 | 17 | 9 | U |
| `inside.rocker` | 27.4 | 17 | 14.8 | U |
| `inside.rocker` | 27.4 | 92 | 14.8 | U |
| `inside.rocker` | 27.4 | 92 | 9 | U |
| `inside.floor` | 18 | 18.2 | 16 | U |
| `inside.floor` | 18 | 24.8 | 10.1 | U |
| `inside.floor` | 18 | 27.5 | 8.8 | U |
| `inside.floor` | 18 | 30 | 8.6 | U |
| `inside.floor` | 18 | 60 | 8.6 | U |
| `inside.floor` | 18 | 74 | 9 | U |
| `inside.floor` | 18 | 78 | 13 | U |
| `inside.floor` | 18 | 88 | 13.8 | U |
| `inside.floor` | 18 | 91 | 15.4 | U |
| `inside.floor` | 18 | 95 | 18.2 | U |
| `inside.floor` | 18 | 99 | 21.9 | U |
| `inside.floor` | 18 | 103 | 24.4 | U |
| `inside.floor` | 18 | 106 | 25 | U |
| `inside.floor` | 18 | 118.5 | 25 | U |
| `inside.floor` | 18 | 122 | 23.1 | U |
| `inside.floor` | 18 | 132 | 21.2 | U |
| `inside.floor` | 18 | 144 | 20.3 | U |
| `inside.tunnel` | 0 | 18.8 | 20 | U |
| `inside.tunnel` | 0 | 24 | 19.2 | U |
| `inside.tunnel` | 0 | 32 | 17.6 | U |
| `inside.tunnel` | 0 | 46 | 15.6 | U |
| `inside.tunnel` | 0 | 70 | 14.8 | U |
| `inside.tunnel` | 0 | 90 | 17 | U |
| `inside.tunnel` | 0 | 100 | 21.5 | U |
| `inside.tower` | 14.75 | -6.2 | 17.4 | U |
| `inside.tower` | 14.75 | 6.2 | 17.4 | U |
| `inside.tower` | 14.75 | -6 | 21.4 | U |
| `inside.tower` | 14.75 | 6 | 21.4 | U |
| `inside.tower` | 15.9 | -5 | 28 | U |
| `inside.tower` | 15.9 | 5 | 28 | U |
| `inside.tower` | 17.4 | -3.9 | 32 | U |
| `inside.tower` | 17.4 | 3.9 | 32 | U |
| `inside.tower` | 24.2 | 5.6 | 32 | U |
| `inside.tower` | 24.2 | -5.6 | 32 | U |
| `inside.apron` | 20.9 | -24 | 30.5 | U |
| `inside.apron` | 21.75 | -12 | 31.95 | U |
| `inside.apron` | 22.25 | 0 | 32.55 | U |
| `inside.apron` | 23.05 | 10 | 32.95 | U |
| `inside.apron` | 23.95 | 18 | 33.3 | U |
| `inside.radiator_support` | 0 | -24 | 31 | U |
| `inside.radiator_support` | 24 | -24 | 30.6 | U |
| `inside.radiator_support` | 24 | -24 | 14 | U |
| `inside.radiator_support` | 17 | -24 | 12.4 | U |
| `inside.radiator_support` | 0 | -24 | 12.4 | U |
| `brace.export` | 21 | 4 | 32.35 | U |
| `brace.export` | 17 | 6.6 | 32.85 | U |
| `brace.export` | 10 | 11.4 | 33.4 | U |
| `brace.export` | 4.5 | 17.6 | 33.6 | U |
| `brace.export` | 0 | 17.9 | 33.6 | U |
| `bar.monte_carlo` | 18.9 | -3.75 | 32.6 | U |
| `bar.monte_carlo` | 17 | -3.85 | 32.8 | U |
| `bar.monte_carlo` | 8 | -4.6 | 33.2 | U |
| `bar.monte_carlo` | 0 | -5 | 33.3 | U |

What each curve is:

| Name | What it draws |
| --- | --- |
| `silhouette.top` | Centerline, nose to ducktail lip |
| `silhouette.tail` | Centerline, lip to valance; the lid face ends at the second point, the bumper is points 4 to 6 |
| `silhouette.nose` | Centerline, hood lip down; points 5 to 8 are the bumper |
| `side.crease` | Sharp body-side crease, nose corner to quarter scoop |
| `side.shoulder` | Soft rounded crest above the crease |
| `side.tuck` | Lower crease where the side turns under |
| `side.sill` | Bottom edge of the rocker |
| `side.front_lower` | Bottom edge of fender and front valance, wheel opening to centerline |
| `side.rear_lower` | Bottom edge of quarter and rear valance, wheel opening to centerline |
| `arch.front` | Wheel opening lip, front to rear |
| `arch.rear` | Wheel opening lip, front to rear |
| `roof.rail` | Roof edge over the side glass, then the sail crest down to the deck corner |
| `sail.base` | Where the sail panel meets the quarter panel |
| `belt` | Foot of the side glass |
| `hood.outline` | Hood, left half, from the nose round to the rear centre |
| `cowl.outline` | Cowl panel between hood and windshield, left half |
| `glass.windshield` | Exposed glass, left half, foot then head |
| `glass.rear` | Exposed glass, left half, head then foot |
| `glass.door` | Door glass, seen square to the side |
| `glass.quarter` | Swing-out quarter window |
| `door.outline` | Door skin edge, clockwise from the belt |
| `decklid.outline` | Deck lid, left half: front edge, side seam, lip, rear face |
| `ducktail.lip` | Top of the upturned lip, centre to body side |
| `tail.panel` | Concave panel between lid and bumper, left half |
| `grille.opening` | Bright surround, outer edge, left half |
| `headlamp.scoop` | Edge of the fender extension round the outer lamp: top inner, top outer, outer, bottom |
| `fender.extension_seam` | Seam between fender and extension, hood gap to wheel side |
| `bumper.front` | Top edge of the blade, centre round to the tip |
| `bumper.rear` | Top edge, centre round to the tip |
| `scoop.quarter` | Mouth of the quarter scoop, faces forward; the panel ahead of it dips in 1.2 in at the lip |
| `scoop.hood` | Footprint on the hood, left half, front to rear |
| `scoop.hood_top` | Crown of the scoop on the centerline |
| `louver.frame` | Louver frame, left half, head then foot |
| `spoiler.wing` | Wing plan, left half, leading edge then trailing edge |
| `stripe.rocker` | Centre line of the stripe, 2.3 in tall, wheel opening to wheel opening |
| `inside.firewall` | Engine side, left half: cowl, side, toe |
| `inside.front_rail` | Underside, centre line of the rail, 3.4 in wide and 4.5 in deep |
| `inside.rear_rail` | Underside, centre line of the rail, 3.0 in wide and 4.0 in deep; kicked up to clear the axle (`50-rear-axle.md`) |
| `inside.rocker` | Inner face of the rocker box: bottom, top |
| `inside.floor` | Top of the floor pan, 18 in to the side of the centerline. Between X 17 and -17 the trunk floor drops to Z 17.5 behind Y 121.5, round the fuel tank's rim (`80-chassis.md`) |
| `inside.tunnel` | Crown of the tunnel, on the centerline; 17 in wide at the floor in front, 11 in at the rear seat |
| `inside.tower` | Shock tower, outside faces: inner wall from the rail up, then the cap. The wall is where the upper arm's shaft bolts on (`60-front-end.md`) |
| `inside.apron` | Top flange of the apron, where the fender bolts down |
| `inside.radiator_support` | Outline, left half |
| `brace.export` | Centre line of one leg, tower to firewall; one pressing, 2.2 in wide, the legs meet in the middle |
| `bar.monte_carlo` | Centre line of the tube, 1.1 in diameter |

#### Cross sections

The outside skin at ten stations. X is outboard, Z up. The front-wheel and rear-wheel sections stop at the wheel opening lip.

| Section | Where | Y | X | Z | Conf |
| --- | --- | --- | --- | --- | --- |
| `section.m032` | brow over the outer lamp | -32 | 0 | 29 | C |
| `section.m032` | brow over the outer lamp | -32 | 10 | 29 | C |
| `section.m032` | brow over the outer lamp | -32 | 20 | 28.95 | C |
| `section.m032` | brow over the outer lamp | -32 | 20.7 | 28.9 | C |
| `section.m032` | brow over the outer lamp | -32 | 25 | 28.8 | C |
| `section.m032` | brow over the outer lamp | -32 | 29 | 28.35 | C |
| `section.m032` | brow over the outer lamp | -32 | 29.4 | 27.2 | C |
| `section.m032` | brow over the outer lamp | -32 | 29.3 | 24 | C |
| `section.m032` | brow over the outer lamp | -32 | 29 | 20 | C |
| `section.m032` | brow over the outer lamp | -32 | 28 | 16.5 | C |
| `section.m032` | brow over the outer lamp | -32 | 25 | 12 | C |
| `section.m027` | front of the fender | -27 | 0 | 33.7 | C |
| `section.m027` | front of the fender | -27 | 10 | 33.2 | C |
| `section.m027` | front of the fender | -27 | 20.9 | 31.4 | C |
| `section.m027` | front of the fender | -27 | 21.5 | 31.4 | C |
| `section.m027` | front of the fender | -27 | 25 | 30.8 | C |
| `section.m027` | front of the fender | -27 | 28.5 | 29.85 | C |
| `section.m027` | front of the fender | -27 | 31.3 | 28.6 | C |
| `section.m027` | front of the fender | -27 | 32.4 | 26.6 | C |
| `section.m027` | front of the fender | -27 | 32.3 | 24 | C |
| `section.m027` | front of the fender | -27 | 32.1 | 20 | C |
| `section.m027` | front of the fender | -27 | 31 | 16.5 | C |
| `section.m027` | front of the fender | -27 | 28 | 12.1 | C |
| `section.y000` | front wheel | 0 | 0 | 35.35 | C |
| `section.y000` | front wheel | 0 | 10 | 35.1 | C |
| `section.y000` | front wheel | 0 | 18 | 34.5 | C |
| `section.y000` | front wheel | 0 | 22.8 | 33.8 | C |
| `section.y000` | front wheel | 0 | 23.3 | 33.8 | C |
| `section.y000` | front wheel | 0 | 27 | 33.3 | C |
| `section.y000` | front wheel | 0 | 30.5 | 32.4 | C |
| `section.y000` | front wheel | 0 | 33.4 | 30.8 | C |
| `section.y000` | front wheel | 0 | 34.5 | 29 | C |
| `section.y000` | front wheel | 0 | 35.2 | 27.5 | C |
| `section.y000` | front wheel | 0 | 34.7 | 26.9 | C |
| `section.y000` | front wheel | 0 | 35.2 | 26.1 | C |
| `section.y025` | cowl | 25 | 0 | 35.8 | C |
| `section.y025` | cowl | 25 | 12 | 35.5 | C |
| `section.y025` | cowl | 25 | 24.5 | 34.6 | C |
| `section.y025` | cowl | 25 | 26 | 34.5 | C |
| `section.y025` | cowl | 25 | 29 | 34.1 | C |
| `section.y025` | cowl | 25 | 32 | 33.1 | C |
| `section.y025` | cowl | 25 | 33.6 | 31.8 | C |
| `section.y025` | cowl | 25 | 34.5 | 29.5 | C |
| `section.y025` | cowl | 25 | 34.85 | 27.55 | C |
| `section.y025` | cowl | 25 | 34.2 | 26.3 | C |
| `section.y025` | cowl | 25 | 33.7 | 21 | C |
| `section.y025` | cowl | 25 | 34.4 | 15 | C |
| `section.y025` | cowl | 25 | 33.6 | 11.2 | C |
| `section.y025` | cowl | 25 | 32 | 8.6 | C |
| `section.y058` | door middle | 58 | 0 | 50.2 | C |
| `section.y058` | door middle | 58 | 10 | 49.9 | C |
| `section.y058` | door middle | 58 | 18 | 49.1 | C |
| `section.y058` | door middle | 58 | 22 | 48.2 | C |
| `section.y058` | door middle | 58 | 24.1 | 47.4 | C |
| `section.y058` | door middle | 58 | 24.5 | 45.9 | C |
| `section.y058` | door middle | 58 | 26.4 | 42 | C |
| `section.y058` | door middle | 58 | 28.4 | 38 | C |
| `section.y058` | door middle | 58 | 29.8 | 33.8 | C |
| `section.y058` | door middle | 58 | 30.8 | 33.8 | C |
| `section.y058` | door middle | 58 | 32.4 | 33.2 | C |
| `section.y058` | door middle | 58 | 33.6 | 31.9 | C |
| `section.y058` | door middle | 58 | 34.5 | 29.5 | C |
| `section.y058` | door middle | 58 | 34.85 | 27.3 | C |
| `section.y058` | door middle | 58 | 34.2 | 26.2 | C |
| `section.y058` | door middle | 58 | 33.7 | 21 | C |
| `section.y058` | door middle | 58 | 34.4 | 15 | C |
| `section.y058` | door middle | 58 | 33.6 | 11.2 | C |
| `section.y058` | door middle | 58 | 32 | 8.6 | C |
| `section.y080` | lock pillar | 80 | 0 | 49.55 | C |
| `section.y080` | lock pillar | 80 | 10 | 49.2 | C |
| `section.y080` | lock pillar | 80 | 18 | 48.3 | C |
| `section.y080` | lock pillar | 80 | 22 | 47.3 | C |
| `section.y080` | lock pillar | 80 | 24.4 | 46.4 | C |
| `section.y080` | lock pillar | 80 | 24.6 | 45 | C |
| `section.y080` | lock pillar | 80 | 26.4 | 41.4 | C |
| `section.y080` | lock pillar | 80 | 28.3 | 37.8 | C |
| `section.y080` | lock pillar | 80 | 29.8 | 33.9 | C |
| `section.y080` | lock pillar | 80 | 30.8 | 33.9 | C |
| `section.y080` | lock pillar | 80 | 32.5 | 33.3 | C |
| `section.y080` | lock pillar | 80 | 33.65 | 31.9 | C |
| `section.y080` | lock pillar | 80 | 34.5 | 29.5 | C |
| `section.y080` | lock pillar | 80 | 34.85 | 27.2 | C |
| `section.y080` | lock pillar | 80 | 34.2 | 26.2 | C |
| `section.y080` | lock pillar | 80 | 33.7 | 21 | C |
| `section.y080` | lock pillar | 80 | 34.4 | 15 | C |
| `section.y080` | lock pillar | 80 | 33.6 | 11.2 | C |
| `section.y080` | lock pillar | 80 | 32 | 8.6 | C |
| `section.y095` | behind the quarter window | 95 | 0 | 47.2 | C |
| `section.y095` | behind the quarter window | 95 | 12 | 46.7 | C |
| `section.y095` | behind the quarter window | 95 | 19.6 | 45.5 | C |
| `section.y095` | behind the quarter window | 95 | 22 | 44.6 | C |
| `section.y095` | behind the quarter window | 95 | 24 | 43.2 | C |
| `section.y095` | behind the quarter window | 95 | 26.6 | 39.2 | C |
| `section.y095` | behind the quarter window | 95 | 29 | 35.4 | C |
| `section.y095` | behind the quarter window | 95 | 32 | 35.5 | C |
| `section.y095` | behind the quarter window | 95 | 34.6 | 35.3 | C |
| `section.y095` | behind the quarter window | 95 | 35.15 | 34.7 | C |
| `section.y095` | behind the quarter window | 95 | 35.45 | 32.6 | C |
| `section.y095` | behind the quarter window | 95 | 35.6 | 30 | C |
| `section.y095` | behind the quarter window | 95 | 35.65 | 28 | C |
| `section.y095` | behind the quarter window | 95 | 35.5 | 20 | C |
| `section.y108` | rear wheel | 108 | 0 | 43.7 | C |
| `section.y108` | rear wheel | 108 | 12 | 43.2 | C |
| `section.y108` | rear wheel | 108 | 20.1 | 42.2 | C |
| `section.y108` | rear wheel | 108 | 21.6 | 41.5 | C |
| `section.y108` | rear wheel | 108 | 23.3 | 39.8 | C |
| `section.y108` | rear wheel | 108 | 25.3 | 37.4 | C |
| `section.y108` | rear wheel | 108 | 27.2 | 35.4 | C |
| `section.y108` | rear wheel | 108 | 31 | 35.55 | C |
| `section.y108` | rear wheel | 108 | 35.1 | 35.4 | C |
| `section.y108` | rear wheel | 108 | 35.6 | 34.75 | C |
| `section.y108` | rear wheel | 108 | 35.8 | 32.6 | C |
| `section.y108` | rear wheel | 108 | 35.85 | 30.2 | C |
| `section.y108` | rear wheel | 108 | 35.9 | 28 | C |
| `section.y108` | rear wheel | 108 | 35.9 | 26.6 | C |
| `section.y122` | foot of the rear glass | 122 | 0 | 39.6 | C |
| `section.y122` | foot of the rear glass | 122 | 12 | 39.1 | C |
| `section.y122` | foot of the rear glass | 122 | 20.9 | 37.9 | C |
| `section.y122` | foot of the rear glass | 122 | 22.6 | 36.6 | C |
| `section.y122` | foot of the rear glass | 122 | 25.3 | 34.6 | C |
| `section.y122` | foot of the rear glass | 122 | 29 | 34.95 | C |
| `section.y122` | foot of the rear glass | 122 | 33.6 | 35.05 | C |
| `section.y122` | foot of the rear glass | 122 | 34.05 | 34.4 | C |
| `section.y122` | foot of the rear glass | 122 | 34.25 | 32.3 | C |
| `section.y122` | foot of the rear glass | 122 | 34.3 | 29.5 | C |
| `section.y122` | foot of the rear glass | 122 | 34.35 | 26 | C |
| `section.y122` | foot of the rear glass | 122 | 34.1 | 20 | C |
| `section.y122` | foot of the rear glass | 122 | 33.9 | 15.6 | C |
| `section.y122` | foot of the rear glass | 122 | 33.4 | 11.8 | C |
| `section.y141` | tail | 141 | 0 | 34.1 | C |
| `section.y141` | tail | 141 | 14 | 33.9 | C |
| `section.y141` | tail | 141 | 22 | 33.5 | C |
| `section.y141` | tail | 141 | 26.5 | 33.8 | C |
| `section.y141` | tail | 141 | 31 | 34.35 | C |
| `section.y141` | tail | 141 | 31.6 | 33.8 | C |
| `section.y141` | tail | 141 | 31.9 | 32.2 | C |
| `section.y141` | tail | 141 | 31.98 | 29.5 | C |
| `section.y141` | tail | 141 | 32 | 27 | C |
| `section.y141` | tail | 141 | 32 | 22 | C |
| `section.y141` | tail | 141 | 31.5 | 18.5 | C |
| `section.y141` | tail | 141 | 30.2 | 15.9 | C |

#### Half widths from above

A dash means the body has no such edge at that station. Waist is the widest point of the side; edge is the hood edge, roof edge, sail crest or lid edge, whichever is there.

| Plan | Sill | Waist | Waist Z | Shoulder | Glass foot | Edge | Top center Z | Conf |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| -38 | — | — | — | — | — | — | 28.76 | C |
| -33 | — | — | — | — | — | 20.6 | 32.21 | C |
| -27 | — | 32.41 | 26.6 | 31.3 | — | 21.2 | 33.65 | C |
| -20 | — | 33.7 | 26.8 | 31.8 | — | 22 | 34.35 | C |
| -10 | — | 34.8 | 27.2 | 33 | — | 22.5 | 35 | C |
| 0 | — | 35.2 | 27.5 | 33.4 | — | 22.9 | 35.35 | C |
| 10 | — | 34.95 | 27.6 | 33.5 | — | 23.7 | 35.55 | C |
| 25 | 32.0 | 34.85 | 27.6 | 33.6 | — | — | 35.8 | C |
| 40 | 32.0 | 34.85 | 27.5 | 33.6 | 29.9 | — | 43.13 | C |
| 58 | 32.0 | 34.85 | 27.3 | 33.6 | 29.8 | 24.08 | 50.2 | C |
| 70 | 32.0 | 34.85 | 27.2 | 33.6 | 29.8 | 24.4 | 50.3 | C |
| 80 | 32.0 | 34.85 | 27.2 | 33.66 | 29.8 | 24.4 | 49.55 | C |
| 90 | 32.0 | 35.3 | 26.9 | 34.5 | — | 24.2 | 48.2 | C |
| 95 | — | 35.65 | 27.4 | 34.6 | — | 24 | 47.2 | C |
| 100 | — | 35.9 | 28 | 35 | — | 23.8 | 46 | C |
| 108 | — | 35.9 | 28 | 35.1 | — | 23.3 | 43.7 | C |
| 115 | — | 35.36 | 27.5 | 34.7 | — | 22.9 | 41.6 | C |
| 122 | — | 34.35 | 27 | 33.6 | — | 22.6 | 39.6 | C |
| 130 | — | 33.3 | 26.6 | 32.6 | — | 22.4 | 36.95 | C |
| 135 | — | 32.7 | 26.3 | 31.9 | — | 22.2 | 35.2 | C |
| 141 | — | 32 | 26 | 31 | — | 22 | 34.1 | C |
| 145 | — | 31.5 | 24.9 | — | — | — | 32.91 | C |
| 148 | — | 30.5 | 24 | — | — | — | 23.89 | C |

#### How it looks

- **Profile.** Long hood, short tail. The hood runs nearly flat and drops over the last 10 in to a nose that leans forward. The roof peaks over the driver's head (Y 65), then falls in one almost straight line to the base of the ducktail at Y 141, where it turns up 1.7 in to a sharp lip at Y 144. From that lip the tail slopes *down and back* to the bumper: the lip overhangs nothing, the bumper is the rearmost point.
- **Nose from above.** A shallow V: the middle of the hood and bumper is 6 in ahead of the headlamps' outer edge. The hood carries a sharp ridge down its middle, two flats meeting in a low V from the nose to the cowl, dying out 7 in to either side. Outboard of the ridge the hood stays nearly flat and rolls off only near the fenders.
- **Side.** One sharp crease (`side.crease`) runs from the nose corner through fender and door at about knee height and dies at the bottom of the quarter scoop. Above it the side is full and turns over at `side.shoulder` to a wide, nearly flat ledge at the foot of the side glass, 5 in inboard of the body side: that ledge is what makes the car look broad-hipped. The shoulder is a stamped line, not a round: sharp along the fender's top from the headlamp brow to the cowl and up the quarter's kick-up behind the door, a little softer across the door's top. Panel gaps read dark. Just below the crease the side tucks in 1.1 in, then swells out again to `side.tuck`, where it turns under to the rocker. It is a shallow hollow, strongest between Z 19 and 25.
- **Quarter swell.** Behind the scoop the crease is gone. The side bulges out over the rear wheel to the car's widest point (half width 35.9 in at Y 100 to 108), then tapers evenly to 32.0 in at the tail.
- **Hip.** Behind the door the shoulder kicks up to Z 35.4 and runs back nearly level, a crisp edge round a flat ledge, out to 35.1 in over the rear wheel and in to 31 in at the tail, where it meets the ducktail lip. Below it the quarter's side is almost upright down to the swell. Taken from the blueprint's back view; Ford's own section was not found.
- **Scoop.** The door's upper side panel carries on 8 in past the door and dives inboard. The quarter skin starts again at Y 92 as a raised, C-shaped lip, and the gap between is the black mouth. It goes nowhere.
- **Fastback.** The rear glass is flush with the roof. Outboard of it the roof rolls over a soft crest (`roof.rail`) and falls as the sail panel to a valley (`sail.base`) where it meets the top of the quarter. Crest and valley close up as they run back and meet at the deck lid's front corners.
- **Wheel openings.** Round-topped, flattened slightly, each with a square turned-in lip and a thin bright moulding round it. A 26 in tire just fills the front one: as drawn it clears the fender and apron straight ahead and turned to 34 degrees, and touches the apron at 38.
- **Front.** One wide black-mesh opening with a bright surround. The inner lamps sit in the mesh near its ends. The outer lamps sit 7 in further back, each deep in a body-colored fender extension whose edge sweeps back like a scoop. Blade bumper, no guards: a flat top, a crisp front edge, a face that leans back from a crease to a tight roll under. Turn lamps below it, body-colored valance. Over each outer lamp the fender's edge is a sharp forward brow, and the lamp sits deep in its pocket.
- **Tail.** A shallow concave panel with three upright red lenses each side, each in its own bright bezel, and the gas cap in the middle. The deck lid wraps over the ducktail and 4.5 in down the tail face. Bumper a blade like the front one, its top just below the tail panel, with a plate recess; valance below with a back-up lamp and a pair of tips each side.
- **Hood scoop.** Not the shaker that pokes through the hood: a separate cover bolted on, open at the front, dying away to the rear, flat on top with a sharp edge all round and straight sides, with a turn indicator lamp at each rear corner facing the driver. No drawing of it was found, so its size is an estimate.
- **Color.** Laser Red: hood, roof, quarters, fenders, doors, lid, valances, fender and quarter extensions, mirror. Matte black: stripes, louvers, wing and pedestals, grille mesh. Chrome: bumpers, grille surround, lens bezels, glass mouldings, wheel opening mouldings, the Mustang scripts, handles, gas cap rim, louver hinges. Satin black: aprons, radiator support, firewall, braces.
- **Under the hood.** The tower caps stand 2 in below the hood, so the shock absorber studs come within 0.1 in of it. The export brace is a flat V from both tower caps back to the middle of the cowl, above the engine. The Monte Carlo bar is a thin tube straight across in front, cap to cap.

### Part tree

```parttree
body | Body, SportsRoof | - | asset:mustang_body
  body.unibody | Unibody (welded) | -
    body.unibody.shell | Roof, pillars, quarter panels and tail panel | paint_laser_red
    body.unibody.scoop_{lh,rh} | {Left,Right} quarter panel scoop | paint_laser_red
    body.unibody.floor | Floor pan, tunnel and trunk floor | paint_primer_red
    body.unibody.rocker_{lh,rh} | {Left,Right} rocker | paint_laser_red
    body.unibody.rails | Front and rear rails and crossmembers | paint_primer_red
    body.unibody.firewall | Firewall and cowl box | paint_satin_black
    body.unibody.apron_{lh,rh} | {Left,Right} front apron and shock tower | paint_satin_black
    body.unibody.radiator_support | Radiator support | paint_satin_black
  body.hood | Hood | -
    body.hood.panel | Hood panel | paint_laser_red
    body.hood.scoop | Hood scoop | paint_laser_red
    body.hood.turn_lamp_{lh,rh} | {Left,Right} turn indicator lamp in the scoop | lens_amber
    body.hood.pin_plate_{lh,rh} | {Left,Right} hood pin scuff plate | chrome
    body.hood.striker | Hood striker | zinc_plated
  body.hood_hinge_{lh,rh} | {Left,Right} hood hinge and spring | zinc_dichromate
  body.hood_latch | Hood latch | zinc_plated
  body.hood_latch_support | Hood latch support | paint_satin_black
  body.hood_pin_{lh,rh} | {Left,Right} hood pin | chrome | threaded
  body.hood_clip_{lh,rh} | {Left,Right} hood pin clip and lanyard | chrome
  body.cowl_panel | Cowl vent panel | paint_laser_red
  body.wiper_{lh,rh} | {Left,Right} wiper arm and blade | paint_satin_black
  body.fender_{lh,rh} | {Left,Right} front fender | paint_laser_red
    body.fender_{lh,rh}.stripe_rocker | {Left,Right} rocker stripe, fender | paint_matte_black
    body.fender_{lh,rh}.script | {Left,Right} Mustang script | chrome
    body.fender_{lh,rh}.arch_moulding | {Left,Right} front wheel opening moulding | chrome_trim
  body.fender_extension_{lh,rh} | {Left,Right} fender extension, round the outer headlamp | paint_laser_red
  body.splash_shield_front_{lh,rh} | {Left,Right} front splash shield | rubber_black
  body.splash_shield_rear_{lh,rh} | {Left,Right} rear splash shield, behind the wheel | rubber_black
  body.valance_front | Front valance | paint_laser_red
  body.parking_lamp_{lh,rh} | {Left,Right} front turn and parking lamp | lens_amber
  body.marker_front_{lh,rh} | {Left,Right} front side marker | lens_amber
  body.grille | Grille | -
    body.grille.mesh | Grille insert | paint_matte_black
    body.grille.surround | Grille surround moulding | chrome
    body.grille.emblem | Tri-bar pony emblem | chrome
  body.headlamp_{lh,rh} | {Left,Right} headlamps | -
    body.headlamp_{lh,rh}.door | Outer headlamp door | paint_laser_red
    body.headlamp_{lh,rh}.ring_outer | Outer lamp retaining ring | chrome
    body.headlamp_{lh,rh}.lamp_outer | Outer sealed beam, high and low | lens_white | unit
    body.headlamp_{lh,rh}.ring_inner | Inner lamp retaining ring | chrome
    body.headlamp_{lh,rh}.lamp_inner | Inner sealed beam, high only | lens_white | unit
  body.bumper_front | Front bumper | chrome
  body.bumper_front_bracket_{lh,rh} | {Left,Right} front bumper bracket | paint_satin_black
  body.door_{lh,rh} | {Left,Right} door | -
    body.door_{lh,rh}.shell | Door shell | paint_laser_red
    body.door_{lh,rh}.glass | Door glass | glass
    body.door_{lh,rh}.handle | Outside door handle | chrome
    body.door_{lh,rh}.lock | Door lock cylinder | chrome
    body.door_{lh,rh}.latch | Door latch | zinc_plated
    body.door_{lh,rh}.belt_seal | Belt weatherstrip | rubber_black
    body.door_{lh,rh}.stripe_rocker | {Left,Right} rocker stripe, door | paint_matte_black
  body.door_hinge_{lh,rh}_upper | {Left,Right} upper door hinge | paint_laser_red
  body.door_hinge_{lh,rh}_lower | {Left,Right} lower door hinge, with the check strap | paint_laser_red
  body.door_striker_{lh,rh} | {Left,Right} door striker | zinc_plated
  body.door_seal_{lh,rh} | {Left,Right} door opening weatherstrip | rubber_black
  body.mirror | Left outside mirror | paint_laser_red
  body.windshield | Windshield | glass
  body.windshield_moulding | Windshield moulding | chrome
  body.quarter_window_{lh,rh} | {Left,Right} swing-out quarter window | glass
  body.quarter_window_seal_{lh,rh} | {Left,Right} quarter window weatherstrip | rubber_black
  body.rear_window | Rear window | glass
  body.rear_window_moulding | Rear window moulding | chrome
  body.emblem_{lh,rh} | {Left,Right} pony emblem on the roof side | chrome
  body.deck_lid | Deck lid | -
    body.deck_lid.panel | Deck lid panel | paint_laser_red
    body.deck_lid.letters | MUSTANG letters | chrome
    body.deck_lid.latch | Deck lid latch | zinc_plated
  body.deck_lid_hinge_{lh,rh} | {Left,Right} deck lid hinge | paint_laser_red
  body.deck_lid_torsion_bar_{lh,rh} | {Left,Right} deck lid torsion bar | steel_machined
  body.deck_lid_seal | Deck lid weatherstrip | rubber_black
  body.deck_lid_striker | Deck lid striker | zinc_plated
  body.spoiler | Rear spoiler | -
    body.spoiler.wing | Spoiler wing | paint_matte_black
    body.spoiler.pedestal_{lh,rh} | {Left,Right} pedestal | paint_matte_black
    body.spoiler.retainer_{lh,rh} | {Left,Right} retainer plate, outside | steel_stamped
    body.spoiler.pivot_plate_{lh,rh} | {Left,Right} pivot plate, inside | steel_stamped
    body.spoiler.gasket_{lh,rh} | {Left,Right} pedestal gasket | rubber_black | gasket
  body.louver | Rear window louvers | -
    body.louver.slats | Louver frame and slats | paint_matte_black
    body.louver.gasket | Louver edge gasket | rubber_black | gasket
    body.louver.hinge_{lh,rh} | {Left,Right} louver hinge | chrome
    body.louver.latch_{lh,rh} | {Left,Right} louver latch | paint_matte_black
  body.quarter_extension_{lh,rh} | {Left,Right} quarter panel extension, at the ducktail's end | paint_laser_red
  body.tail_lamp_{lh,rh} | {Left,Right} tail lamp | -
    body.tail_lamp_{lh,rh}.housing | Tail lamp housing | steel_stamped
    body.tail_lamp_{lh,rh}.bezel_inner | Inner bezel | chrome
    body.tail_lamp_{lh,rh}.bezel_middle | Middle bezel | chrome
    body.tail_lamp_{lh,rh}.bezel_outer | Outer bezel | chrome
    body.tail_lamp_{lh,rh}.lens_inner | Inner lens | lens_red
    body.tail_lamp_{lh,rh}.lens_middle | Middle lens | lens_red
    body.tail_lamp_{lh,rh}.lens_outer | Outer lens | lens_red
  body.gas_cap | Pop-open gas cap | chrome
  body.marker_rear_{lh,rh} | {Left,Right} rear side marker | lens_red
  body.bumper_rear | Rear bumper | chrome
  body.bumper_rear_bracket_{lh,rh} | {Left,Right} rear bumper bracket | paint_satin_black
  body.valance_rear | Rear valance | paint_laser_red
  body.backup_lamp_{lh,rh} | {Left,Right} back-up lamp | lens_clear
  body.stripe_rocker_{lh,rh} | {Left,Right} rocker stripe, quarter panel | paint_matte_black
  body.arch_moulding_rear_{lh,rh} | {Left,Right} rear wheel opening moulding | chrome_trim
  body.export_brace | Export brace | paint_satin_black
  body.monte_carlo_bar | Monte Carlo bar | paint_satin_black
```

### Fasteners

Where a note gives a kit's piece count, that is the count of everything in the bag: bolts, nuts, washers and clips together. It is not a bolt count, so the row stays `TBD` unless a source shows the split.

| Group ID | Fastener | Qty | Size / head (tool) | Torque | Order | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `body.hood.hinge_bolt` | Hood to hinge bolts | 4 | Not published | Standard Grade 5/8 fastener torque by diameter | any | C | S7010 S7011 | Worked out, not stated: the hood and hinge kit has 10 bolts and 4 U-nuts, six bolts take the six apron nuts, and that leaves four. Check on the car. |
| `body.hood_hinge_{lh,rh}.bolt` | {Left,Right} hood hinge to apron bolts | 3 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S7010 S7011 | A set of six hinge nuts in the aprons, three a side. |
| `body.hood_latch_support.bolt` | Hood latch support bolts | 3 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S7012 |  |
| `body.hood_latch.bolt` | Hood latch bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | A kit for the latch and striker together has 6 pieces (S7017). |
| `body.hood.striker.bolt` | Hood striker bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | See the latch. |
| `body.hood.scoop.nut` | Hood scoop nuts, from under the hood | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — |  |
| `body.hood.pin_plate_{lh,rh}.screw` | {Left,Right} scuff plate screws | TBD | Not published | No published torque | any | U | — |  |
| `body.cowl_panel.screw` | Cowl vent panel screws | TBD | Not published | No published torque | any | U | — |  |
| `body.fender_{lh,rh}.apron_bolt` | {Left,Right} fender to apron bolts, along the top | 6 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S7013 S7014 | Two makers sell the car set as twelve. |
| `body.fender_{lh,rh}.lower_bolt` | {Left,Right} fender to rocker bolts, at the bottom rear | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | A 1968 owner found two (S7019). The 1969-70 kit for both fenders has 44 pieces (S7017). |
| `body.fender_{lh,rh}.cowl_bolt` | {Left,Right} fender to hinge pillar bolts, at the rear | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — |  |
| `body.fender_{lh,rh}.support_bolt` | {Left,Right} fender to radiator support bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — |  |
| `body.fender_extension_{lh,rh}.nut` | {Left,Right} fender extension nuts | TBD | Not published | No published torque | any | U | — |  |
| `body.splash_shield_front_{lh,rh}.bolt` | {Left,Right} front splash shield bolts | 4 | Not published | No published torque | any | C | S7016 | An 8-piece set of hex head bolts for both sides. |
| `body.splash_shield_rear_{lh,rh}.bolt` | {Left,Right} rear splash shield bolts | TBD | Not published | No published torque | any | U | — | A 12-piece kit for both sides; what the pieces are is not stated (S7017). |
| `body.valance_front.bolt` | Front valance bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | An 18-piece kit, and 4 more for the outer supports (S7017). |
| `body.parking_lamp_{lh,rh}.screw` | {Left,Right} turn lamp screws | TBD | Not published | No published torque | any | U | — | A 4-piece kit for both (S7017). |
| `body.grille.screw` | Grille screws | TBD | Not published | No published torque | any | U | — |  |
| `body.headlamp_{lh,rh}.door.screw` | {Left,Right} headlamp door screws | TBD | Not published | No published torque | any | U | — | A 12-piece kit for both (S7017). |
| `body.headlamp_{lh,rh}.ring_outer.screw` | {Left,Right} outer retaining ring screws | TBD | Not published | No published torque | any | U | — |  |
| `body.headlamp_{lh,rh}.ring_inner.screw` | {Left,Right} inner retaining ring screws | TBD | Not published | No published torque | any | U | — |  |
| `body.bumper_front.bolt` | Front bumper bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | A 22-piece kit of capped bolts, nuts and crush washers. Another seller's car set is 8 bumper bolts, 8 nuts and 2 outer bolts, without saying which bumper they fit (S7017). |
| `body.bumper_front_bracket_{lh,rh}.bolt` | {Left,Right} front bumper bracket bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — |  |
| `body.bumper_rear.bolt` | Rear bumper bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | A 12-piece kit (S7017). |
| `body.bumper_rear_bracket_{lh,rh}.bolt` | {Left,Right} rear bumper bracket bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — |  |
| `body.door_hinge_{lh,rh}_upper.bolt` | {Left,Right} upper hinge bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — |  |
| `body.door_hinge_{lh,rh}_lower.bolt` | {Left,Right} lower hinge bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — |  |
| `body.door_striker_{lh,rh}.screw` | {Left,Right} door striker screws | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — |  |
| `body.mirror.screw` | Mirror screws | TBD | Not published | No published torque | any | U | — |  |
| `body.fender_{lh,rh}.script.nut` | {Left,Right} Mustang script nuts | TBD | Not published | No published torque | any | U | S7021 S7022 | A pin-on script: pins through the fender, a push-on tube nut on each. The pins were not counted. |
| `body.fender_{lh,rh}.arch_moulding.clip` | {Left,Right} front wheel opening moulding clips | TBD | Not published | No published torque | any | U | — |  |
| `body.arch_moulding_rear_{lh,rh}.clip` | {Left,Right} rear wheel opening moulding clips | TBD | Not published | No published torque | any | U | — |  |
| `body.deck_lid.hinge_bolt` | Deck lid to hinge bolts | 4 | Not published | Standard Grade 5/8 fastener torque by diameter | any | C | S7007 | Two show at the right hinge in the spoiler maker's photograph; the left is taken as the same. |
| `body.deck_lid_striker.bolt` | Deck lid striker bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — |  |
| `body.spoiler.pedestal_{lh,rh}.nut` | {Left,Right} pedestal nuts, from inside the trunk | 2 | Not published | No published torque | any | B | S7007 | On studs screwed into the pedestal, each with a spin washer and a rubber cap. |
| `body.spoiler.pedestal_{lh,rh}.pivot_bolt` | {Left,Right} wing angle bolt | 1 | Not published | No published torque | single | B | S7007 | Allen head. Slackening both sets the wing's angle. |
| `body.spoiler.retainer_{lh,rh}.screw` | {Left,Right} retainer plate screws | 3 | Not published | No published torque | any | B | S7007 |  |
| `body.spoiler.pivot_plate_{lh,rh}.screw` | {Left,Right} pivot plate screws | 3 | Not published | No published torque | any | B | S7007 |  |
| `body.louver.hinge_{lh,rh}.roof_screw` | {Left,Right} louver hinge to roof screws | 2 | Not published | No published torque | any | B | S7008 | Large oval-head Phillips, stainless, into rivet nuts. |
| `body.louver.hinge_{lh,rh}.frame_screw` | {Left,Right} louver hinge to frame screws | TBD | Not published | No published torque | any | U | — | Mentioned, but missing from the kit's parts list (S7008). |
| `body.louver.latch_{lh,rh}.screw` | {Left,Right} louver latch screws | 2 | Not published | No published torque | any | B | S7008 | Small flat-head Phillips, black, into rivet nuts in the sill. |
| `body.tail_lamp_{lh,rh}.nut` | {Left,Right} tail lamp nuts, from inside the trunk | TBD | Not published | No published torque | any | U | — | A 16-piece kit for both (S7017). |
| `body.tail_lamp_{lh,rh}.lens_screw` | {Left,Right} tail lens screws | TBD | Not published | No published torque | any | U | — | A 12-piece kit for both (S7017). |
| `body.valance_rear.bolt` | Rear valance bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — |  |
| `body.quarter_extension_{lh,rh}.nut` | {Left,Right} quarter extension nuts | TBD | Not published | No published torque | any | U | — | A 24-piece kit for both (S7017). |
| `body.export_brace.tower_bolt` | Export brace to shock tower bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | Bags seen only by piece count: 16 for a whole brace, 1967-73, and 4 for the cowl end alone, 1969-70 (S7020). The split of neither is given. |
| `body.export_brace.cowl_bolt` | Export brace to cowl bolts | TBD | Not published | Standard Grade 5/8 fastener torque by diameter | any | U | — | See the tower bolts. |
| `body.monte_carlo_bar.bolt` | Monte Carlo bar bolts | 4 | Not published | Standard Grade 5/8 fastener torque by diameter | any | B | S7015 | Two a side, each with a lock nut: sold as four bolts and four nuts for 1965-70. |

| Part ID | Thread / drive (tool) | Torque | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `body.hood_pin_{lh,rh}` | Not published | No published torque | C | S7003 | One a side in Ford's picture. Set the height so the clip just slides through with the hood latched. |

No group is order-dependent: every panel is hung loose, aligned, then tightened.

### Parts in the way

| Blocked part | Comes off first | Comes off with it | Why | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `body.hood` | `body.hood_clip_{lh,rh} elec.harness.turn_hood_lh elec.harness.turn_hood_rh` | — | The clips hold the hood down on its pins, and two wires run to the turn indicators in its scoop | C | S7003 |
| `body.hood_hinge_{lh,rh}` | `body.hood` | — | The hood's weight and the hinge spring hang on it | U | — |
| `body.hood_latch_support` | `body.hood_latch` | — | The latch bolts to the support | U | — |
| `body.fender_{lh,rh}` | `body.headlamp_{lh,rh}.lamp_outer body.fender_extension_{lh,rh} body.splash_shield_rear_{lh,rh} body.bumper_front body.valance_front` | `body.marker_front_{lh,rh}` | Two bolts hide behind the headlamp and two join the valance (a 1968; taken as the same) | C | S7019 |
| `body.fender_extension_{lh,rh}` | `body.headlamp_{lh,rh}.door` | — | The door covers its fixings | U | — |
| `body.headlamp_lh.lamp_outer` | `body.headlamp_lh.door body.headlamp_lh.ring_outer elec.c24` | — | Behind the door and ring, and unplugged | U | — |
| `body.headlamp_rh.lamp_outer` | `body.headlamp_rh.door body.headlamp_rh.ring_outer elec.c26` | — | Behind the door and ring, and unplugged | U | — |
| `body.headlamp_lh.lamp_inner` | `body.headlamp_lh.ring_inner elec.c25` | — | Behind the ring, and unplugged | U | — |
| `body.headlamp_rh.lamp_inner` | `body.headlamp_rh.ring_inner elec.c27` | — | Behind the ring, and unplugged | U | — |
| `body.valance_front` | `body.bumper_front` | `body.parking_lamp_{lh,rh}` | The bumper hangs in front of it | U | — |
| `body.valance_rear` | `body.bumper_rear` | `body.backup_lamp_{lh,rh}` | The bumper hangs in front of it | U | — |
| `body.deck_lid` | `body.spoiler` | — | The wing stands on the lid | B | S7007 |
| `body.rear_window_moulding` | `body.louver` | — | The louvers cover it | B | S7008 |
| `body.rear_window` | `body.louver body.rear_window_moulding` | — | Under the louvers and moulding | B | S7008 |
| `body.windshield` | `body.windshield_moulding` | — | Under the moulding | U | — |
| `body.windshield_moulding` | `body.wiper_{lh,rh}` | — | The arms lie across it | U | — |
| `body.cowl_panel` | `body.wiper_{lh,rh} body.hood` | — | The wiper arms come through it and the hood's rear edge overhangs it | U | — |

### Supplies

| Supply ID | When | Kind | Item | Conf | Src |
| --- | --- | --- | --- | --- | --- |
| `body_helper` | `body.hood body.door_{lh,rh} body.deck_lid` | tool | A second person, and tape on the painted edges | U | — |
| `body_spoiler_gasket` | `body.spoiler` | part | Pedestal gaskets, sealing washers and stud caps | B | S7007 |
| `body_louver_allen` | `body.louver.hinge_{lh,rh}` | tool | Allen wrench and 11 mm wrench, only if a rivet nut has to be replaced | B | S7008 |
| `body_seal` | `body.windshield body.rear_window` | sealant | Windshield sealer | U | — |

### Procedures

No Ford body manual could be read, so except for the spoiler and louvers these are the order the parts allow, not Ford's printed steps.

**Hood.** 1. Pull both clips, open the hood and tape the corners nearest the cowl. 2. Unplug the scoop's turn indicators. 3. Mark round both hinges on the hood. 4. With a helper, take out the two bolts a side and lift the hood off. Refit to the marks, lower it slowly and check the gaps before latching. Setting: fore-and-aft and side to side at the hood bolts, rear height at the hinge-to-apron bolts, front height at the rubber bumpers.

**Hood hinge.** Hood off first. Take out three bolts. *Caution: the spring is strong; keep fingers out of the links.*

**Grille and headlamps.** 1. Unscrew the headlamp doors. 2. Retaining rings off, lamps forward, unplug. 3. Unscrew the grille and lift it out with its emblem. Do not turn the two aiming screws on each lamp.

**Front bumper.** Support it, unbolt it from its brackets, and draw it straight forward.

**Front fender.** 1. Front bumper, headlamps, fender extension and valance off. 2. Splash shield behind the wheel off. 3. Unplug the side marker. 4. Tape the door's front edge. 5. Lower rear bolts, hinge pillar bolts, radiator support bolts. 6. Last, the six along the apron; lift the fender up and forward. Refit loose, set the door gap, then the hood gap.

**Door.** 1. Open it and support it under the middle. 2. Mark round the hinges. 3. Release the check strap. 4. Unplug any wiring. 5. Hinge bolts out, door straight back. Setting: hinge bolts at the pillar move the door fore-and-aft and up and down; at the door they move it in and out; the striker sets how it closes.

**Deck lid.** 1. Spoiler off. 2. Mark round the hinges. 3. Two bolts a side, lid off. *Caution: the torsion bars are wound up; prop the hinges before the last bolt.*

**Spoiler** (S7007). 1. Open the lid; pull the rubber caps. 2. Two nuts a side. 3. Lift the wing straight up, with both gaskets. Refit with sealing washers under the gaskets. Set the angle with the two Allen bolts.

**Louvers** (S7008). Release both latches to swing them up for cleaning. To remove: with a helper, take out the two long screws at each hinge and lift the set off. *Caution: the roof gaskets are handed.*

**Export brace and Monte Carlo bar.** Car level on its wheels. Unbolt and lift out, bar first. Leave the last bolts loose on refitting until every one has started; if the holes do not line up, the towers have moved.

### Check on the car

- The Mustang script's place on the fender and the rocker stripe's height, both taken from the owner's photographs.
- Every count marked `TBD`, starting with the bumpers, export brace, door hinges, tail lamps and hood scoop. The kits' piece counts are in the notes.
- The hood scoop's size and place.
- The paint code on the can.
- Whether the mirrors are a pair.
- Whether the louvers have six slats; counted in a small photograph.
- The hood-to-hinge bolts, worked out from a kit as two a side.
- Not found: any thread size, any body torque, the hood latch and hinge drawings, and the weatherstrip sections.

### Sources

Two limits. The parts sellers' pages refused to be opened, so S7010 to S7018 and S7020 were read only as search results: titles and summaries. And the pictures in S7003 and S7009 were measured by eye on a grid.

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S7001 | AMA specifications, Mustang Boss 302 fastback (Ford) | Ford specification sheet | 1969-1/2 | https://over-drive-magazine.com/wp-content/uploads/2023/11/1969-FORD-Mustang-Boss-302-1-29.pdf |
| S7002 | 1969 Ford Mustang sales catalog | Ford brochure | 1969 | https://cdn.shopify.com/s/files/1/0628/3352/4921/files/FordImages-1969-Ford-Mustang-V1-e8af8783.pdf |
| S7003 | 1969 Ford Performance Buyer's Digest, the Mustang page: side, front and rear views | Ford brochure | 1969 | https://cdn.shopify.com/s/files/1/0628/3352/4921/files/FordImages-1969-Ford-Performance-Buyers-Guide-1-8C-32ff29de.pdf |
| S7004 | FIA recognition form 5249, 1969 Mustang 351 Fastback | Manufacturer's homologation form | 1969 | https://historicdb.fia.com/sites/default/files/car_attachment/1649336401/homologation_form_number_5249_group_1.pdf |
| S7006 | Frame chart, 1970 Ford Mustang, on the Boss 302 Registry | Frame-shop chart | 1970 | https://www.boss302.com/framed.php |
| S7007 | Scott Drake C9ZZ-6344210-KR rear spoiler instructions | Reproduction maker | 1969-70 | https://images.carid.com/scott-drake/items/pdf/c9zz-6344210-kr-installation-instructions.pdf |
| S7008 | National Parts Depot rear window louver instructions, C9ZZ-6344268-K | Reproduction maker | 1969-70 | https://www.custommustangs.com.au/assets/brochures/C9ZZ-6344268-K.pdf |
| S7009 | Four-view line drawing, 1969 Mustang Mach 1 | Drawing, undimensioned | 1969 | https://getoutlines.com/blueprints/16194/1969-ford-mustang-mach-1-coupe-blueprints |
| S7010 | AMK F-144 hood and hinge kit: 10 bolts and washers, 4 U-nuts | Kit listing | 1969-70 | https://www.cjponyparts.com/amk-products-hood-and-hinges-hardware-kit-1969-1970/p/F144/ |
| S7011 | AMK F-1482 hood hinge nuts in the fender aprons, 6 | Kit listing | 1968-70 | https://www.cjponyparts.com/68-70-hood-hinge-nuts-in-fender-aprons-6-hardware-only-1968-1970/p/F1482/ |
| S7012 | AMK F-157 hood latch support bolts, 3 | Kit listing | 1969-70 | https://www.cjponyparts.com/69-70-hood-latch-support-bolts-3-hardware-only-1969-1970/p/F157/ |
| S7013 | Scott Drake fender bolt U-nuts, 12 | Kit listing | 1969-70 | https://www.cjponyparts.com/set-of-12-short-fender-bolt-u-nuts-mustang/p/HW6173/ |
| S7014 | NotcHead fender bolt kit, 12 pieces | Kit listing | 1965-70 | https://www.cjponyparts.com/notchead-12-piece-fender-bolt-kit-mustang/p/HW5527/ |
| S7015 | Monte Carlo bar hardware: 4 bolts, 4 lock nuts | Kit listing | 1965-70 | https://www.cjponyparts.com/mounting-hardware-monte-carlo-bar-black-set-mustang-1965-1970/p/HW2911/ |
| S7016 | AMK F-135 front fender splash shield kit, 8 | Kit listing | 1969-70 | https://www.cjponyparts.com/69-70-front-of-fender-splash-shields-8-hardware-only-1969-1970/p/F135/ |
| S7017 | Other 1969 AMK body kits listed there, by piece count only | Kit listings | 1969-70 | https://www.cjponyparts.com/amk-products-master-body-kit-1969/p/MBK5/ |
| S7018 | Rear spoiler assembly: 36 in between mounts | Parts listing | 1969-70 | https://www.cjponyparts.com/rear-spoiler-assembly-concours-mustang/p/RS4/ |
| S7019 | Fender removal, a 1968 owner's account | Forum | 1968 | https://mustangforums.com/forum/classic-mustangs-tech/564060-68-fender-removal.html |
| S7020 | Export brace hardware: whole set, 16 pieces; cowl end only, 4 pieces (p/EBB261) | Kit listings | 1967-73 | https://www.cjponyparts.com/amk-products-export-brace-mounting-hardware-stainless-steel-set-1967-1973/p/F3850/ |
| S7021 | Scott Drake fender emblem, Mustang script, pin-on, C9ZZ-16098-A | Parts listing | 1969-73 | https://www.cjponyparts.com/scott-drake-fender-emblem-mustang-script-pin-on-mustang-1969-1973/p/EMS10/ |
| S7022 | Emblem tube nut set, for pin-on script fender emblems | Kit listing | 1965-70 | https://www.cjponyparts.com/emblem-tube-nut-set-1965-1970/p/HW123/ |
