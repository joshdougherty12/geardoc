# R10 - 300 six (4.9L) engine: published dimensions and fastener counts

Vehicle: 1986 Ford F-150, 4.9L / 300 CID inline six, 1-bbl Carter YFA.
Compiled 2026-12-08 by web research only. Nothing here was measured or guessed.

**Read this first**

- Source quality: **A** = Ford or component-maker publication; **B** = specialist reference, parts-maker or parts-catalog listing with stated data; **C** = forum post, single unsourced page, or something read off a photo.
- "**snippet only**" = the value was seen in a search-engine summary of the page; the page itself could not be opened (ford-trucks.com, napaonline.com, oreillyauto.com, jegs.com, finditparts.com and cjponyparts.com all returned HTTP 403 to the fetch tool). Treat snippet-only values one grade lower than the letter shown.
- **The one solid find is the Ford Racing "Basic Engine Dimensions" chart [S1]**: bore spacing, deck height, journal diameters, rod length and piston compression height for both the 240 and the 300, printed by Ford.
- **No Ford industrial (CSG-649) spec sheet or installation drawing could be found online.** Foley Engines sells the CSG-649 service manual as a paid PDF; it was not opened. So overall length / width / height, crank-centreline-to-pan-rail, cam centre distance and gear diameters remain NOT FOUND from any A or B source.
- **Most Part 2 fastener counts are still NOT FOUND.** Retailer pages that carry Fel-Pro's "bolt hole quantity" attribute refused the fetch tool, and no hardware-kit listing for the 240/300 valve cover, pushrod cover or timing cover turned up.
- Rows marked "derived" are plain arithmetic on a published number and are labelled as such.
- Housekeeping: the fetch tool automatically cached three PDFs and one JPEG it retrieved in its own session folder under `~/.claude/projects/.../tool-results/`. Nothing was saved into this project apart from this file.

---

## Part 1 - Dimensions

### 1-2. Bore spacing, deck height, and the rest of the Ford Racing row

| Item | Value | Q | Source URL | Verbatim quote / how obtained |
|---|---|---|---|---|
| Cylinder bore spacing, 300 | **4.480 in** | A | [S1] https://www-performanceparts.app.ford.com/download/pdfs/EngineDimensions.pdf | Ford Racing "BASIC ENGINE DIMENSIONS (INCHES) Gasoline Engines", columns "DISPLACEMENT YEARS BORE STROKE BORE SPACING MAIN JOURNAL DIA. ROD JOURNAL DIA. CON ROD LENGTH (MEAN) DECK HEIGHT PISTON COMP HT". Row: "300 I-6 1965-96 4.000 3.980 4.480 2.399 2.123 6.210 10.000 1.757". PDF opened and read. |
| Cylinder bore spacing, 240 | 4.480 in | A | [S1] | Row: "240 I-6 1965-72 4.000 3.180 4.480 2.399 2.123 6.795 10.000 1.605" |
| Block deck height, 300 | **10.000 in** | A | [S1] | Same 300 row, "DECK HEIGHT" column = 10.000 |
| Block deck height, 240 | 10.000 in (same block height as the 300) | A | [S1] | Same 240 row = 10.000. The 240 and 300 differ in stroke, rod length and piston compression height, not deck height. |
| Bore x stroke, 300 | 4.000 x 3.980 in | A | [S1] | 300 row |
| Bore x stroke, 240 | 4.000 x 3.180 in | A | [S1] | 240 row |
| Main journal diameter (240 and 300) | 2.399 in | A | [S1] | both rows |
| Rod journal diameter (240 and 300) | 2.123 in | A | [S1] | both rows |
| Connecting rod length (mean), 300 | 6.210 in | A | [S1] | 300 row |
| Connecting rod length (mean), 240 | 6.795 in | A | [S1] | 240 row |
| Piston compression height, 300 | 1.757 in | A | [S1] | 300 row |
| Piston compression height, 240 | 1.605 in | A | [S1] | 240 row |
| Centre of cyl. 1 to centre of cyl. 6 | 22.400 in (derived: 5 x 4.480) | A (derived) | [S1] | Arithmetic on the published spacing; assumes equal spacing between all six bores, which the single "bore spacing" figure implies but the chart does not state. |
| Piston crown below deck at TDC, 300 | 0.043 in (derived: 10.000 - 3.980/2 - 6.210 - 1.757) | A (derived) | [S1] | Arithmetic only; Ford does not print this figure in the chart. |
| Deck height, forum agreement | "240/300 block deck height is 10.00"" ; "Deck Height: 10.000" | C, snippet only | ford-trucks.com threads 601352, 1421455, 1289852 (HTTP 403) | Agrees with [S1]. |

### 3. Overall size, block length, weight

| Item | Value | Q | Source URL | Verbatim quote / how obtained |
|---|---|---|---|---|
| Overall engine length / width / height | **NOT FOUND** in any A or B source | - | - | Ford Racing's swap-size chart in [S1] covers only the 4.6L, 302/351W/460 and 5.0L Ti-VCT, not the six. |
| Block length, front face to rear face | 725 mm / 28.56 in (one 1971 300, poster's own measurement) | C, snippet only | https://www.ford-trucks.com/forums/601352-300-dimensions.html , https://www.ford-trucks.com/forums/1421455-looking-for-engine-dimensions.html , https://www.ford-trucks.com/forums/1289852-300-i6-dimensions.html (one of these; 403) | Search summary: "FRT-FACE-OF-BLOCK to REAR-FACE-OF-BLOCK: 725 mm / 28.56"". Which thread it came from could not be confirmed. Plausibility check only: 22.40 in between end bore centres [S1] leaves about 3.1 in at each end. |
| Rear block face to water pump pulley | "about 30 inches" | C, snippet only | same threads | Search summary; the poster adds "sorry best I could do". |
| Bellhousing mounting face to water pump flange | 32 in | C, snippet only | same threads | Search summary; other posters "doubted each other's numbers". |
| Water pump height (industrial 300 variants) | Two versions: 3-5/8 in and 4-1/4 in "WP Height" | B | [S2] https://sageparts.com/content/Sheet/FORD-300-ENGINE-ProductSheet.pdf | Sage Parts RAMPTECH product sheet (PDF opened): "Complete Early Applications with 3-5/8" Water Pump Height"; "Complete Late Applications with 4-1/4" Water Pump Height, Including High Mount Fan Applications". What the height is measured from is not stated. Industrial engines only; which one a 1986 truck pump matches is not stated. |
| Valve cover height (aftermarket steel cover for 1965-87 240/300) | 3-1/4 in | B/C | [S3] https://shop.broncograveyard.com/240_300-Chrome-Valve-Cover/productinfo/20780 | "The valve cover has two breather holes and is baffled. Height: 3-1/4"" ; "Valve Cover Hole Style: 1.25" Push-In Type" ; "Valve Cover Mounting Style: Perimeter Bolt". Aftermarket part, not the Ford stamping. |
| Engine weight | NOT FOUND in any A or B source | - | - | Forum only: "300's weigh about 490 pounds" (C, snippet only, ford-trucks.com). R2 already records a forum claim of 495 lb dry attributed to Ford Power Products. |
| Crank centreline to pan rail; centreline to pan bottom | NOT FOUND | - | - | - |
| Flywheel weight (manual truck flywheel) | 30.00 lb | B | [S4] https://www.phoenixfriction.com/p-30013-fw107-flywheel-ford-bronco-f150-f250-f350-l6-49l-300cid.aspx | "Flywheel Weight (lbs)": "30.00" |

A search summary also attributed "473 pounds ... 36.3"L, 27.17"H and 24.7"" to a page at powertechengines.pages.dev. **When the page was opened it contained no engine data at all** (unrelated spam). Do not use those numbers; they are listed only so nobody re-finds and trusts them.

### 4. Camshaft location and timing gears

| Item | Value | Q | Source URL | Verbatim quote / how obtained |
|---|---|---|---|---|
| Drive type | Two direct-meshing helical gears, no chain | B | https://en.wikipedia.org/wiki/Ford_straight-six_engine [S5]; Cloyes 2764S listing (snippet only) | Wikipedia: "These engines employed seven main bearings and used long-wearing timing gears instead of a chain or belt." Cloyes listing: "Helical Gear Drive for 65-83 Ford 240-300 6cyl". |
| Cam gear / crank gear tooth count | 58 / 29 (C5AZ-6256-A plastic cam gear, C5AZ-6306-B crank gear) | C, snippet only | ford-trucks.com timing-gear threads 1711372, 68464, 71889 (403) | Search summary: "C5AZ-6256-A - Camshaft gear - F100/250 2x4 and cars = 58 tooth plastic; C5AZ 6306-B - Crankshaft gear - F100/250 2x4 and cars = 29 tooth". See Conflicts: the same post lists a second pair. |
| Cam gear material (industrial reman) | Steel | B | [S2] | "All steel industrial timing gears" |
| Cam-to-crank centre distance | NOT FOUND | - | - | - |
| Gear pitch or outside diameters | NOT FOUND | - | - | - |

### 5. Crankshaft, flywheel, clutch

| Item | Value | Q | Source URL | Verbatim quote / how obtained |
|---|---|---|---|---|
| Main bearings | 7 | B | [S5] | "employed seven main bearings" |
| Main and rod journal diameters | 2.399 in / 2.123 in | A | [S1] | see section 1-2 |
| Main cap / journal widths, crank overall length | NOT FOUND | - | - | - |
| Crank flange bolt holes | **6** | B | [S4] | "Number of Crankshaft Bolt Holes": "6" |
| Crank flange bolt circle | **3.000 in** | B | [S4] | "Crankshaft Bolt Circle Diameter": "3.000"" |
| Flywheel ring gear teeth (manual, 4.9L truck) | **164** | B | [S4] | "Number Of Teeth": "164". Part is Phoenix Friction FW107, "Equivalent to: Ford E0TZ-6375-A", "used with a Standard (Manual) Transmission only". No model years are printed on the page. |
| Flywheel ring gear outside diameter | **14.250 in** | B | [S4] | Ring gear outside diameter "14.250"" |
| Clutch sizes the flywheel accepts | 10 in and 11 in pressure plates | B | [S4] | "Used with 10" and 11" Pressure Plates." Which size this truck has is R5's topic. |
| Pressure plate bolt circle and thread | 12.375 in, 3/8-16 | B | [S4] | bolt circle "12.375"", thread size "3/8" x 16" |
| Flywheel step | 0.000 in (flat) | B | [S4] | "Flywheel Step": "0.000"" |
| Crank mating surface to pressure plate mounting surface | 0.980 in | B | [S4] | "Crankshaft Mating Surface to Pressure Plate Mounting Surface": "0.980"" |
| Balance | Neutral (no external weight) | B | [S4] | "Weighted for Externally Balanced Engine": "No" |
| Flywheel bolt thread | 7/16-20 (lengths 0.6875 in or 1.0 in listed) | B, snippet only | https://www.partcatalog.com/products/atp-parts-zx-1006-clutch-flywheel-bolt | Search summary of an ATP ZX-1006 listing for a 1996 F-150 4.9L: "6 Clutch Flywheel Bolts; Bolt Measurements: either 7/16 - 20 x .6875" or 7/16 - 20 x 1.0"". Not shown for 1986. |
| A second catalog figure for "outer diameter" | 10 in with 164 teeth (ATP Z-288, 1986 F-150 manual 4.9L) | B, snippet only | https://www.partcatalog.com/products/atp-parts-z-288-clutch-flywheel | "Teeth: 164; Outer Diameter: 10"". See Conflicts. |

### 6. Cylinder head, head bolts, head gasket

| Item | Value | Q | Source URL | Verbatim quote / how obtained |
|---|---|---|---|---|
| Head length / width / thickness, valve spacing | NOT FOUND | - | - | - |
| Combustion chamber | 78 cc, "D-shaped" | B | [S6] https://www.enginelabs.com/news/straightforward-fords-indestructible-inline-six-cylinder-explained/ | "a notably larger 78cc D-shaped combustion chamber design up top" (EngineLabs, Micah Wright, May 9 2023). The article does not say which years. |
| Head fastener count | 14 | B, snippet only | https://www.cjponyparts.com/arp-hex-head-stud-kit-6-cylinder-240-300/p/HBK1524001/ (403) | ARP 152-4001 stud kit listing: "enough studs, hex heads and washers to replace all fourteen (14) in your inline engine". |
| Head bolt thread and length | NOT FOUND | - | - | One marketplace listing gave "Thread Size 3/8"-16 UNC" for ARP 152-4001; unreliable, see Conflicts. ARP's own page was not reached. ARP 152-3601 did not appear in any result. |
| Head gasket bore (Fel-Pro 1024, 240/300) | 4.180 in | B (Fel-Pro data on a retailer page, opened) | [S7] https://www.rockauto.com/en/moreinfo.php?pk=119607 | "Bore Size (in.)": "4.180 IN"; "Cylinder Bore Diameter": "4.180 IN". The same page also has "Head Gasket Bore": "4.2 IN" (rounded). |
| Head gasket thickness (Fel-Pro 1024) | 0.039 in compressed | B | [S7]; JEGS / Summit listings (snippet only) | [S7]: "Thickness": "0.039 IN" and "Head Gasket Manufactured Thickness": "0.0415-0.0485" IN". Search summaries of other listings: "Compressed Thickness .039''". |
| Head gasket volume / construction | 8.9 cc; steel core laminate, pre-flattened steel wire combustion seal | B | [S7] | "Combustion Chamber Volume (cc)": "8.900"; "Material": "Steel core laminate" |

### 7. Valves, pushrods, lifters

| Item | Value | Q | Source URL | Verbatim quote / how obtained |
|---|---|---|---|---|
| Intake valve: head / stem / overall length | 45.2 mm / 8.7 mm / 120.7 mm (= 1.780 / 0.343 / 4.752 in, converted) | B/C | [S8] https://s3-us-west-2.amazonaws.com/ejc-guidebook2/FORD/4_9_OHV.HTML | EJC Performance Shops guidebook, page opened. Table row "Intake 45.2 8.7 120.7 1 [groove]" for "1985-1992 Bronco and 1985-1996 E150 ... F150 ...". Units are not labelled on the page; the magnitudes are millimetres. |
| Exhaust valve: head / stem / overall length | 39.6 mm / 8.7 mm / 120.7 mm (= 1.559 / 0.343 / 4.752 in, converted) | B/C | [S8] | Row "Exhaust 39.6 8.7 120.7 1" |
| Pushrod length and diameter (stock replacement) | 10.136 in long, 5/16 in diameter, 12 per engine | B, snippet only | https://www.jegs.com/i/comp-cams-249-7866-12-high-energy-pushrod-set-ford-240-300ci-1965-84 (403) | Search summary of the Comp Cams 7866-12 listing: "5/16'' diameter and 10.136'' length (stock length)", 12 per package, "1965-84 Ford 240-300". 1985-86 engines not named in the listing. |
| Lifters | 12 hydraulic flat tappets (Elgin HL-1900) | B | [S9] https://catalog.elginind.com/engine/ford-industrial/lifters-tappets/37973398-960b-40d0-a177-bc520804e1c8 | Elgin catalog page "FORD INDUSTRIAL 300CID (4.9L) GAS 1965-96", opened: HL-1900 hydraulic lifter, quantity 12. No dimensions printed. |
| Lifter diameter | Nominal 0.875 in class | B, snippet only | https://stockwiseauto.com/melling-f1900rf16-engine-valve-lifter | Melling F1900RF16 ".875 Inch Retro-Fit Hydraulic Roller Lifter" listed for Ford 300. A roller retro-fit part, quoted only as evidence of the bore size. |
| Rocker ratio, spring OD and free length, tappet height | NOT FOUND | - | - | - |

### 8. Pistons, rods, threads, damper

| Item | Value | Q | Source URL | Verbatim quote / how obtained |
|---|---|---|---|---|
| Piston compression height, 300 | 1.757 in | A | [S1] | see section 1-2 |
| Piston pin offset | NOT FOUND | - | - | - |
| Rod big-end width | NOT FOUND | - | - | - |
| Rod bolt thread | NOT FOUND | - | - | An ARP rod bolt kit for the 240/300 exists (cjponyparts.com listing, 403); thread not seen. |
| Main cap bolt thread | NOT FOUND | - | - | ARP main stud kit 152-5401 exists (summitracing.com listing, not opened). |
| Flywheel bolt thread | 7/16-20 | B, snippet only | see section 5 | - |
| Damper diameter, crank snout diameter, pulley diameter | NOT FOUND | - | - | - |
| Damper belt grooves (industrial) | 2-groove and 3-groove balancers both exist | B | [S2] | "Ford 300, 2 Groove Balancer" / "Ford 300, 3 Groove Balancer" |

### 9. Spark plug

| Item | Value | Q | Source URL | Verbatim quote / how obtained |
|---|---|---|---|---|
| Motorcraft number and interchange | Motorcraft SP420 = BSF42C; interchanges Autolite 45 / AP45 | B | [S10] https://www.rockauto.com/en/moreinfo.php?pk=1017130 | Page opened: "MOTORCRAFT SP420"; "OEM / Interchange Numbers: 45, AP45, BSF42C"; "Copper". Fitment to the 1986 carbureted 300 was **not** confirmed on this page. |
| Thread | 18 mm (18 x 1.5) | B, snippet only | https://www.napaonline.com/en/p/ASP45 (403) | Search summary of the NAPA Autolite 45 listing: "18 mm thread size". Another retailer: "18mm x 1.50". |
| Seat | Tapered | B, snippet only | same | "tapered seat" |
| Hex | 13/16 in | B, snippet only | same | "13/16 in. hex size" |
| Reach | 0.468 in (NAPA) or 0.460 in (another listing) | B, snippet only | same; supercheapauto listing | See Conflicts. |
| Maker's own catalog page | NOT FOUND | - | - | Ford's Motorcraft spark plug PDF redirected to a shop page with no data; autolite.com was not reached. |

### 10. Filter, drain plug, pan, pumps, thermostat

| Item | Value | Q | Source URL | Verbatim quote / how obtained |
|---|---|---|---|---|
| Oil filter thread | 3/4-16 (Wix 51515) | B, snippet only | https://oreillyauto.com/detail/c/wix/wix-oil-filter/wix0/51515 ; wixfilters.com 51515 pages | Search summary: thread size "3/4-16 Inch"; Summit mirror "3/4 in.-16", height "5.197 in."; a cross-reference site gives about 3.82 in outer diameter. That 51515 is the FL-1A equivalent was not checked in this session. |
| Oil drain plug thread | NOT FOUND | - | - | Not reached. |
| Oil pan depth; front or rear sump | NOT FOUND | - | - | - |
| Sump capacity (general statements) | "six-quart oil sump" [S6] vs "5 qts w/ filter" (f150hub.com) | B | [S6]; https://www.f150hub.com/specs/ford-300.html | See Conflicts. R1 holds the factory figure. |
| Distributor housing diameter | NOT FOUND | - | - | - |
| Fuel pump mounting hole spacing | NOT FOUND | - | - | - |
| Water pump inlet / outlet sizes, fan hub bolt circle | NOT FOUND | - | - | Only the two pump heights in section 3. |
| Thermostat diameter | NOT FOUND | - | - | Not reached. |

### 11. Bellhousing

| Item | Value | Q | Source URL | Verbatim quote / how obtained |
|---|---|---|---|---|
| Pattern | Same as the Ford small-block V8 (289/302/351W) | B/C | [S11] https://en.wikipedia.org/wiki/List_of_Ford_bellhousing_patterns ; [S5] | [S11] section "Later Small Block V8 pattern" lists "240 I6" and "300 4.9 I6". [S5] (250 section): shares its pattern with the 302 and 351 Windsor "and the 240 and 300 inline-six". Neither statement carries a citation. |
| Bellhousing-to-block bolt count | 6 (stated for the small-block pattern, not separately for the six) | C | [S11] | "had 6 bolts holding bellhousing to block" (said of the 289). |
| Bolt thread | 7/16-14 x 1-3/4 in | A (already in R2, 1980 factory table) | - | Not re-sourced here. |
| Starter location | NOT FOUND | - | - | - |
| Bolt-pattern coordinates | NOT FOUND | - | - | Ford Racing's clutch/bellhousing tech sheet (https://performanceparts.ford.com/download/pdfs/Clutch_Transmission_Bellhousing_Tech.pdf, opened) covers only alignment checks for V8 Mustangs. |

### 12. Carter YFA

| Item | Value | Q | Source URL | Verbatim quote / how obtained |
|---|---|---|---|---|
| Mounting stud spacing | 75 mm centre to centre (= 2.95 in, converted) | C, snippet only | https://www.walmart.com/ip/699159686 | Replacement-carburetor listing: "Mounting Stud Measure:75mm(Center To Center)". A clone part, not Carter data. |
| Air horn inside diameter | 48 mm | C, snippet only | same | "Choke Air Horn Inner Diameter:48mm". This is an inside diameter; it does not confirm or contradict the commonly quoted 2-5/16 in air cleaner flange (outside) figure. |
| "Air inlet bore" | 43 mm | C, snippet only | same | Listing's term; meaning not defined. |
| Overall height, stud thread, throttle bore, air cleaner stud thread, air cleaner diameter | NOT FOUND | - | - | R3 holds a forum-only 1-11/16 in throttle bore. |
| Carburetor identity | Carter YF/YFA 1-bbl until 1987 EFI | B | [S5] | "used a single-barrel Autolite 1100/1101 (or Carter YF/A) carburetor until the introduction of electronic fuel injection in 1987" |

---

## Part 2 - Fastener counts

| Ref | Item | Count | Q | Source URL | How obtained |
|---|---|---|---|---|---|
| a | Valve cover bolts | **NOT FOUND** | - | [S3] image https://shop.broncograveyard.com/images/cfr_performance_HZ-9357-C_1.jpg | The only cover photo opened (aftermarket chrome cover, one three-quarter view) shows a scalloped perimeter flange with bolt tabs in the recesses and two 1.25 in holes in the top, but the far side is hidden and the tabs on the near side cannot be counted reliably. No count taken. Rear stud: NOT FOUND. Fel-Pro VS13049C / VS50178R pages returned 403. |
| b | Pushrod (side) cover screws | 6 | C, snippet only | ford-trucks.com side-cover threads 989895, 925889, 1105315, 567604 (403) | Search summary of one owner's post: "six bolts out, all is well". One anecdote; engine year not given. The Fel-Pro set for the 240/300 cover is **PS13809C** ("Cork Grommets Included"), not PS13145R; MAHLE/Clevite equivalent PS39570. Grommet quantity was not shown. |
| c | Timing (front) cover bolts | **NOT FOUND** | - | https://www.dormanproducts.com/p-62927-635-109.aspx | Dorman 635-109 aluminium cover page (opened): "Mounting Hardware Included: Yes", "Timing Cover; Gasket; Seal", "Length: 14 in", "Width (in): 2 in"; no hole count. Fel-Pro TCS45008 appears to be a V8 set (JEGS summary: "Ford/Mercury 3.6L/4.3L/4.7L/5.0L/5.8L"); the correct Fel-Pro number for the 300 was not confirmed. |
| d | Crank pulley to damper bolts | 3 (not confirmed for the 300) | C, snippet only | https://fordsix.com/threads/harmonic-balancer-question-replacement.63349/latest ; ford-trucks.com damper threads (403) | fordsix.com poster on a **200** six: "the 3 bolts will need to be removed". ford-trucks poster, engine not stated: "the three bolts going into the harmonic balancer". Another ford-trucks post says "the crank pulley on the 240/300 is the harmonic balancer" (one piece). See Conflicts. |
| e | Cam thrust plate bolts | Nothing new | - | - | R1 already has the factory wording "through the two openings in the camshaft gear". |
| f | Fuel pump mounting screws | **NOT FOUND** | - | - | - |
| g | Water outlet bolts / water pump bolts | Nothing new | - | - | R2 already has 2 (figure-derived) and 4 (Ford parts catalog). |
| h | Intake-to-exhaust manifold joint fasteners | **NOT FOUND** | - | - | - |
| i | Starter mounting bolts, manual bellhousing | **NOT FOUND** | - | - | - |
| j | Front engine mount to block bolts per side | **NOT FOUND** | - | - | - |
| k | Carter YFA air horn / choke plate / throttle plate screws | Nothing new | - | - | R3 already records the 6-or-7 disagreement. |
| l | Duraspark II cap and adapter retention | **NOT FOUND** | - | - | Not reached. |
| m | Thermactor ports in the head and plug thread | **NOT FOUND** | - | - | Not reached; R2 already records that forums disagree. |
| - | Flywheel-to-crank bolts | 6 | B | [S4] | "Number of Crankshaft Bolt Holes": "6" |
| - | Head fasteners | 14 | B, snippet only | cjponyparts.com ARP 152-4001 listing | "all fourteen (14)" |
| - | Lifters / pushrods | 12 / 12 | B | [S9]; Comp Cams 7866-12 listing (snippet only) | Elgin quantity 12; Comp Cams 12 per package |

---

## Conflicts

1. **Timing gear tooth counts.** One ford-trucks post (snippet only) gives 58-tooth cam / 29-tooth crank for "F100/250 2x4 and cars" and, in the same post, a 92 / 46 pair for "4x4 and F350+" without naming the engine. A different post gives 36 / 18 (C8AZ-6256-A / C4AZ-6306-A) without naming the engine. All are 2:1. None was confirmed by a gear maker. Do not print a tooth count until a Melling or Cloyes catalog page is read.
2. **Flywheel "outside diameter".** Phoenix Friction FW107: ring gear outside diameter 14.250 in, 164 teeth. ATP Z-288 (snippet only): "Outer Diameter: 10"" with 164 teeth. A 164-tooth ring gear cannot be 10 in across at a starter-gear pitch, so the ATP figure is most likely the clutch size; treat 14.250 in as the ring gear diameter.
3. **Spark plug reach (Autolite 45).** 0.468 in (NAPA listing) vs 0.460 in (another retailer). Both snippet only.
4. **Head gasket bore (Fel-Pro 1024).** 4.180 in in two fields and 4.2 in in a third on the same RockAuto page; 4.2 is a rounded attribute.
5. **ARP 152-4001 thread.** A marketplace listing says "3/8"-16 UNC"; no other source supports it and it is not credible for a head fastener on this engine. Thread remains NOT FOUND.
6. **Crank pulley.** "Three bolts" (200 six, and one unnamed engine) vs "the crank pulley on the 240/300 is the harmonic balancer". R1 has a Ford torque row "Pulley to Damper Bolt 35-50 ft-lb", so a separate bolted pulley exists on at least some 300s; the count is still unconfirmed.
7. **Oil capacity statements.** EngineLabs "six-quart oil sump" vs f150hub "5 qts w/ filter". Use the factory figure in R1.
8. **Engine weight.** 490 lb and 495 lb (forums) and 473 lb (search summary of a page that turned out to hold no such data). No A or B source.

## Not found

- Ford industrial (CSG-649 / 300 industrial) spec sheet or installation drawing; overall length, width, height; crank centreline to pan rail and to pan bottom; engine weight from Ford.
- Cam-to-crank centre distance; timing gear pitch and outside diameters; confirmed tooth counts.
- Main cap and journal widths; crank overall length; rod big-end width; piston pin offset.
- Head length, width, thickness; valve spacing; port layout dimensions; head bolt length and thread.
- Rocker ratio; valve spring outside diameter and free length; tappet height.
- Rod bolt and main cap bolt threads; damper, snout and pulley diameters.
- Maker-catalog spark plug page (dimensions are retailer listings seen in snippets).
- Oil drain plug thread; pan depth and sump position; distributor housing diameter; fuel pump hole spacing; water pump port sizes and fan hub bolt circle; thermostat diameter.
- Bellhousing bolt coordinates; starter location and bolt count.
- Carter YFA overall height, stud thread, air cleaner stud thread, air cleaner diameter; factory throttle bore.
- Part 2 counts a, c, f, h, i, j, l, m; and a confirmed count for b and d.

Where to look next (not done here): the paid Foley CSG-649 service manual; the DRiV Fel-Pro catalog PDFs (https://www.drivparts.com/content/dam/marketing/North-America/catalogs/fel-pro/pdf/fel-pro-performance.pdf and the Sealed Power gasket-set catalog) for gasket drawings; RockAuto "moreinfo" pages, which the fetch tool can open and which carry Fel-Pro's hole-count attribute for some parts; a Melling or Cloyes timing catalog for gear data; and a tape measure on the truck itself.

## Sources

1. **[S1]** Ford Racing, "Basic Engine Dimensions (Inches) - Gasoline Engines" (2-page PDF, includes "Engine Swap Size Chart"). https://www-performanceparts.app.ford.com/download/pdfs/EngineDimensions.pdf - opened and read. Quality A.
2. **[S2]** Sage Parts, "Product Sheet: RAMPTECH Ford 300 (4.9L) Remanufactured Engines" (4-page PDF). https://sageparts.com/content/Sheet/FORD-300-ENGINE-ProductSheet.pdf - opened. Quality B (industrial remanufacturer).
3. **[S3]** Bronco Graveyard, "1965-87 Ford 240-300 Straight-Inline 6 Cylinder Steel Valve Cover - Chrome" (CFR Performance HZ-9357-C). https://shop.broncograveyard.com/240_300-Chrome-Valve-Cover/productinfo/20780 - opened, one product photo viewed. Quality B/C.
4. **[S4]** Phoenix Friction, FW107 flywheel, "Ford Bronco F150 F250 F350 L6 4.9L 300cid". https://www.phoenixfriction.com/p-30013-fw107-flywheel-ford-bronco-f150-f250-f350-l6-49l-300cid.aspx - opened. Quality B (parts maker listing).
5. **[S5]** Wikipedia, "Ford straight-six engine". https://en.wikipedia.org/wiki/Ford_straight-six_engine - opened. Quality B/C (statements quoted are uncited).
6. **[S6]** EngineLabs, "Straightforward: Ford's Indestructible Inline Six-Cylinder Explained", Micah Wright, May 9 2023. https://www.enginelabs.com/news/straightforward-fords-indestructible-inline-six-cylinder-explained/ - opened. Quality B.
7. **[S7]** RockAuto part information, Fel-Pro 1024. https://www.rockauto.com/en/moreinfo.php?pk=119607 - opened. Quality B (retailer page carrying Fel-Pro attributes).
8. **[S8]** EJC Performance Shops guidebook, "4.9 OHV". https://s3-us-west-2.amazonaws.com/ejc-guidebook2/FORD/4_9_OHV.HTML - opened. Quality B/C.
9. **[S9]** Elgin Industries catalog, "Ford Industrial 300CID (4.9L) Gas 1965-96", lifters. https://catalog.elginind.com/engine/ford-industrial/lifters-tappets/37973398-960b-40d0-a177-bc520804e1c8 - opened. Quality A/B (component maker; no dimensions printed).
10. **[S10]** RockAuto part information, Motorcraft SP420. https://www.rockauto.com/en/moreinfo.php?pk=1017130 - opened. Quality B.
11. **[S11]** Wikipedia, "List of Ford bellhousing patterns". https://en.wikipedia.org/wiki/List_of_Ford_bellhousing_patterns - opened. Quality B/C.
12. Dorman 635-109 timing cover. https://www.dormanproducts.com/p-62927-635-109.aspx - opened; no hole count.
13. Ford Racing, "Tech Tips - Clutch/Transmission Installation Tips" (1-page PDF). https://performanceparts.ford.com/download/pdfs/Clutch_Transmission_Bellhousing_Tech.pdf - opened; V8 Mustang only, nothing on the six.
14. f150hub.com, "Ford 300 cid (4.9L) I-6". https://www.f150hub.com/specs/ford-300.html - opened; bore, stroke, firing order, "5 qts w/ filter" only.
15. Foley Engines, Ford 300 / CSG649 industrial service manual (paid). https://www.foleyengines.com/ford-300-csg649-industrial-gas-engine-service-manual - listing seen, manual not opened.
16. **Snippet only (pages refused the fetch tool or were not opened):** ford-trucks.com threads 601352, 1421455, 1289852 (dimensions), 1711372 / 68464 / 71889 (timing gears), 989895 / 925889 / 1105315 / 567604 (pushrod cover), damper threads 73471 and others; fordsix.com thread 63349; napaonline.com ASP45; oreillyauto.com Wix 51515; jegs.com Comp Cams 7866-12 and Fel-Pro TCS45008; cjponyparts.com ARP 152-4001 and Fel-Pro PS13809C; partcatalog.com ATP Z-288 and ZX-1006; stockwiseauto.com Melling F1900RF16; walmart.com item 699159686 (YFA clone carburetor).
17. powertechengines.pages.dev/65-99.html - opened; contained no engine data despite the search summary. Not used.
