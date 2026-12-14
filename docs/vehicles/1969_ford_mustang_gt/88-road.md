## On the road

How the car goes in the live simulation (`src/sim/road.ts`). The tachometer and speedometer are worked out exactly from the gears, the axle and the tire. Idle is `eng.carb.spec.idle_speed` (650 rpm). How fast the engine revs and the car gathers speed are educated guesses, not worked out from power or weight: they make it rev from idle to the red line in about 0.9 s in neutral and reach 60 mph in about 8 s flat out. **Ford published no red line or cranking speed for this car.**

| Dim ID | Dimension | Value | Conf | Src | Notes |
| --- | --- | --- | --- | --- | --- |
| `road.cranking` | Starter cranking speed | 180 rpm | C | S8801 | Ford gives 140–220 rpm for its 4 in starter on the 1993 Mustang's small block; no 1969 figure was found |
| `road.redline` | Most the engine is run to | 6000 rpm | U | — | Not published. The FIA form's "maximum rpm", 4800, is the peak-power speed (S4002). 6000 is where the drawn tachometer's red starts (75-interior, "What moves") |
| `road.tire_diameter` | Tire rolling diameter | 25.92 in | C | S8803 | From 778 revolutions a mile, for Goodyear's reproduction of its E70-14 Custom Wide Tread. The drawn tire is 26.0 in (`raxle.layout.tire_diameter`) |
| `road.rev_up` | Engine revving up in neutral, gas floored | 7000 rpm/s | U | — | A guess |
| `road.rev_down` | Engine dropping back in neutral, off the gas | 2700 rpm/s | U | — | A guess |
| `road.pull` | Pull flat out in top gear, low in the rev range | 0.22 g | U | — | A guess. Lower gears pull harder by their ratios, up to the tires' grip |
| `road.top_speed` | Top speed | 115 mph | U | — | A guess; sets the air drag |

### Sources

| Src | Source | Type | Years | URL |
| --- | --- | --- | --- | --- |
| S8801 | Ford Mustang workshop manual, section 03-06, starting system: normal cranking speed for the 4 in starter | Ford service manual | 1993 | https://www.fordservicecontent.dealerconnection.com/pubs/content/~WSPB/~MUS~LEN/19/SPB36013.HTM |
| S8803 | Goodyear Custom Wide Tread E70-14 reproduction tire listing: 25.92 in, 8.25 in section, 778 revolutions a mile | Tire retailer, maker's figures | — | https://www.corvettedepot.ca/goodyear-custom-wide-tread-redline-e70-14-475024 |
