"""The Mustang GT's road wheel: 14 x 6 styled steel wheel, GT cap and wide oval tire, for all four corners.

    from ..wheel import RoadWheel
    W = RoadWheel(spec)
    x = spec.dim("faxle.layout.wheel_face_x")
    W.fit(b, "faxle.lh.wheel", "lh", face=(x, 0.0, 0.0), nut_label="Left front wheel lug nut")

``fit`` draws the wheel with its tire and cap as the part ``faxle.lh.wheel`` and the five nuts as the
fastener group ``faxle.lh.wheel.lug_nut``. ``face`` is the point where the wheel's mounting face meets
the wheel's own center line, in the asset's inches, for the side named; the node's origin is there, and
the wheel turns about the X axis through it. Both sides use one mesh. For a wheel that is not square to
the car, pass ``out`` (the direction out of the hub), or take ``W.mesh()`` and ``W.lug_nut()`` and place
them by hand.

The mesh itself is built along Z: the mounting face is z = 0, +Z is outboard, +Y is the top (the first
lug hole is there, and GT reads upright). Nothing of the wheel is nearer the car's middle than
z = ``W.inner_z``; inside it there is room for a brake of radius ``W.clear_r`` (6.6 in inboard of z = -0.58),
and behind the cap for a hub of radius ``W.hub_r`` standing ``W.hub_z`` out from the mounting face. A stud
stays inside its capped nut up to 1.0 out from the mounting face.
"""

import math

from f150 import fasteners
from f150.solid import Solid, fillet_polygon

TAU = math.tau

CHROME, POCKET, RIM, RUBBER, CAP_FACE, TRIM, MEDALLION, LETTERS = range(8)
SLOTS = 12  # radial slots round the raised inner ring

# The cap's letters, counter-clockwise, 0.8 tall.
_G = [
    (0.56, 0.58), (0.56, 0.66), (0.42, 0.80), (0.14, 0.80), (0.0, 0.66), (0.0, 0.14), (0.14, 0.0), (0.42, 0.0),
    (0.56, 0.14), (0.56, 0.44), (0.30, 0.44), (0.30, 0.29), (0.39, 0.29), (0.39, 0.20), (0.35, 0.16), (0.21, 0.16),
    (0.17, 0.20), (0.17, 0.60), (0.21, 0.64), (0.35, 0.64), (0.39, 0.60), (0.39, 0.58),
]
_T = [(0.185, 0.0), (0.355, 0.0), (0.355, 0.64), (0.54, 0.64), (0.54, 0.80), (0.0, 0.80), (0.0, 0.64), (0.185, 0.64)]

# The tire's raised letters as strokes, one unit tall: (width, [polyline, ...]).
_STROKES = {
    "G": (0.70, [[(0.70, 0.78), (0.55, 1.0), (0.15, 1.0), (0.0, 0.82), (0.0, 0.18), (0.15, 0.0), (0.55, 0.0), (0.70, 0.18), (0.70, 0.45), (0.40, 0.45)]]),
    "T": (0.70, [[(0.0, 1.0), (0.70, 1.0)], [(0.35, 1.0), (0.35, 0.0)]]),
    "R": (0.68, [[(0.0, 0.0), (0.0, 1.0), (0.50, 1.0), (0.68, 0.85), (0.68, 0.64), (0.50, 0.50), (0.0, 0.50)], [(0.36, 0.50), (0.68, 0.0)]]),
    "A": (0.72, [[(0.0, 0.0), (0.36, 1.0), (0.72, 0.0)], [(0.14, 0.36), (0.58, 0.36)]]),
    "D": (0.68, [[(0.0, 0.0), (0.0, 1.0), (0.42, 1.0), (0.68, 0.76), (0.68, 0.24), (0.42, 0.0), (0.0, 0.0)]]),
    "I": (0.0, [[(0.0, 0.0), (0.0, 1.0)]]),
    "L": (0.58, [[(0.0, 1.0), (0.0, 0.0), (0.58, 0.0)]]),
}
TIRE_TEXT = "GT RADIAL"


class RoadWheel:
    studs = 5
    materials = ["chrome", "paint_chassis_black", "paint_argent", "rubber_tire", "paint_matte_black", "chrome_trim", "medallion_red", "tire_letters"]

    def __init__(self, spec):
        d = spec.dim
        self.rim_r = d("raxle.wheel_diameter") / 2.0
        self.rim_half = d("raxle.wheel_width") / 2.0
        self.lug_r = d("raxle.wheel_bolt_circle") / 2.0
        self.center_z = -d("raxle.layout.wheel_offset")  # rim and tire center line, from the mounting face
        self.tire_r = d("raxle.layout.tire_diameter") / 2.0
        self.section = d("raxle.layout.tire_section") / 2.0
        self.tread = d("raxle.layout.tire_tread") / 2.0
        self.lip_r = d("raxle.layout.rim_flange_diameter") / 2.0
        self.lip_half = d("raxle.layout.rim_overall_width") / 2.0
        self.clear_r = d("raxle.layout.rim_inner_diameter") / 2.0
        self.hole_r = d("raxle.layout.wheel_center_hole") / 2.0
        self.dish = d("raxle.layout.wheel_dish")
        self.cap_r = d("raxle.layout.wheel_cap_diameter") / 2.0
        self.cap_top = self.dish + d("raxle.layout.wheel_cap_height")
        # ---- estimates ------------------------------------------------------
        self.disc_t = 0.18  # the lug nuts' seats stand this far out from the mounting face
        self.stud_d = 0.5
        self.hub_r = self.hole_r - 0.04
        self.hub_z = self.cap_top - 0.35
        self.inner_z = self.center_z - self.lip_half
        self._mesh = None

    # ---- shapes ---------------------------------------------------------------

    def _rim(self):
        """Drop-center rim: flanges, bead seats and well, as one closed section."""
        c, h, lip, seat, well = self.center_z, self.lip_half, self.lip_r, self.rim_r, self.clear_r
        b = self.rim_half
        # the drop center sits outboard (Z from the mounting face): inboard of it the front caliper needs the room
        tire_side = [
            (lip - 0.14, c - h), (lip, c - h + 0.08), (lip - 0.07, c - b - 0.10), (seat + 0.04, c - b + 0.04), (seat - 0.07, -1.60),
            (seat - 0.20, -0.66), (well + 0.11, -0.34), (well + 0.11, 0.34), (seat - 0.07, 0.86),
            (seat + 0.04, c + b - 0.04), (lip - 0.07, c + b + 0.10), (lip, c + h - 0.08), (lip - 0.14, c + h),
        ]
        hub_side = [(seat - 0.04, c + b + 0.10), (seat - 0.18, 0.92), (well, 0.40), (well, -0.36), (seat - 0.32, -0.66), (seat - 0.18, -1.62), (seat - 0.04, c - b - 0.10)]
        return Solid.revolve(tire_side + hub_side, 40, closed=True)

    def _trim_ring(self):
        """The deep bright ring that snaps over the outer lip and runs down into the dish."""
        z = self.center_z + self.lip_half
        lip = self.lip_r
        front = [(lip - 0.08, z - 0.02), (lip - 0.18, z + 0.10), (lip - 0.40, z + 0.04), (lip - 0.70, z - 0.55), (lip - 1.05, z - 1.25), (lip - 1.50, z - 1.85), (lip - 2.0, z - 2.15)]
        back = [(lip - 2.0, z - 2.25), (lip - 1.10, z - 1.38), (lip - 0.48, z - 0.10)]
        return Solid.revolve(front + back, 40, closed=True)

    def _face_z(self, r):
        """Front face of the slotted ring: nearly flat, rising a little to the rim."""
        return self.dish + 0.10 * max(0.0, min(1.0, (r - 4.15) / 1.4))

    def _slot(self, inset=0.0):
        """One slot's outline in (x, y), radial along +X: an oblong with round ends."""
        r0, r1, w = 4.52 + inset, 5.18 - inset, 0.31 - inset
        pts = [(r1 + w * math.cos(a), w * math.sin(a)) for a in [math.radians(-90 + 30 * k) for k in range(7)]]
        pts += [(r0 + w * math.cos(a), w * math.sin(a)) for a in [math.radians(90 + 30 * k) for k in range(7)]]
        return pts

    def _disc(self):
        """The pressed center: mounting pad, the raised inner ring, the slotted ring, the hump to the rim."""
        z0, t = self.dish, self.disc_t
        front = [
            (self.hole_r, 0.0), (self.hole_r, t), (2.80, t), (2.92, t + 0.10), (3.06, z0 + 0.30), (3.22, z0 + 0.52), (3.50, z0 + 0.58),
            (3.78, z0 + 0.52), (3.92, z0 + 0.22), (4.05, z0 + 0.02), (4.15, z0), (5.55, z0 + 0.10), (5.85, z0 + 0.04), (6.10, z0 - 0.20), (6.32, z0 - 0.62),
        ]
        back = [(6.20, z0 - 0.62), (5.98, z0 - 0.24), (5.55, z0 - 0.01), (4.12, z0 - 0.11), (3.90, z0 + 0.10), (3.75, z0 + 0.41), (3.50, z0 + 0.47), (3.26, z0 + 0.41), (3.14, z0 + 0.05), (3.02, 0.12), (2.94, 0.0)]
        disc = Solid.revolve(front + back, 40, closed=True)
        cuts = [Solid.prism(self._slot(), 0.1, 1.0).rot("z", 90.0 + 15.0 + 360.0 / SLOTS * k) for k in range(SLOTS)]
        for x, y in self.lug_points():
            cuts.append(Solid.cyl(0.31, -0.3, 0.45, 10).move(x, y, 0.0))
        return disc.cut(*cuts)

    def _pockets(self):
        """The dark wells behind the slots, lining their walls."""
        solid = Solid()
        top, low = self._slot(0.012), self._slot(0.06)
        for k in range(SLOTS):
            ring = [(x, y, self._face_z(math.hypot(x, y)) - 0.012) for x, y in top]
            floor = [(x, y, self.dish - 0.45) for x, y in low]
            solid.join(Solid.loft([ring, floor], cap_start=False).rot("z", 90.0 + 15.0 + 360.0 / SLOTS * k))
        return solid

    def _cap(self):
        """Domed chrome cap; a red medallion on its face with bright GT on it."""
        r, z1 = self.cap_r, self.cap_top
        dome = Solid.revolve([(r, self.disc_t), (r, z1 - 0.50), (r - 0.06, z1 - 0.28), (r - 0.20, z1 - 0.12), (r - 0.36, z1 - 0.04), (r - 0.42, z1 - 0.08)], 32)
        face = Solid.cyl(r - 0.40, z1 - 0.12, z1 - 0.06, 32)
        letters = Solid.prism([(x - 0.61, y - 0.40) for x, y in _G], z1 - 0.08, z1 + 0.0)
        letters.join(Solid.prism([(x + 0.07, y - 0.40) for x, y in _T], z1 - 0.08, z1 + 0.0))
        return dome, face, letters

    def _side(self):
        """One sidewall's section, (r, z out from the tire's center line), bead to shoulder."""
        half, lip, seat = self.section, self.lip_r, self.rim_r
        sh = self.tire_r - 0.42
        return [
            (seat + 0.10, 2.60),
            (lip + 0.04, self.rim_half + 0.06),
            (lip + 0.20, self.lip_half - 0.02),
            (lip + 0.45, half - 0.46), (lip + 0.62, half - 0.30), (lip + 0.85, half - 0.36),  # the rim guard
            (9.30, half - 0.12), (10.10, half - 0.02), (10.95, half - 0.04),  # where the letters stand
            (11.40, half - 0.14), (11.46, half - 0.05), (11.60, half - 0.06), (11.66, half - 0.18),  # the sidewall rib
            (12.05, half - 0.40), (12.22, half - 0.52), (12.26, half - 0.66),  # the shoulder step
            (sh + 0.03, self.tread + 0.22),
        ]

    def _side_z(self, r):
        side = self._side()[6:13]
        rs, zs = [p[0] for p in side], [p[1] for p in side]
        for k in range(len(rs) - 1):
            if r <= rs[k + 1]:
                t = (r - rs[k]) / (rs[k + 1] - rs[k])
                return zs[k] + t * (zs[k + 1] - zs[k])
        return zs[-1]

    def _tire(self):
        """Crowned tread with four grooves and blocks at the shoulders, plain sidewalls with a rib."""
        c, tread, ro = self.center_z, self.tread, self.tire_r
        wall = self._side()
        wall = wall + [(r, -z) for r, z in reversed(wall)]
        body = Solid.revolve([(r, z + c) for r, z in wall], 40, closed=True)

        sh = (ro - 0.42, tread + 0.20)
        grooves = (-0.62, -0.22, 0.22, 0.62)  # middles, as shares of the half tread
        gw, gd = 0.12, 0.32
        count = 90

        def crown(z):
            return ro - 0.16 * (z / tread) ** 2

        rings = []
        for i in range(count):
            a = TAU * i / count
            notch = i % 3 == 2  # every third station is the gap between two shoulder blocks
            drop = 0.24 if notch else 0.0
            half = []
            half.append((sh[0] - 0.08, sh[1] - 0.05))
            half.append((sh[0] + (0.0 if notch else 0.12), sh[1] + (0.0 if notch else 0.06)))
            half.append((crown(tread) - drop, tread))
            half.append((crown(0.86 * tread) - drop, 0.86 * tread))
            g = grooves[3] * tread
            half.append((crown(g + gw) - drop * 0.6, g + gw))
            half.append((ro - gd, g + gw * 0.6))
            half.append((ro - gd, g - gw * 0.6))
            half.append((crown(g - gw), g - gw))
            g = grooves[2] * tread
            half += [(crown(g + gw), g + gw), (ro - gd, g + gw * 0.6), (ro - gd, g - gw * 0.6), (crown(g - gw), g - gw)]
            section = [(r, -z) for r, z in half] + [(r, z) for r, z in reversed(half)]
            rings.append([(r * math.cos(a), r * math.sin(a), z + c) for r, z in section])
        return body.join(_band(rings))

    def _text(self, top):
        """GT RADIAL in raised letters on the outer sidewall: round the top, or round the bottom reading the same way."""
        h, stroke, gap = 0.95, 0.17, 0.16
        base = 9.85 if top else 9.85 + h
        widths = [(_STROKES[ch][0] * h if ch != " " else 0.35) for ch in TIRE_TEXT]
        total = sum(widths) + gap * (len(TIRE_TEXT) - 1)
        out = Solid()
        u = -total / 2.0
        k = 0
        for ch, w in zip(TIRE_TEXT, widths):
            if ch != " ":
                for line in _STROKES[ch][1]:
                    pts = [(u + x * h, y * h) for x, y in line]
                    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                        d = math.hypot(x1 - x0, y1 - y0)
                        ux, uy = (x1 - x0) / d, (y1 - y0) / d
                        e, s2 = stroke * 0.5, stroke * 0.5
                        quad = [(x0 + ux * t - uy * n, y0 + uy * t + ux * n) for t, n in ((-e, -s2), (d + e, -s2), (d + e, s2), (-e, s2))]
                        out.join(Solid.prism(quad, 0.0, 1.0 + 0.01 * (k % 2)))
                        k += 1
            u += w + gap
        c = self.center_z
        for v in out.bm.verts:
            x, y, w = v.co
            r = base + y if top else base - y
            a = math.pi / 2.0 - x / base if top else -math.pi / 2.0 + x / base
            z = self._side_z(r) + (0.05 + 0.002 * (w - 1.0) * 100.0 if w > 0.5 else -0.03)
            v.co = (r * math.cos(a), r * math.sin(a), c + z)
        return out

    def _letters(self):
        outer = self._text(True).join(self._text(False))
        # turned half round about the upright, so that it reads the right way from inboard
        inner = outer.copy().move(0.0, 0.0, -self.center_z).scale(-1.0, 1.0, -1.0).move(0.0, 0.0, self.center_z)
        return outer.join(inner)

    def solid(self):
        dome, face, letters = self._cap()
        out = self._disc()
        out.join(dome, letters)
        out.join(self._trim_ring(), material=TRIM)
        out.join(self._pockets(), material=POCKET)
        out.join(self._rim(), material=RIM)
        out.join(self._tire(), material=RUBBER)
        out.join(self._letters(), material=LETTERS)
        out.join(face, material=MEDALLION)
        # valve stem, between two slots
        stem = Solid.cyl(0.16, 0.50, 0.95, 8).join(Solid.cyl(0.10, 0.90, 1.55, 8, chamfer=0.03)).rot("y", 14.0).move(5.62, 0.0, 0.0).rot("z", 90.0)
        return out.join(stem, material=RUBBER)

    def mesh(self):
        """The wheel, tire and cap as one mesh, shared by every wheel of an asset."""
        if self._mesh is None:
            self._mesh = self.solid().mesh("mustang_road_wheel")
        return self._mesh

    # ---- lug nuts ----------------------------------------------------------------

    def lug_points(self):
        """Lug centers (x, y) in the mesh's frame, numbered clockwise from the top seen from outboard."""
        return [(self.lug_r * math.sin(TAU * i / self.studs), self.lug_r * math.cos(TAU * i / self.studs)) for i in range(self.studs)]

    def lug_nut(self):
        """Bright capped nut with a cone seat: bearing plane z = 0, outward +Z."""
        key = ("mustang_lug_nut",)
        cache = fasteners._mesh_cache
        if key not in cache:
            af = 0.8125
            corner = af / math.sqrt(3.0)
            nut = Solid.prism([(corner * math.cos(TAU * k / 6), corner * math.sin(TAU * k / 6)) for k in range(6)], 0.0, 0.60)
            nut.join(Solid.revolve([(af / 2.0 * 0.98, 0.60), (af / 2.0 * 0.90, 0.78), (af / 2.0 * 0.55, 0.93), (0.0, 0.98)], 12))
            nut.join(Solid.revolve([(0.27, -0.14), (af / 2.0 * 0.98, 0.0), (af / 2.0 * 0.98, 0.04)], 12))
            fasteners._store(key, "mustang_lug_nut_chrome", nut, "chrome")
        return cache[key]

    def lug_placements(self, side, face):
        """Where the five nuts go for a wheel square to the car: ``[(point, direction), ...]``."""
        s = 1.0 if side == "lh" else -1.0
        return [((face[0] + s * self.disc_t, face[1] + s * x, face[2] + y), (s, 0.0, 0.0)) for x, y in self.lug_points()]

    # ---- fitting -------------------------------------------------------------------

    def place(self, b, part_id, side, face, out=None):
        """Draw the wheel as ``part_id``. ``face`` is the middle of its mounting face; ``side`` is 'lh' or 'rh'."""
        s = 1.0 if side == "lh" else -1.0
        return b.part(part_id, self.mesh(), at=face, aim=out or (s, 0.0, 0.0), spin=90.0 * s, material=self.materials)

    def fit(self, b, part_id, side, face, nut_label=None):
        """The wheel and, when the reference has the group ``<part_id>.lug_nut``, its five nuts."""
        self.place(b, part_id, side, face)
        group = f"{part_id}.lug_nut"
        if group in b.spec.groups and b.spec.counted(group):
            b.fasteners(group, nut_label or "Lug nut", self.lug_nut(), self.lug_placements(side, face))


def _band(rings):
    """Closed band from sections that are themselves closed loops (a ring torus of arbitrary section)."""
    solid = Solid()
    bm = solid.bm
    import bmesh

    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    n, m = len(loops), len(loops[0])
    for i in range(n):
        a, b = loops[i], loops[(i + 1) % n]
        for j in range(m):
            k = (j + 1) % m
            bm.faces.new((a[j], b[j], b[k], a[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return solid
