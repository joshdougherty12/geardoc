"""The differential in the carrier: case and cover, ring gear, the four small gears, side bearings, adjusters and caps."""

import math

from f150 import fasteners
from f150.shapes import bolt_circle, xcyl, xprism, ycyl
from f150.solid import Solid, arc

from ...common import bearings, gears
from .shapes9 import cone_and_rollers, cup, xrev

TAU = math.tau

# Sizes the sources do not print, drawn at these.
DRAWN = {
    "cap_bolt": ("1/2", 1.875),
    "lock_bolt": ("5/16", 0.625),
}


def case(L):
    """The right-hand half: gear housing, right journal, and the flange the ring gear's back sits on."""
    rb = L.ring_back
    j = L.side_brg["bore"] / 2.0
    end = L.side_brg_x["rh"] - L.side_brg["w"] / 2.0 - 0.02
    inner_face = L.side_brg_x["rh"] + L.side_brg["w"] / 2.0
    g = L.case_x - L.side_gear_back - L.thrust_t - 0.003  # seat of the right side gear's thrust washer
    outer = [(0.70, end), (j, end), (j, inner_face), (1.16, inner_face), (1.16, g - 0.34), (1.42, g - 0.16), (1.62, g + 0.10), (1.84, g + 0.40), (2.12, g + 0.66), (2.58, g + 0.82), (L.case_r, g + 0.98), (L.case_r, rb), (L.case_flange_r, rb), (L.case_flange_r, L.split_x)]
    inner = [(2.12, L.split_x), (2.12, g + 1.12), (1.82, g + 0.70), (1.58, g + 0.30), (1.34, g), (0.76, g), (0.76, g - 0.5), (0.70, g - 0.5)]
    solid = xrev(outer + inner, 36, closed=True)
    cuts = [Solid.cyl(L.cross_d / 2.0, -4.0, 4.0, 18).move(L.case_x, 0.0, 0.0)]
    # seats for the differential pinions
    back = L.spider_back + 0.035
    cuts.append(Solid.revolve([(0.0, -back), (0.78, -back), (1.14, -1.52), (1.14, 1.52), (0.78, back), (0.0, back)], 28).move(L.case_x, 0.0, 0.0))
    # the two windows, front and back
    for s in (-1.0, 1.0):
        y0, y1 = sorted((s * 1.1, s * 3.2))
        cuts.append(Solid.block(g + 0.26, L.case_x + 0.30, y0, y1, -1.10, 1.10, chamfer=0.25))
    cuts.append(ycyl(0.126, -3.0, 0.8, L.case_x, L.cross_len / 2.0 - 0.26, 10))
    for y, z in bolt_circle(10, L.ring_bolt_r, 18.0):
        cuts.append(xcyl(0.235, rb - 0.1, L.split_x + 0.1, y, z, 10))
    return solid.cut(*cuts)


def case_cover(L):
    """The left-hand half: flange, wall and left journal."""
    s, c = L.split_x, L.cover_x
    j = L.side_brg["bore"] / 2.0
    face = L.side_brg_x["lh"] - L.side_brg["w"] / 2.0
    end = L.side_brg_x["lh"] + L.side_brg["w"] / 2.0 + 0.02
    g = L.case_x + L.side_gear_back + L.thrust_t + 0.003
    outer = [(L.case_flange_r, s), (L.case_flange_r, c), (2.55, c), (2.30, c + 0.10), (1.70, g + 0.24), (1.16, g + 0.34), (1.16, face), (j, face), (j, end), (0.70, end)]
    inner = [(0.70, g + 0.5), (0.76, g + 0.5), (0.76, g), (1.40, g), (1.66, g - 0.22), (1.95, s + 0.22), (2.12, s)]
    solid = xrev(outer + inner, 36, closed=True)
    return solid.cut(*[xcyl(0.235, s - 0.1, c + 0.1, y, z, 10) for y, z in bolt_circle(10, L.ring_bolt_r, 18.0)])


def ring_gear(L):
    gear = L.hypoid.ring_solid(L.ring_back, L.ring_bore_r)
    holes = [xcyl(0.2, L.ring_back - 0.55, L.ring_back + 0.1, y, z, 8) for y, z in bolt_circle(10, L.ring_bolt_r, 18.0)]
    return gear.cut(*holes)


def side_gear(L):
    """Side gear along Z: thrust face at z = 0, teeth toward +Z, the first tooth space at angle 0."""
    teeth, r1 = L.side_teeth, L.side_gear_r
    k = r1 / 1.72  # the F-150's side gear, scaled
    r0 = 0.95 * k
    back = L.side_gear_back
    z1, z0 = back - 1.25 * k, back - 0.83 * k  # tooth roots at the outer and inner end
    h = 0.30 * k
    step = TAU / teeth

    def ring(r, z, up=0.0):
        pts = []
        for i in range(teeth):
            for f, t in ((0.22, 0.0), (0.40, 1.0), (0.60, 1.0), (0.78, 0.0)):
                a = (i + f) * step
                pts.append((r * math.cos(a), r * math.sin(a), z + up * t))
        return pts

    hub, bore = 0.745, L.spline_r + 0.01
    rings = [ring(hub, 0.0), ring(1.28, 0.0), ring(r1, z1 - 0.04), ring(r1, z1, h), ring((r0 + r1) / 2.0, (z0 + z1) / 2.0, h * 0.85), ring(r0, z0, h * 0.7), ring(bore, z0)]
    rings += [ring(bore, -0.45), ring(hub, -0.45)]
    return Solid.loft(rings, closed=True)


def spider_gear(L):
    """Differential pinion along Z: thrust face at z = 0, small end toward +Z, the first tooth space at angle 0."""
    k = L.side_gear_r / 1.72
    big, small = L.spider_back - 1.65 * k, L.spider_back - 0.90 * k  # stations of the tooth ends, from the thrust face
    gear = gears.cone_gear(L.spider_teeth, 1.17 * k, 0.70 * k, small - big, 0.29 * k, layers=2).move(0.0, 0.0, big)
    bore = L.cross_d / 2.0 + 0.005
    gear.cut(Solid.cyl(bore, -1.0, 3.0, 18))
    return gear.join(Solid.revolve([(bore, 0.0), (0.72, 0.0), (0.93 * k, big * 0.7), (0.93 * k, big + 0.03), (bore, big + 0.03)], 20, closed=True))


def adjuster(L):
    """Side bearing adjusting nut along Z, standing on z = 0 with its notches toward +Z."""
    r, t = L.adj_od / 2.0, L.adj_t
    nut = Solid.revolve([(1.02, 0.0), (r - 0.02, 0.0), (r - 0.02, t), (1.16, t), (1.02, t - 0.16)], 36, closed=True)
    slots = [Solid.block(r - 0.26, r + 0.2, -0.13, 0.13, t - 0.16, t + 0.2).rot("z", 36.0 * k + 18.0) for k in range(10)]
    return nut.cut(*slots)


def bearing_cap(L, s):
    """One cap in place about the axle line, drawn at X 0; ``s`` is which way is outboard."""
    half = L.cap_w / 2.0
    ez, ey = L.cap_bolt_z + 0.43, L.cap_ear_y
    outline = [(0.0, -ez), (ey, -ez), (ey, -1.55)] + arc(1.95, -47.0, 47.0, 8) + [(ey, 1.55), (ey, ez), (0.0, ez)]
    cap = xprism(outline, -half, half)
    x0 = s * (half - 0.28)
    cuts = [xcyl(L.side_brg["od"] / 2.0, -1.0, 1.0, segments=32), xcyl(L.adj_od / 2.0, min(x0, s * 1.0), max(x0, s * 1.0), segments=32)]
    cuts += [ycyl(0.27, -0.2, ey + 0.2, 0.0, z, 12) for z in (-L.cap_bolt_z, L.cap_bolt_z)]
    cap.cut(*cuts)
    return cap


def adjuster_lock(L, s):
    """Bent tab on the crown of a cap, its tongue down in one of the nut's notches. Drawn at the cap's X."""
    y = 1.95
    reach = L.side_brg["w"] / 2.0 - 0.15 + L.adj_t - 0.05  # out to the nut's notches, from the cap's middle
    x0, x1 = sorted((-0.30 * s, reach * s))
    tab = Solid.block(x0, x1, y, y + 0.09, -0.30, 0.30, chamfer=0.02)
    x2, x3 = sorted(((reach - 0.14) * s, reach * s))
    tab.join(Solid.block(x2, x3, 1.42, y + 0.05, -0.11, 0.11))
    return tab


def build(b, L):
    cx = L.case_x
    b.part("raxle.diff.case", case(L), origin=(cx, 0.0, 0.0))
    b.part("raxle.diff.case_cover", case_cover(L), origin=(cx, 0.0, 0.0))
    b.part("raxle.diff.ring_gear", ring_gear(L), origin=(L.ring_back, 0.0, 0.0))
    b.fasteners(
        "raxle.diff.ring_gear.bolt",
        "Ring gear bolt",
        fasteners.hex_bolt_mesh("7/16", 1.3),
        [((L.cover_x, y, z), (1.0, 0.0, 0.0)) for y, z in bolt_circle(10, L.ring_bolt_r, 18.0)],
    )

    pin_z = L.cross_len / 2.0 - 0.26
    half = L.cross_len / 2.0
    cross = Solid.cyl(L.cross_d / 2.0 - 0.003, -half, half, 18, chamfer=0.04)
    cross.cut(ycyl(0.127, -1.0, 1.0, 0.0, pin_z, 10))
    b.part("raxle.diff.pinion_shaft", cross, at=(cx, 0.0, 0.0))
    b.part("raxle.diff.pinion_shaft_pin", ycyl(0.122, -1.35, 0.6, cx, pin_z, 10))

    spider = spider_gear(L).mesh("raxle9_spider")
    washer = Solid.revolve([(0.39, 0.0), (0.72, 0.0), (0.72, 0.03), (0.39, 0.03)], 20, closed=True).mesh("raxle9_spider_washer")
    for n, s in ((1, 1.0), (2, -1.0)):
        # both gears show a tooth to each side gear, which shows a space to them
        turn = (180.0, 0.0, 0.0) if s > 0 else (0.0, 0.0, 0.0)
        b.part(f"raxle.diff.pinion_gear_{n}", spider, at=(cx, 0.0, s * L.spider_back), rot=turn, spin=18.0)
        b.part(f"raxle.diff.pinion_gear_washer_{n}", washer, at=(cx, 0.0, s * (L.spider_back + 0.031)), rot=turn)
    side = side_gear(L).mesh("raxle9_side_gear")
    thrust = bearings.ring(2.5, 1.5, L.thrust_t).mesh("raxle9_side_washer")
    adj = adjuster(L).mesh("raxle9_adjuster")
    sb = L.side_brg
    cone = cone_and_rollers(sb["bore"], sb["od"], sb["w"]).mesh("raxle9_side_cone")
    race = cup(sb["bore"], sb["od"], sb["w"]).mesh("raxle9_side_cup")
    nominal, length = DRAWN["cap_bolt"]
    cap_bolt = fasteners.hex_bolt_mesh(nominal, length)
    nominal, length = DRAWN["lock_bolt"]
    lock_bolt = fasteners.bolt_mesh(nominal, length, head="lock")
    for name, s in (("lh", 1.0), ("rh", -1.0)):
        word = "Left" if name == "lh" else "Right"
        x = cx + s * L.side_gear_back
        b.part(f"raxle.diff.side_gear_{name}", side, at=(x, 0.0, 0.0), aim=(-s, 0.0, 0.0))
        b.part(f"raxle.diff.side_gear_washer_{name}", thrust, at=(x, 0.0, 0.0), aim=(s, 0.0, 0.0))
        bx = L.side_brg_x[name]
        b.part(f"raxle.diff.bearing_{name}", cone, at=(bx, 0.0, 0.0), aim=(s, 0.0, 0.0))
        b.part(f"raxle.diff.bearing_cup_{name}", race, at=(bx, 0.0, 0.0), aim=(s, 0.0, 0.0))
        b.part(f"raxle.diff.adjuster_{name}", adj, at=(bx + s * sb["w"] / 2.0, 0.0, 0.0), aim=(s, 0.0, 0.0))
        kx = L.cap_x[name]
        b.part(f"raxle.diff.bearing_cap_{name}", bearing_cap(L, s), at=(kx, 0.0, 0.0))
        b.fasteners(f"raxle.diff.bearing_cap_{name}.bolt", f"{word} differential bearing cap bolt", cap_bolt, [((kx, L.cap_ear_y, z), (0.0, 1.0, 0.0)) for z in (L.cap_bolt_z, -L.cap_bolt_z)])
        b.part(f"raxle.diff.adjuster_lock_{name}", adjuster_lock(L, s), at=(kx, 0.0, 0.0))
        b.fasteners(f"raxle.diff.adjuster_lock_{name}.bolt", f"{word} adjusting nut lock bolt", lock_bolt, [((kx, 1.95 + 0.09, 0.0), (0.0, 1.0, 0.0))])
