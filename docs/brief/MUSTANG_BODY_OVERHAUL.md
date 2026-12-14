# Visual & Geometric Overhaul: `mustang_body.glb` (1969 Ford Mustang GT SportsRoof)

(The owner's request of 2026-12-11, as given, with two corrections from the owner that override it: the quarter scoops stay as they were, and there is no GT in the side stripes; the only GTs on the car are on the wheel caps and the gas cap. Reference photos: scratchpad `mustang/ref/hardtop_side.jpg` and `mustang/ref/sportsroof_front.jpg`.)

## Diagnosis of Current Issues
The current exterior body mesh looks overly rounded, "bubbly," and cartoonish because global subdivision smoothing melted the signature crisp 1969 Mustang sheet-metal stampings, the side stripes/scoops are historically inaccurate, and the wheels/tires are overly generic.

## Mandatory Geometry & Material Fixes

### 1. Eliminate the "Bubbly" Look — Crisp 1969 Sheet-Metal Creases & Shading
- **Do NOT use global uncreased Subdivision Surface smoothing across body panels.**
- Enable **Auto Smooth / Weighted Normals (`bpy.ops.mesh.weighted_normal`)** and explicitly mark **Sharp Edges (`use_edge_sharp = True`) + tight 3mm–5mm Bevel modifiers (`limit_method='WEIGHT'`)** along all signature 1969 Mustang stamped body lines:
  1. **Sharp Front Fender & Hood Crown:** Crisp horizontal crease running along the top outer edge of the front fenders from the outer headlight brow all the way back to the A-pillar, plus the sharp central V-ridge down the hood and the sharp flat-edged hood scoop.
  2. **Sharp "C-Crease" / Mid-Body Character Line:** Crisp stamped horizontal crease along the door and rear quarter panel.
  3. **Crisp Rear Quarter Panel Kick-Up & Decklid Edge:** Sharp, chiseled rear fender shoulder rising behind the door and terminating in a flat, sharp-edged tail panel and rear quarter extension caps (not rounded/pillowed).
  4. **Crisp Wheel Arch Lips & Panel Gaps:** Sharp 90-degree stamped wheel-opening lips with thin chrome wheel-arch trim molding, and distinct 4mm recessed dark panel gaps around the hood, doors, and trunk lid.
  5. **Recessed Front Grille & Headlight Bezels:** Set the inner grille deeper inside a sharp-edged chrome outer perimeter surround, with crisp cylindrical inner headlight buckets and sharp outer fender-mounted turn-signal/high-beam housings.

### 2. Accurate 1969 Mustang GT SportsRoof Side Profile & Stripes
- **Remove the Lower Rear-Quarter Side Scoop:** 1969 SportsRoof/Fastback GT models do **NOT** have a lower rear-quarter side scoop (only the Mach 1 had lower scoops). Make the rear quarter panel sheet metal smooth and clean ahead of the rear wheel arch, keeping only the small chrome **C-pillar sail-panel ornament** behind the quarter window.
- **Remove the Upper Beltline Loop Stripe.**
- **Add Accurate 1969 GT Lower Rocker Stripes:**
  - Place a crisp **Matte Black reflective GT rocker stripe** running horizontally along the lower body edge between the front and rear wheel arches (just above the chrome rocker panel molding).
  - Format: Main thick black horizontal band bordered top and bottom by thin black pinstripes, with negative-space **`GT`** block lettering integrated cleanly on the lower front fender section just behind the front wheel opening, plus a separate chrome script **`Mustang`** emblem higher up on the front fender.
- **Keep Existing Accurate Custom Features:** Retain the **Ford Laser Red Pearl** metallic paint (`metallic=0.65, roughness=0.22, clearcoat=1.0`), **black rear window sport slats (louvers)**, and **matte black pedestal rear decklid spoiler**.

### 3. Accurate 1969 Ford Styled Steel GT Wheels & Raised-White-Letter Tires
Replace the current generic wheels and smooth black tires with high-detail **1969 14x7 / 15x7 Ford Styled Steel GT Wheels** and **BFGoodrich-style Raised-White-Letter (RWL) Radial Tires**:
- **Wheel Rim & Center Hub:**
  - Deep chrome outer beauty/trim ring (`metallic=0.95, roughness=0.08`).
  - Stamped steel inner dish featuring the iconic **12 radial rectangular/trapezoidal cooling slots** around a raised inner ring, finished in bright chrome with dark argent/charcoal recessed accents inside the slots.
  - Raised central chrome hub cap featuring a **red center medallion with `GT` emblem** surrounded by 5 exposed chrome lug nuts.
- **Tires (Eliminate Smooth Black Torus Look):**
  - Model realistic tire profile with a flat, slightly crowned **tread face with circumferential rain grooves and shoulder tread blocks**, crisp sidewall shoulder steps, and a concentric sidewall rib.
  - Add crisp **Raised White Lettering (`RADIAL T/A` / `GT RADIAL`)** curved along the upper and lower sidewall arcs in matte off-white (`#EAEAEA`), paired with satin dark-charcoal rubber (`#1A1A1A`, `roughness=0.78`) so the tire reads as real vulcanized rubber rather than flat black plastic.

### 4. Verification Before Exporting
1. Re-export `mustang_body.glb` (preserving all existing mesh names, fastener metadata, and kinematic wheel/steering pivot origins).
2. Render/inspect front-3/4, pure side-elevation, and rear-3/4 views in the web viewer to confirm:
   - Sheet metal lines look sharp, muscular, and stamped (zero pillowing/bubbling).
   - No lower side scoop exists; the black GT stripe sits cleanly along the lower rocker between the wheel arches.
   - Styled Steel 12-slot GT wheels and raised-white-letter tires match the reference photos.
