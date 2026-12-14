# 1969 Ford Mustang GT SportsRoof — vehicle reference

The engineering reference for the Mustang in the simulator: one file per system in this folder, read in name order as one document by `npm run spec`. The formats are the F-150 reference's (`docs/VEHICLE_SPEC.md`, "How to read this document"; the parser's rules are in `docs/ARCHITECTURE.md`), and so are the rules: no guessed counts, no guessed torque, left and right as seen from the driver's seat.

**Confidence.** A: a Ford or component-maker publication covering 1969, or the same figure in Ford manuals either side of it. B: one adjacent-year Ford manual; or Chilton, Motor, Haynes, a specialist rebuilder, a catalog or a kit's piece count. C: a forum, a single weak source, or read off a drawing or photograph. U: no source.

**Standard torque.** `Standard Grade 5/8 fastener torque by diameter` is the table under that heading in `docs/VEHICLE_SPEC.md`: a general value, not a Ford specification.

## The car

The owner's brief (`docs/brief/MUSTANG_BRIEF.md`) decides what is on the car, even where a 1969 GT left the factory otherwise. Each section lists where the sources differ.

| Item | This car |
| --- | --- |
| Body | 1969 Mustang GT SportsRoof (fastback), Laser Red Pearl with matte black stripes, louvers and rear spoiler |
| Engine | 351 Windsor 4V, "M" code, 290 hp, firing order 1-3-7-2-6-5-4-8 |
| Carburetor | Autolite 4300 four-barrel |
| Ignition | Autolite single-point distributor, counterclockwise |
| Transmission | Ford Toploader 4-speed, close ratio (2.32, 1.69, 1.29, 1.00; reverse 2.32) |
| Rear axle | Ford 9-inch, 3.25 or 3.50 |
| Steering and brakes | Bendix linkage power steering; power front discs, rear drums |
| Equipment | SelectAire air conditioning, speed control, tachometer, black leather high-back buckets and console |

## Where everything sits

Vehicle frame, inches: X = 0 on the centerline with +X the car's left, Y = 0 at the front wheel centers with +Y toward the rear, Z = 0 on the ground. The engine, transmission and their mounts lean down toward the rear together. The body, interior, chassis and electrical models are drawn in this frame; every other model is drawn about its own datum and placed by the rows below.

| Dim ID | Dimension | Value | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `car.wheelbase` | Wheelbase | 108.0 in | U | — | The body section carries the published figure |
| `car.tire_radius` | Wheel centers above the ground | 13.0 in | U | — | Half the drawn tire's diameter |
| `car.layout.engine_setback` | Rear face of the cylinder block behind the front wheel centers | 12.0 in | U | — | Puts cylinders 2 and 3 between the shock towers |
| `car.layout.crank_height` | Crankshaft center above the ground, at the rear face of the block | 14.8 in | U | — | |
| `car.layout.powertrain_angle` | Engine and transmission, tipped down toward the rear | 4.12 deg | C | S1003 | |
| `car.layout.engine_plate` | Engine rear plate, between the block and the bellhousing | 0.08 in | U | — | |
| `car.layout.firewall` | Firewall behind the front wheel centers, behind the engine (`body.dash_front`) | 18.2 in | U | — | |
