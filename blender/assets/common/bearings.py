"""Rolling bearings, seals and rings. Axis Z, centred on z = 0 unless stated."""

import math

from f150.solid import Solid

TAU = math.tau


def tapered(bore, od, width, rollers=16, flip=False):
    """Tapered roller bearing: cone, rollers and cup as one solid.

    The back face of the cone (the rollers' large ends) is toward -Z;
    ``flip=True`` turns the bearing over.
    """
    ri, ro, h = bore / 2.0, od / 2.0, width / 2.0
    wall = ro - ri
    # Cone (inner race): thick at the back (-Z).
    cone = Solid.revolve(
        [(ri, -h), (ri + wall * 0.42, -h), (ri + wall * 0.42, -h + width * 0.16), (ri + wall * 0.30, -h + width * 0.20), (ri + wall * 0.14, h * 0.86), (ri + wall * 0.22, h * 0.86), (ri + wall * 0.22, h), (ri, h)],
        32,
        closed=True,
    )
    # Cup (outer race): thick at the front (+Z).
    cup = Solid.revolve(
        [(ro, -h * 0.72), (ro, h), (ri + wall * 0.52, h), (ri + wall * 0.80, -h * 0.72)],
        32,
        closed=True,
    )
    solid = cone.join(cup)
    r_big, r_small = wall * 0.20, wall * 0.15
    c_big, c_small = ri + wall * 0.55, ri + wall * 0.36
    for i in range(rollers):
        a = TAU * i / rollers
        p0 = (c_big * math.cos(a), c_big * math.sin(a), -h + width * 0.22)
        p1 = (c_small * math.cos(a), c_small * math.sin(a), h * 0.82)
        roller = Solid.cyl(r_big, 0.0, math.dist(p0, p1), 8, top_radius=r_small)
        solid.join(roller.aim((p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]), p0))
    return solid.rot("x", 180) if flip else solid


def ball(bore, od, width, balls=9, snap_ring=False):
    """Deep-groove ball bearing. ``snap_ring`` adds the locating ring in the outer race (toward +Z)."""
    ri, ro, h = bore / 2.0, od / 2.0, width / 2.0
    wall = ro - ri
    inner = Solid.tube(ri + wall * 0.32, ri, -h, h, 32, chamfer=0.02)
    outer = Solid.tube(ro, ro - wall * 0.32, -h, h, 32, chamfer=0.02)
    solid = inner.join(outer)
    mid = (ri + ro) / 2.0
    for i in range(balls):
        a = TAU * i / balls
        solid.join(Solid.sphere(wall * 0.26, 10, 6).move(mid * math.cos(a), mid * math.sin(a), 0.0))
    solid.join(Solid.tube(mid + wall * 0.08, mid - wall * 0.08, -h * 0.5, h * 0.5, 32))
    if snap_ring:
        solid.join(Solid.tube(ro + wall * 0.22, ro - 0.01, h * 0.45, h * 0.45 + 0.07, 32))
    return solid


def needle(od, bore, width):
    """Drawn-cup needle or roller bearing: a shell with a ring of rollers showing at the bore."""
    ro, ri, h = od / 2.0, bore / 2.0, width / 2.0
    shell = Solid.revolve([(ri + (ro - ri) * 0.35, -h), (ro, -h), (ro, h), (ri + (ro - ri) * 0.35, h), (ri + (ro - ri) * 0.35, h * 0.86), (ri + (ro - ri) * 0.75, h * 0.86), (ri + (ro - ri) * 0.75, -h * 0.86), (ri + (ro - ri) * 0.35, -h * 0.86)], 32, closed=True)
    count = max(10, int(TAU * (ri + ro) / 2.0 / ((ro - ri) * 0.9)))
    mid = ri + (ro - ri) * 0.38
    for i in range(count):
        a = TAU * i / count
        shell.join(Solid.cyl((ro - ri) * 0.36, -h * 0.84, h * 0.84, 6).move(mid * math.cos(a), mid * math.sin(a), 0.0))
    return shell


def seal(od, bore, width):
    """Lip seal: a metal case with a rubber lip, open toward +Z (the oil side)."""
    ro, ri, h = od / 2.0, bore / 2.0, width / 2.0
    w = ro - ri
    profile = [
        (ro, -h),
        (ro, h),
        (ro - w * 0.18, h),
        (ro - w * 0.18, -h + width * 0.25),
        (ri + w * 0.35, -h + width * 0.25),
        (ri + w * 0.22, h * 0.7),
        (ri, h * 0.35),
        (ri + w * 0.12, -h),
    ]
    return Solid.revolve(profile, 32, closed=True)


def ring(od, bore, thickness):
    """Flat ring (washer, shim, spacer), standing on z = 0."""
    return Solid.tube(od / 2.0, bore / 2.0, 0.0, thickness, 32)


def snap_ring(diameter, wire=0.06, gap_deg=24.0, segments=28):
    """Round-wire snap ring of the given centreline diameter, in the XY plane, gap toward +X."""
    r = diameter / 2.0
    path = []
    for i in range(segments + 1):
        a = math.radians(gap_deg / 2.0 + (360.0 - gap_deg) * i / segments)
        path.append((r * math.cos(a), r * math.sin(a), 0.0))
    return Solid.pipe(path, wire / 2.0, 6)
