"""Every number the cabin's builders use that is shared between them.

Car frame, inches: +X the car's left, the front is -Y, +Z up, Z = 0 on the ground. Figures with a
row in the reference are read from it (``docs/vehicles/1969_ford_mustang_gt/75-interior.md``, and
``70-body.md`` for the metal the interior lies against). A plain number here is a drawing proportion.
"""

import math
import re

import numpy as np
from mathutils import Matrix, Vector

from . import tables

NUMBER = re.compile(r"-?\d+(?:\.\d+)?")


class Layout:
    CARPET = 0.32  # carpet and its pad, over the body's floor
    PANEL_T = 0.12

    def __init__(self, spec):
        self.spec = spec
        self.own = tables.curves("75-interior.md")
        self.body = tables.curves("70-body.md")
        r = self.row

        # dash
        self.face = Vector(r("cluster_face"))
        self.tilt = math.radians(r("cluster_tilt")[0])
        self.pods = {name: r(f"pod_{name}")[0] for name in ("temp", "speedo", "tach", "fuel")}
        self.pod_large = [d / 2.0 for d in r("pod_large")]  # ring, opening, dial radii
        self.pod_small = [d / 2.0 for d in r("pod_small")]
        self.pod_depth = r("pod_depth")[0]
        self.clock_x = r("clock")[0]
        self.clock_r = [d / 2.0 for d in r("clock_size")]
        self.dash_x = r("dash_width")[0]
        self.lip_y, self.lip_z = r("brow_lip")
        self.dash_bottom = r("dash_bottom")

        # column and wheel
        # The column runs straight from the steering box's coupling (60-front-end.md) to the wheel.
        self.wheel = Vector(r("wheel_center"))
        self.flange = Vector(r("column_flange"))
        self.axis = (self.wheel - self.flange).normalized()  # toward the driver
        self.up = (Vector((0.0, 0.0, 1.0)) - self.axis * self.axis.z).normalized()  # up the plane of the wheel
        self.wheel_r = spec.dim("cabin.wheel_diameter") / 2.0

    # ---- the reference ------------------------------------------------------

    def row(self, name):
        """The numbers in one of the section's ``cabin.layout`` rows, in order."""
        return [float(n) for n in NUMBER.findall(self.spec.dims[f"cabin.layout.{name}"]["text"])]

    def yz(self, name):
        """A curve of the section as (y, z) points."""
        return [(y, z) for _x, y, z in self.own[name]]

    # ---- frames ---------------------------------------------------------------

    def panel(self, x, depth=0.0):
        """Frame on the face of either dash panel: local x to the driver's right, y up the face, z toward the driver."""
        c, s = math.cos(self.tilt), math.sin(self.tilt)
        w = Vector((0.0, c, s))
        o = Vector((x, self.face.y, self.face.z)) - w * depth
        return frame(o, (-1.0, 0.0, 0.0), (0.0, -s, c))

    def face_frame(self, depth=0.0):
        """Frame of the same plane with local x the car's own X, y up the face, z out toward the driver (a mirrored frame)."""
        c, s = math.cos(self.tilt), math.sin(self.tilt)
        o = self.face - Vector((0.0, c, s)) * depth
        return Matrix(((1.0, 0.0, 0.0, 0.0), (0.0, -s, c, o.y), (0.0, c, s, o.z), (0.0, 0.0, 0.0, 1.0)))

    def panel_y(self, z):
        """Where the dash panels' face is at a height."""
        return self.face.y - (z - self.face.z) * math.tan(self.tilt)

    def column(self, distance=0.0):
        """Frame on the column's axis, ``distance`` up it from the middle of the wheel: local z toward the driver, y up."""
        return frame(self.wheel + self.axis * distance, self.up.cross(self.axis), self.up)

    def column_at(self, y):
        """The column's centre at a station."""
        return self.wheel + self.axis * ((y - self.wheel.y) / self.axis.y)

    # ---- floor ------------------------------------------------------------------

    def floor_z(self, y):
        pts = [(p[1], p[2]) for p in self.body["inside.floor"]]
        return float(np.interp(y, *zip(*pts)))

    def crown_z(self, y):
        pts = [(p[1], p[2]) for p in self.body["inside.tunnel"]]
        return float(np.interp(y, *zip(*pts)))

    def carpet_z(self, x, y):
        """Top of the carpet: over the floor as the body draws it (``bodywork/structure.py``: a cosine from tunnel to floor)."""
        z = self.floor_z(y)
        crown = self.crown_z(y)
        half = float(np.interp(y, [18.8, 90.0], [9.6, 6.6]))
        t = min(abs(x) / half, 1.0)
        if y <= 99.0 and crown > z:
            z += (crown - z) * (1.0 if t < 0.35 else 0.5 + 0.5 * math.cos(math.pi * (t - 0.35) / 0.65))
        return z + self.CARPET


def frame(origin, u, v):
    """Matrix of a frame at ``origin`` whose local x runs along ``u`` and y along ``v``."""
    u, v = Vector(u).normalized(), Vector(v).normalized()
    w = u.cross(v)
    o = Vector(origin)
    return Matrix(((u.x, v.x, w.x, o.x), (u.y, v.y, w.y, o.y), (u.z, v.z, w.z, o.z), (0.0, 0.0, 0.0, 1.0)))
