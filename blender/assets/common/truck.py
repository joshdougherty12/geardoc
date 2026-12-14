"""Figures that more than one assembly has to agree on: wheels, tires and where the frame runs.

Each drivetrain and axle asset is built around its own datum, as it would sit
on a bench. The brackets that stay on the frame are drawn where the frame
holds them at ride height, so the numbers below have to be the same in every
asset that touches the frame. Sizes with a row in docs/VEHICLE_SPEC.md are read
from it; the plain numbers are estimates (see the layout tables there).
"""

import math

from mathutils import Matrix, Vector

from . import wheels

MM = 1.0 / 25.4


def _ease(t):
    """Smooth step from 0 to 1."""
    t = min(max(t, 0.0), 1.0)
    return t * t * (3.0 - 2.0 * t)


class Truck:
    """Where each assembly sits in the truck, and the frame every assembly hangs from.

    Vehicle frame (inches): X = 0 on the centreline with +X the truck's left,
    Y = 0 at the front axle centreline with +Y toward the rear, Z = 0 on the
    ground. A placement is the point in this frame where an assembly's own
    datum sits, and how far the assembly is tipped down toward the rear: the
    axles, frame and body stand level, the engine and the transmission with
    its transfer case share Ford's engine and driveline angle.

    Figures with a row in docs/VEHICLE_SPEC.md are read from it; the plain
    numbers (the stations where the frame changes height and width) are
    estimates.
    """

    def __init__(self, spec):
        d = spec.dim
        self.spec = spec
        self.wheelbase = d("body.wheelbase")
        self.spindle_z = d("truck.tire_diameter") / 2.0  # tires are drawn round, standing on the ground
        self.front_axle = Vector((0.0, 0.0, self.spindle_z))
        self.rear_axle = Vector((0.0, self.wheelbase, self.spindle_z))
        self.tilt = math.radians(d("truck.powertrain_angle"))
        self.engine = Vector((-d("truck.layout.engine_offset"), d("truck.layout.engine_setback"), d("truck.layout.crank_height")))
        self.placements = {name: (self.engine, self.tilt) for name in ("300_i6", "carter_yfa_1bbl", "ford_1986_stock_options")}
        # the transmission's datum is the engine's, moved back along the crankshaft line by the rear cover plate
        self.drivetrain = self.place("300_i6", (0.0, d("trans.layout.engine_plate_thickness"), 0.0))
        self.placements.update(
            {
                "np435_4spd": (self.drivetrain, self.tilt),
                "bw1345_tcase": (self.drivetrain, self.tilt),
                "f150_driveshafts": (self.drivetrain, self.tilt),
                "dana44_ttb": (self.front_axle, 0.0),
                "ford_88_rear": (self.rear_axle, 0.0),
                "chassis_body": (Vector((0.0, 0.0, 0.0)), 0.0),
            }
        )

        # ---- stations along the truck ------------------------------------------
        self.bumper_y = -d("body.front_overhang")  # front face of the front bumper
        self.rear_y = d("body.length") - d("body.front_overhang")  # rear face of the tailgate
        self.cab_back_y = d("body.bumper_to_cab_back") - d("body.front_overhang")
        self.firewall_y = d("truck.layout.firewall")
        self.clutch_master = Vector((19.0, self.firewall_y, 38.0))  # where the clutch master cylinder's flange meets the dash panel

        # ---- frame rails ---------------------------------------------------------
        self.rail_h = d("chassis.rail_depth")
        self.rail_w = d("chassis.rail_flange")
        self.rail_t = d("chassis.rail_thickness")
        # Underside of the rails: high over the front axle, low under the cab, kicked up over the rear axle.
        self.front_rail_bottom = self.spindle_z + d("truck.layout.front_frame_height")
        self.mid_rail_bottom = d("body.cab_height") - d("body.frame_to_roof") - self.rail_h
        self.rear_rail_bottom = d("body.load_height") - d("truck.layout.floor_stack") - self.rail_h
        self.drop_y = (16.0, 29.0)  # where the rails come down, and spread, behind the front suspension
        self.kick_y = (75.0, 94.0)  # where they rise ahead of the rear axle
        # Half the width over the rails: narrow beside the engine, wider under the cab, widest from the kick-up back.
        self.front_half = d("truck.layout.front_frame_width") / 2.0
        self.mid_half = d("truck.layout.mid_frame_width") / 2.0
        self.rear_half = d("truck.layout.rear_frame_width") / 2.0
        self.frame_front_y = self.bumper_y + 2.84  # front ends of the rails, behind the bumper
        self.frame_rear_y = self.rear_y - 3.2

    def matrix(self, asset):
        """An assembly's own frame to the vehicle frame, as a 4 x 4 matrix (inches)."""
        origin, tilt = self.placements[asset]
        return Matrix.Translation(origin) @ Matrix.Rotation(-tilt, 4, "X")

    def place(self, asset, point):
        """A point given in an assembly's own frame, in the vehicle frame."""
        return self.matrix(asset) @ Vector(point)

    def local(self, asset, point):
        """A point given in the vehicle frame, in an assembly's own frame."""
        return self.matrix(asset).inverted() @ Vector(point)

    def direction(self, asset, vector):
        """A direction given in an assembly's own frame, in the vehicle frame."""
        return self.matrix(asset).to_3x3() @ Vector(vector)

    def rail_bottom(self, y):
        """Height of the rails' underside above the ground at station ``y``."""
        z = self.front_rail_bottom + (self.mid_rail_bottom - self.front_rail_bottom) * _ease((y - self.drop_y[0]) / (self.drop_y[1] - self.drop_y[0]))
        return z + (self.rear_rail_bottom - self.mid_rail_bottom) * _ease((y - self.kick_y[0]) / (self.kick_y[1] - self.kick_y[0]))

    def rail_top(self, y):
        return self.rail_bottom(y) + self.rail_h

    def rail_outer(self, y):
        """Outer face of the left rail at station ``y`` (the right rail mirrors it)."""
        half = self.front_half + (self.mid_half - self.front_half) * _ease((y - self.drop_y[0]) / (self.drop_y[1] - self.drop_y[0]))
        return half + (self.rear_half - self.mid_half) * _ease((y - self.kick_y[0]) / (self.kick_y[1] - self.kick_y[0]))

    def rail_inner(self, y):
        """Inner edge of the left rail's flanges."""
        return self.rail_outer(y) - self.rail_w

    def rail_over_axle(self, asset, y):
        """Underside of the rails above an axle model's own datum, at that model's station ``y``."""
        origin, _tilt = self.placements[asset]
        return self.rail_bottom(origin.y + y) - origin.z

    # ---- where the driveshafts end ---------------------------------------------

    def front_pinion_joint(self):
        """Centre of the universal joint at the front axle's pinion yoke."""
        from ..front_axle.layout import Layout

        axle = Layout(self.spec)
        return self.front_axle + Vector((axle.diff_x, axle.pinion_joint_y, axle.pinion_z))

    def rear_pinion_joint(self):
        """Centre of the universal joint at the rear axle's pinion flange."""
        from ..rear_axle.layout import Layout

        axle = Layout(self.spec)
        return self.rear_axle + Vector((axle.diff_x, axle.joint_y, axle.pinion_z))


class Wheels:
    """The road wheel: 15 x 6 steel disc wheel with a P235/75R15 tire."""

    def __init__(self, spec):
        d = spec.dim
        self.bolt_circle = d("raxle.wheel_bolt_circle")
        self.studs = 5
        self.rim_d = d("raxle.wheel_diameter")
        self.rim_w = d("truck.wheel_rim_width")
        self.tire_w = d("truck.tire_section_width") * MM
        self.tire_od = d("truck.tire_diameter")
        # ---- estimates ------------------------------------------------------
        self.centre_bore = d("truck.layout.wheel_centre_bore")
        self.face_z = -d("truck.layout.wheel_offset")  # rim centre inboard of the mounting face
        self.disc_t = 0.16
        self.stud_d = 0.5
        self._mesh = None

    def solid(self):
        return wheels.wheel_and_tire((self.tire_od, self.tire_w), self.rim_d, self.rim_w, self.bolt_circle, self.studs, self.centre_bore, self.face_z)

    def mesh(self):
        """One mesh for every wheel of an asset (material slots: wheel, tire)."""
        if self._mesh is None:
            self._mesh = self.solid().mesh("road_wheel")
        return self._mesh

    materials = ["paint_argent", "rubber_black"]
