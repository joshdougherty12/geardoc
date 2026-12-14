"""Where each assembly sits in the 1969 Mustang."""

import math

from mathutils import Matrix, Vector


class Car:
    """The car's frame (inches): X = 0 on the centreline with +X the car's left, Y = 0 at the front
    wheel centres with +Y toward the rear, Z = 0 on the ground.

    A placement is the point in this frame where an assembly's own datum sits, and how far the
    assembly is tipped down toward the rear. The engine and the transmission share one line; the
    axles stand level; the body, interior, chassis and wiring are drawn in this frame itself.
    """

    def __init__(self, spec):
        d = spec.dim
        self.spec = spec
        self.wheelbase = d("car.wheelbase")
        self.spindle_z = d("car.tire_radius")
        self.front_axle = Vector((0.0, 0.0, self.spindle_z))
        self.rear_axle = Vector((0.0, self.wheelbase, self.spindle_z))
        self.tilt = math.radians(d("car.layout.powertrain_angle"))
        self.engine = Vector((0.0, d("car.layout.engine_setback"), d("car.layout.crank_height")))
        self.firewall_y = d("car.layout.firewall")
        ground = (Vector((0.0, 0.0, 0.0)), 0.0)
        self.placements = {
            "351w_v8": (self.engine, self.tilt),
            "351w_induction": (self.engine, self.tilt),
            "autolite_4300_4v": (self.engine, self.tilt),
            "351w_accessories": (self.engine, self.tilt),
        }
        # the transmission's datum is the engine's, moved back along the crankshaft line by the rear plate
        self.transmission = self.place("351w_v8", (0.0, d("car.layout.engine_plate"), 0.0))
        self.placements.update(
            {
                "ford_toploader_4spd": (self.transmission, self.tilt),
                "ford_9in_rear": (self.rear_axle, 0.0),
                "mustang_front_end": (self.front_axle, 0.0),
                "mustang_body": ground,
                "mustang_interior": ground,
                "mustang_cooling": ground,
                "mustang_chassis": ground,
                "mustang_electrical": ground,
            }
        )

    def matrix(self, asset):
        """An assembly's own frame to the car's, as a 4 x 4 matrix (inches)."""
        origin, tilt = self.placements[asset]
        return Matrix.Translation(origin) @ Matrix.Rotation(-tilt, 4, "X")

    def place(self, asset, point):
        """A point given in an assembly's own frame, in the car's."""
        return self.matrix(asset) @ Vector(point)

    def local(self, asset, point):
        """A point given in the car's frame, in an assembly's own."""
        return self.matrix(asset).inverted() @ Vector(point)

    def direction(self, asset, vector):
        """A direction given in an assembly's own frame, in the car's."""
        return self.matrix(asset).to_3x3() @ Vector(vector)
