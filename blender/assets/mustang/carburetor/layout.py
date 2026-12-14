"""Where everything in the Autolite 4300 sits.

The carburetor's own frame, inches: origin at the middle of the mounting flange's underside, +X the
car's left, the front -Y, +Z up. ``put``, ``p`` and ``d`` take it to the engine's frame, tipped so the
carburetor sits level in the car. Angles of the moving parts are turns about +X.

The linkage's pins are read from the reference (``20-induction-ignition.md``); ``src/sim/
mustang-carburetor.ts`` moves the same pins.
"""

import math
import re

from mathutils import Matrix, Vector

NUMBER = re.compile(r"-?\d+(?:\.\d+)?")


def numbers(spec, dim_id):
    """Every number in a row's value cell."""
    return [float(n) for n in NUMBER.findall(spec.dims[dim_id]["text"])]


class Layout:
    def __init__(self, spec):
        self.spec = spec

        def n(name):
            return numbers(spec, f"eng.carb.layout.{name}")

        intake = "eng.intake.layout."
        tilt = math.radians(spec.dim(intake + "pad_tilt"))
        pad = Vector(numbers(spec, intake + "pad"))
        up = Vector((0.0, -math.sin(tilt), math.cos(tilt)))
        self.gasket = spec.dim(intake + "gasket")
        origin = pad + up * (2.0 * self.gasket + spec.dim("eng.intake.spec.spacer"))
        self.matrix = Matrix.Translation(origin) @ Matrix.Rotation(tilt, 4, "X")
        self.turn = Matrix.Rotation(tilt, 3, "X")

        # ---- castings
        self.stud_x, self.stud_y = n("studs")
        self.ear_t = n("flange")[1]
        self.joint_low, self.joint_high = n("joint_low")[0], n("joint_high")[0]
        self.sheet = 0.03  # each casting gasket
        self.body_z = (self.joint_low + self.sheet, self.joint_high)
        self.horn_z = self.joint_high + self.sheet
        self.seat_z, seat_d, self.seat_y = n("seat")
        self.seat_r = seat_d / 2.0
        self.bowl_front, self.rear = n("body_ends")
        self.bowl_x, self.body_x = (w / 2.0 for w in n("body_width"))
        self.horn_y, self.horn_len, self.horn_wid, self.horn_top = n("choke_horn")
        self.vent_x, self.vent_y, self.vent_top, vent_d = n("vent_tubes")
        self.vent_r = vent_d / 2.0
        self.tower = n("power_tower")
        self.stud_at = n("stud")
        self.inlet = Vector(n("inlet"))
        self.elbow = Vector((-0.2, self.inlet.y, 2.95))  # the corner the fuel turns at
        self.inlet_dir = (self.inlet - self.elbow).normalized()
        self.bore_x = n("bores")
        self.bore_r = (spec.dim("eng.carb.spec.primary_bore") / 2.0, spec.dim("eng.carb.spec.secondary_bore") / 2.0)
        self.throat_r = (spec.dim("eng.carb.spec.venturi") / 2.0, n("secondary_venturi")[0] / 2.0)
        self.well_w, self.well_z = n("wells")
        self.well_x = 0.98
        boost = n("booster")
        self.boost_r, self.boost_z = boost[0] / 2.0, (boost[1], boost[2])
        self.spark = n("spark_port")
        self.clean_air = n("clean_air")
        self.idle_air = n("idle_air_screw")
        self.mixture = n("mixture_screws")
        self.cap_x, self.cap_y, self.cap_z, cap_d = n("choke_cap")
        self.cap_r = cap_d / 2.0
        self.comp_y, self.comp_z = n("compensator")

        # ---- shafts and plates: (y, z)
        self.primary = tuple(n("primary_shaft"))
        self.secondary = tuple(n("secondary_shaft"))
        ends = n("shaft_ends")
        self.primary_ends, self.secondary_ends = (ends[0], ends[1]), (ends[2], ends[3])
        self.closed = n("plate_closed")[0]

        # ---- left side: how far out each piece runs
        self.ball = Vector(n("throttle_stud"))
        self.lever_x = (2.90, 2.98)  # throttle lever's plate
        self.pickup_pin = Vector(n("pickup_pin"))
        self.secondary_pin = Vector(n("secondary_pin"))
        self.arm_x = (self.pickup_pin.x, self.pickup_pin.x + 0.06)  # pickup and secondary levers' plates
        self.pump_pivot = Vector(n("pump_pivot"))
        self.pump = n("pump_piston")
        self.pump_rod_top = Vector(n("pump_rod_top"))
        self.pump_rod_low = Vector(n("pump_rod_low"))
        dash = n("dashpot")
        self.dashpot, self.dashpot_r = Vector(dash[0:3]), dash[3] / 2.0
        a = math.radians(14.0)
        self.dash_dir = Vector((0.0, math.cos(a), math.sin(a)))

        # ---- choke: drawn open, as on a warm engine
        self.choke_shaft = tuple(n("choke_shaft"))
        self.choke_plate = tuple(n("choke_plate"))
        self.choke_open = 80.0
        rod = n("choke_rod")
        self.choke_top, self.choke_low = Vector(rod[0:3]), Vector(rod[3:6])

        # ---- air valve and its damper
        self.air_shaft = tuple(n("air_valve_shaft"))
        _across, self.air_front, self.air_rear = n("air_valve_plate")
        self.air_x = (1.74, 1.80)  # its lever's plate
        self.air_pin = tuple(n("air_valve_lever"))
        pivot = n("damper_pivot")
        self.damper_x = pivot[0] + 0.12
        self.damper_pivot = (pivot[1], pivot[2])
        self.damper_rear = tuple(n("damper_rear"))
        self.damper_front = tuple(n("damper_front"))
        self.damper_well = n("damper_well")

        fl = n("float")
        self.float_y, self.float_z, self.float_len = fl

        # where the eleven air horn screws sit: x, y, height of the head's seat; the long one is the last
        low, shoulder = 2.64, 2.86
        self.horn_screws = [
            (-1.85, -3.42, low), (1.85, -3.42, low), (-2.02, -2.05, low), (2.02, -2.05, low),
            (-0.72, -2.95, low), (1.12, -2.5, low), (-2.06, 0.12, shoulder), (2.06, 0.12, shoulder),
            (0.0, 2.13, shoulder), (-1.78, 1.84, shoulder), (1.78, 1.84, shoulder),
        ]
        # the six from underneath
        self.base_screws = [(-1.6, -2.3), (1.6, -2.3), (-1.9, 0.1), (1.9, 0.1), (-1.15, 1.97), (1.15, 1.97)]

    def put(self, solid):
        return solid.transform(self.matrix)

    def p(self, x, y=None, z=None):
        return self.matrix @ (Vector(x) if y is None else Vector((x, y, z)))

    def d(self, x, y=None, z=None):
        return self.turn @ (Vector(x) if y is None else Vector((x, y, z)))


def build_part(b, L, node_id, solid, origin=None, **kw):
    """A part drawn in the carburetor's frame; ``origin`` (that frame too) is what it turns about."""
    return b.part(node_id, L.put(solid), origin=tuple(L.p(origin)) if origin is not None else None, **kw)


def build_screws(b, L, group, label, mesh, places):
    """Fasteners at ``(point, direction)`` in the carburetor's frame."""
    out = []
    for place in places:
        out.append((tuple(L.p(place[0])), tuple(L.d(place[1])), *place[2:]))
    return b.fasteners(group, label, mesh, out)
