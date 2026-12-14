"""Axle shafts, C-locks, wheel bearings and seals, drums, wheels and lug nuts."""

import math

from f150.shapes import bolt_circle, xcyl
from f150.solid import Solid

from ..common import bearings, gears, kit, wheels

TAU = math.tau

DRAWN = {
    "lug_nut_hex": 0.8125,
}

# Ford prints three push-on retainers per drum but not which studs carry them: these are the studs drawn,
# counted clockwise from the top stud.
RETAINER_STUDS = (0, 2, 3)


def retainer_mesh(L):
    """Push-on spring retainer: a thin dished ring with teeth that bite the stud. Seat at z = 0, stud along +Z."""

    def build():
        r = L.wheels.stud_d / 2.0
        ring = Solid.revolve([(r + 0.02, 0.05), (r + 0.10, 0.0), (0.46, 0.0), (0.46, 0.035), (r + 0.11, 0.035), (r + 0.02, 0.085)], 20, closed=True)
        slots = [Solid.block(r - 0.05, r + 0.16, -0.035, 0.035, -0.05, 0.15).rot("z", 60.0 * k) for k in range(6)]
        return ring.cut(*slots)

    return kit.custom_mesh(("drum_retainer",), "drum_retainer", build, "zinc_plated")


def axle_shaft(L, name):
    """One axle shaft in the wheel-end frame (flange face at x = 0, +X outboard)."""
    length = L.shaft_len[name]
    inner = -length
    journal_end = L.bp_x - 2.2
    solid = xcyl(L.flange_r, -L.flange_t, 0.0, segments=48, chamfer=0.04)
    holes = [xcyl(0.45, -1.0, 0.5, 0.0, -2.2, 16)]
    solid.cut(*holes)
    solid.join(xcyl(L.pilot_r, -0.05, 0.55, segments=40, chamfer=0.05))
    solid.join(Solid.revolve([(0.95, -1.6), (1.55, -L.flange_t + 0.02)], 32).rot("y", 90))
    r_j = L.wheel_bearing["bore"] / 2.0
    solid.join(xcyl(r_j, journal_end, -1.55, segments=32))
    solid.join(Solid.revolve([(L.shaft_r, journal_end - 0.5), (r_j, journal_end + 0.02)], 32).rot("y", 90))
    spline_len = 2.1
    solid.join(xcyl(L.shaft_r, inner + 0.38 + spline_len - 0.05, journal_end - 0.45, segments=28))
    solid.join(gears.spline(2.0 * L.shaft_r + 0.02, spline_len, L.splines).rot("y", 90).move(inner + 0.38, 0.0, 0.0))
    solid.join(xcyl(0.50, inner + 0.15, inner + 0.40, segments=20))
    solid.join(xcyl(0.61, inner, inner + 0.18, segments=24, chamfer=0.03))
    # wheel studs, one at the top
    for y, z in bolt_circle(L.wheels.studs, L.wheels.bolt_circle / 2.0, 90.0):
        solid.join(xcyl(L.wheels.stud_d / 2.0, -L.flange_t - 0.02, L.stud_len, y, z, 12, chamfer=0.03))
        solid.join(xcyl(0.36, -L.flange_t - 0.12, -L.flange_t + 0.01, y, z, 12))
    return solid


def c_lock():
    """C-lock and the O-ring under it, standing on z = 0, around the shaft's groove."""
    washer = Solid.tube(0.86, 0.50, 0.0, 0.20, 32, chamfer=0.02)
    washer.cut(Solid.block(-0.50, 0.50, 0.0, 2.0, -0.1, 0.4))
    return washer.join(Solid.torus(0.53, 0.035, 24, 6).move(0.0, 0.0, 0.10))


def drum(L):
    """Brake drum along Z: the face that sits on the axle flange at z = 0, the open side toward -Z."""
    pr = L.drum_hole_r
    ri, ro, lip = L.drum_r, L.drum_outer_r, L.drum_lip_r
    face = L.drum_face_t
    z_open = L.drum_open_x
    top = z_open + L.drum_lip + L.drum_surface_w  # where the braking surface ends, toward the face
    # A composite drum: a stamped steel face carrying a cast iron ring, with a rib round the open edge.
    profile = [
        (pr, 0.0),
        (pr, face),
        (4.35, face),
        (ro - 0.10, top + 0.22),
        (ro, top - 0.05),
        (ro, z_open + 0.62),
        (lip, z_open + 0.46),
        (lip, z_open + 0.10),
        (lip - 0.10, z_open),
        (ri + 0.06, z_open),
        (ri, z_open + L.drum_lip),
        (ri, top),
        (4.45, 0.0),
    ]
    solid = Solid.revolve(profile, 64, closed=True)
    holes = [Solid.cyl(0.31, -0.2, 0.5, 14).move(x, y, 0.0) for x, y in bolt_circle(L.wheels.studs, L.wheels.bolt_circle / 2.0, 90.0)]
    return solid.cut(*holes)


def build(b, L):
    W = L.wheels
    drum_mesh = drum(L).mesh("raxle_drum")
    lock_mesh = c_lock().mesh("raxle_c_lock")
    wb = L.wheel_bearing
    bearing_mesh = bearings.needle(wb["od"], wb["bore"], wb["w"]).mesh("raxle_wheel_bearing")
    seal_mesh = bearings.seal(L.axle_seal["od"], wb["bore"], L.axle_seal["w"]).mesh("raxle_axle_seal")
    nut = wheels.lug_nut_mesh("1/2", DRAWN["lug_nut_hex"])
    retainer = retainer_mesh(L)
    for name in ("lh", "rh"):
        sd = L.side(name)
        word = "Left" if name == "lh" else "Right"
        # A mesh drawn along Z is turned so +Z points outboard; the spin puts a stud hole at the top.
        spin = 90.0 * sd.sign
        out = sd.d(1.0)
        b.part(f"raxle.{name}.axle_shaft", sd.solid(axle_shaft(L, name)), origin=sd.p(-L.shaft_len[name] / 2.0))
        b.part(f"raxle.{name}.c_lock", lock_mesh, at=sd.p(-L.shaft_len[name] + 0.18), aim=out)
        b.part(f"raxle.{name}.wheel_bearing", bearing_mesh, at=sd.p(L.bp_x - 1.36), aim=out)
        b.part(f"raxle.{name}.axle_seal", seal_mesh, at=sd.p(L.bp_x - 0.62), aim=sd.d(-1.0))
        b.part(f"raxle.{name}.drum", drum_mesh, at=sd.p(0.0), aim=out, spin=spin)
        b.part(f"raxle.{name}.wheel", W.mesh(), at=sd.p(L.drum_face_t), aim=out, spin=spin, material=W.materials)
        seat = L.drum_face_t + W.disc_t
        r = W.bolt_circle / 2.0
        placements = []
        for i in range(W.studs):
            # numbered clockwise from the top stud, seen from outboard
            a = TAU * i / W.studs
            placements.append((sd.p(seat, sd.sign * r * math.sin(a), r * math.cos(a)), out))
        b.fasteners(f"raxle.{name}.wheel.lug_nut", f"{word} rear wheel lug nut", nut, placements)
        b.fasteners(
            f"raxle.{name}.drum.retainer",
            f"{word} drum push-on retainer",
            retainer,
            [(sd.p(L.drum_face_t, sd.sign * r * math.sin(TAU * i / W.studs), r * math.cos(TAU * i / W.studs)), out) for i in RETAINER_STUDS],
        )
