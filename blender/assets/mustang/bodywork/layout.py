"""Every number the body builder uses that is not read straight from the reference.

Car frame, inches: +X the car's left, the front is -Y, +Z up, Z = 0 on the ground.
The car's outside shape lives in the reference's Curve, Section and Plan tables (``tables.py``).
"""

import re

import numpy as np

from .skin import BodySkin, HoodSkin
from .tables import Tables

GAP = 0.18  # shut lines
HEM_OUT = 0.06  # a folded edge stands this far outside the skin's own cut line (surface.HEM)
EDGE = GAP / 2.0 + HEM_OUT  # so a panel's skin is cut this far inside the middle of its gap


class Layout:
    def __init__(self, spec):
        self.spec = spec
        self.t = Tables()
        d = spec.dim
        self.body = BodySkin(self.t)
        self.hood = HoodSkin(self.t, self.body)
        self.axle_y = d("body.wheelbase")
        self.rocker_z = d("body.layout.rocker_height")
        # neighbours' rows
        c = d("car.tire_radius")
        self.tire_r = c
        self.rail_over_axle = c + d("raxle.layout.rail_z")
        self.spring_x = d("raxle.spring_centers") / 2.0
        self.spring_eye = (self.axle_y - d("raxle.layout.spring_front_eye_y"), c - d("raxle.layout.spring_front_eye_z"))
        self.shackle = (self.axle_y + d("raxle.layout.shackle_top_y"), c + d("raxle.layout.shackle_top_z"))
        self.shock_x = d("raxle.layout.shock_upper_x")
        self.shock_lh = self.axle_y + d("raxle.layout.shock_upper_lh_y")
        self.shock_rh = self.axle_y + d("raxle.layout.shock_upper_rh_y")
        self.shock_z = c + d("raxle.layout.shock_upper_z")
        self.firewall_y = d("body.dash_front")
        # the middle of each headlamp's glass
        z = d("body.layout.headlamp_z")
        self.lamp_in = (d("body.headlamp_inner"), d("body.layout.headlamp_inner_y"), z)
        self.lamp_out = (d("body.layout.headlamp_outer_x"), d("body.layout.headlamp_outer_y"), z)
        # the steering column's line, from two points of it
        a, b = self.numbers("cabin.layout.column_flange"), self.numbers("cabin.layout.column_floor")
        self.column = a + (b - a) * (self.firewall_y - a[1]) / (b[1] - a[1])

    def numbers(self, row):
        """The numbers of a row that holds a point."""
        return np.array([float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", self.spec.dims[row]["text"])])

    # seams along the side, as y(z)
    def door_front(self, z):
        return float(np.interp(z, [8.0, 11.8, 15.0, 19.5, 23.0, 27.5, 31.2, 33.0, 34.2], [35.4, 34.8, 34.0, 33.0, 32.3, 33.0, 34.6, 36.1, 36.6]))

    DOOR_REAR = 83.2
    ROCKER_TOP = 11.8
    TAIL_SEAM = 140.2  # quarter panel to quarter extension
    NOSE_SEAM = -24.0  # fender to fender extension, at the crease
    GLASS_TOP_DROP = 1.35  # the side glass's top edge below the roof rail


