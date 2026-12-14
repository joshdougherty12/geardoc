"""Leaf springs, U-bolts and shock absorbers.

Leaf springs are drawn in the Y-Z plane (the spring runs front to rear, X is
its width) with the centre bolt on Y = 0. Loaded shape: a shallow arc that is
lowest at the centre.
"""

import math

from f150.shapes import xtube
from f150.solid import Solid

TAU = math.tau


def pack(leaves, radius, width, thickness, top_z=0.0, eye_r=0.0, steps=20, eye="up"):
    """A pack of leaves as one solid.

    ``leaves`` is a list of ``(front, rear)`` arc lengths from the centre bolt,
    top leaf first. The top surface of the first leaf passes through
    ``(0, top_z)``; its arc has ``radius`` and curves upward to both ends.
    The first leaf gets rolled eyes when ``eye_r`` > 0: ``eye="up"`` rolls them
    above the leaf, ``eye="berlin"`` centres them on the leaf, at the arc lengths
    given. Returns ``(solid, ends)`` where ``ends`` is
    ``[(y, z) front eye centre, (y, z) rear eye centre]``.
    """
    berlin = eye == "berlin" and eye_r > 0.0
    centre_z = top_z + radius
    solid = None
    ends = []
    for k, (eye_front, eye_rear) in enumerate(leaves):
        front, rear = eye_front, eye_rear
        if k == 0 and berlin:
            # the leaf stops where it runs into the wall of its eye
            front, rear = eye_front - eye_r - thickness * 0.5, eye_rear - eye_r - thickness * 0.5
        r_top = radius + k * thickness
        r_bot = r_top + thickness
        rings = []
        count = max(6, int(steps * (front + rear) / (leaves[0][0] + leaves[0][1])))
        for i in range(count + 1):
            s = -front + (front + rear) * i / count
            a = s / r_top
            # thin the ends of the lower leaves
            edge = min(s + front, rear - s)
            t = thickness if (k == 0 or edge > 1.2) else thickness * (0.45 + 0.55 * edge / 1.2)
            rb = r_top + t
            y0, z0 = r_top * math.sin(a), centre_z - r_top * math.cos(a)
            y1, z1 = rb * math.sin(a), centre_z - rb * math.cos(a)
            rings.append([(-width / 2.0, y0, z0), (width / 2.0, y0, z0), (width / 2.0, y1, z1), (-width / 2.0, y1, z1)])
        piece = Solid.loft(rings)
        solid = piece if solid is None else solid.join(piece)
        if k == 0:
            for s in (-eye_front, eye_rear):
                a = s / r_top
                if berlin:
                    rc = r_top + thickness * 0.5
                else:
                    # eye centre sits above the leaf's end, on the inside of the arc
                    rc = r_top - eye_r - thickness * 0.5 if eye_r > 0.0 else r_top
                ends.append((rc * math.sin(a), centre_z - rc * math.cos(a)))
            if eye_r > 0.0:
                for (y, z) in ends:
                    solid.join(xtube(eye_r + thickness, eye_r, -width / 2.0, width / 2.0, y, z, 20))
    return solid, ends


def u_bolt(inside_w, leg, rod_d, flat=0.0):
    """U-bolt in the X-Z plane, legs pointing to +Z, the bend's centre at the origin.

    ``inside_w`` is the clear width between the legs. ``flat`` > 0 gives a
    square-bend U-bolt with a flat run of that length and small corner radii.
    """
    r = inside_w / 2.0 + rod_d / 2.0
    if flat > 0.0:
        cr = (inside_w - flat) / 2.0 + rod_d / 2.0
        path = [(-r, 0.0, leg)]
        for a in range(180, 271, 15):
            path.append((-r + cr + cr * math.cos(math.radians(a)), 0.0, cr * math.sin(math.radians(a))))
        for a in range(270, 361, 15):
            path.append((r - cr + cr * math.cos(math.radians(a)), 0.0, cr * math.sin(math.radians(a))))
        path.append((r, 0.0, leg))
    else:
        path = [(-r, 0.0, leg)] + [(r * math.cos(math.radians(a)), 0.0, r * math.sin(math.radians(a))) for a in range(180, 361, 12)] + [(r, 0.0, leg)]
    return Solid.pipe(path, rod_d / 2.0, 10)


def shock(length, body_d=2.0, lower="eye", upper="stud", eye_w=1.4, stud_len=1.6, body_frac=0.56, boot=False):
    """Telescopic shock absorber, outside only, from its lower mount at the origin up +Z to ``length``.

    An ``eye`` end has its bushing axis along X through the mount point. A
    ``stud`` end's mount point is the shoulder the bushing washer sits on.
    Material slots: 0 body, 1 rubber bushings, 2 the bare rod.
    """
    solid = None

    def add(piece, slot=0):
        nonlocal solid
        piece.set_material(slot)
        solid = piece if solid is None else solid.join(piece)

    eye_r = 0.62
    z0 = 0.0
    if lower == "eye":
        add(xtube(eye_r, 0.36, -eye_w / 2.0 + 0.1, eye_w / 2.0 - 0.1, 0.0, 0.0, 20))
        add(xtube(0.40, 0.22, -eye_w / 2.0, eye_w / 2.0, 0.0, 0.0, 16), 1)
        z0 = eye_r - 0.05
    else:
        add(Solid.cyl(0.19, -stud_len, 0.3, 12), 2)
        add(Solid.cyl(0.62, -0.42, -0.05, 20, chamfer=0.08), 1)
        add(Solid.cyl(0.62, 0.05, 0.42, 20, chamfer=0.08), 1)
        z0 = 0.42
    z1 = length
    if upper == "eye":
        add(xtube(eye_r, 0.36, -eye_w / 2.0 + 0.1, eye_w / 2.0 - 0.1, 0.0, length, 20))
        add(xtube(0.40, 0.22, -eye_w / 2.0, eye_w / 2.0, 0.0, length, 16), 1)
        z1 = length - eye_r + 0.05
    else:
        add(Solid.cyl(0.19, length - 0.3, length + stud_len, 12), 2)
        add(Solid.cyl(0.62, length - 0.42, length - 0.05, 20, chamfer=0.08), 1)
        add(Solid.cyl(0.62, length + 0.05, length + 0.42, 20, chamfer=0.08), 1)
        z1 = length - 0.42
    span = z1 - z0
    body_top = z0 + span * body_frac
    r = body_d / 2.0
    add(Solid.revolve([(r * 0.55, z0), (r, z0 + 0.25), (r, body_top - 0.12), (r * 0.9, body_top)], 28))
    add(Solid.cyl(0.25, body_top - 0.05, z1 - 0.3, 14), 2)
    # dust shield over the rod
    shield_r = r + 0.14
    shield_bottom = body_top - span * 0.20
    add(Solid.revolve([(shield_r, shield_bottom), (shield_r, z1 - 0.22), (shield_r * 0.6, z1), (shield_r * 0.6 - 0.06, z1), (shield_r - 0.05, z1 - 0.26), (shield_r - 0.05, shield_bottom)], 28, closed=True))
    return solid
