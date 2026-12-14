"""Where everything in the frame, the body and the truck's systems sits.

This asset is drawn in the vehicle frame itself (inches): X = 0 on the truck's
centreline with +X the truck's left, Y = 0 at the front axle centreline with +Y
toward the rear, Z = 0 on the ground. ``common/truck.py`` holds that frame, the
frame rails' profile and the place of every other assembly; this file adds the
body's stations and the points on the other assemblies that hoses, tubes,
wires and brackets of this asset have to meet.

Every figure with a row in docs/VEHICLE_SPEC.md is read from there
(``spec.dim``). Anything defined here as a plain number is a drawing
proportion and an estimate; nothing in this file is a specification.
"""

from mathutils import Vector

from ..common.truck import Truck
from ..drivetrain.layout import Layout as DrivetrainLayout
from ..engine.layout import Layout as EngineLayout
from ..front_axle.layout import Layout as FrontAxleLayout
from ..rear_axle.layout import Layout as RearAxleLayout


class Layout:
    def __init__(self, spec):
        d = spec.dim
        self.spec = spec
        T = self.truck = Truck(spec)
        # The other assemblies' own layouts, for the points this asset has to meet.
        self.E = EngineLayout(spec)
        self.D = DrivetrainLayout(spec)
        self.FA = FrontAxleLayout(spec)
        self.RA = RearAxleLayout(spec)

        # ---- frame (see Truck for the rails' profile) ---------------------------------
        self.rail_h, self.rail_w, self.rail_t = T.rail_h, T.rail_w, T.rail_t
        self.frame_y = (T.frame_front_y, T.frame_rear_y)
        # Crossmembers, front to rear: (front face, rear face). Ford's parts drawing gives their
        # order and shapes for four wheelbases at once, so every station here is an estimate.
        self.front_bar_y = (T.frame_front_y + 1.2, T.frame_front_y + 3.2)
        self.xm1_y = (-1.85, 2.05)  # under the engine, between the two axle arm pivots
        self.xm1_top = 19.85  # its low centre: under the oil pan's shallow front ...
        self.xm1_bottom = 16.35  # ... and over the front axle's shafts and arms
        self.xm1_left = (20.3, 23.1)  # its left half: over the front differential's carrier
        self.xm2_y = (71.9, 75.1)  # under the rear of the cab; the rear cab mounts stand over its ends
        self.xm3_y = (105.6, 109.8)  # ahead of the rear axle; the rear brake hose's bracket hangs from its rear wall
        self.xm4_y = (126.0, 129.0)  # the aft fuel tank's support, behind the rear axle
        self.xm5_y = (156.4, 159.4)  # between the rail ends
        # Body mounts along the rails. A specialist site's measured spacings (grade B) put the front cab
        # mount 46 in and the rear cab mount 94 in behind the radiator support's; where the set sits
        # along the frame is an estimate.
        self.support_mount_y = -20.5
        self.cab_mount_y = (self.support_mount_y + d("body.mount.front_cab"), self.support_mount_y + d("body.mount.rear_cab"))
        self.box_bolt_y = tuple(self.cab_mount_y[1] + d(f"body.mount.box_{i}") for i in (1, 2, 3))  # the box's three bolts a side
        self.bumper_bolt_dz = (-1.6, 1.6)  # two bumper bolts in each rail's front plate, about the rail's mid height
        # Steering gear: bolted through the left rail from outside, its sector shaft one Pitman arm's length
        # ahead of the drag link's stud on the front axle.
        stud = T.place("dana44_ttb", self.FA.pitman_stud)
        self.pitman_stud = stud
        self.sector = Vector((stud.x, stud.y - d("steering.pitman_arm_length"), 0.0))  # the sector shaft's axis (x, y)
        self.gear_bolts = [(self.sector.y - 2.5, 25.9), (self.sector.y + 2.5, 25.9), (self.sector.y, 22.3)]  # (y, z) in the rail's web
        # Rear brake hose: its upper end, on a tab of the crossmember ahead of the rear axle.
        from ..rear_axle import housing as rear_housing

        self.rear_hose_end = T.place("ford_88_rear", (rear_housing.junction_x(self.RA) + 2.0, -7.5, self.RA.frame_z + 1.2))

        # ---- body stations, along the truck ---------------------------------------------
        # Published: the bumper's front face, the cab's back, the box's inside length. The rest is scaled
        # from Ford's 1982 side view and the 1986 brochure photos, or chosen to clear the engine.
        self.bumper_y = T.bumper_y  # front face of the front bumper
        self.grille_y = -25.2  # face of the grille and headlamp doors
        self.hood_y = (-24.6, 20.4)  # hood: leading edge, rear edge at the cowl
        self.support_y = (-21.2, -19.7)  # radiator support: front and rear faces (its mounts are at support_mount_y)
        self.firewall_y = T.firewall_y  # engine side of the dash panel
        self.windshield_y = (26.5, 43.0)  # windshield: base, top (front edge of the roof)
        self.door_y = (29.5, 72.0)  # door opening: front and rear edges
        self.cab_back_y = T.cab_back_y  # outside of the cab's back panel
        self.box_y = (self.cab_back_y + 1.5, T.rear_y)  # box: front panel's outside, tailgate's outside
        self.tailgate_t = 2.04
        self.box_inside_y = (T.rear_y - self.tailgate_t - d("body.box_length"), T.rear_y - self.tailgate_t)  # load floor: front panel to tailgate

        # ---- body stations, up from the ground ---------------------------------------------
        self.rocker_z = 19.0  # bottom edge of the cab sills, the fenders behind the wheels and the box sides
        self.floor_z = T.mid_rail_bottom + T.rail_h + 1.8  # cab floor, on its mounts
        self.tunnel_z = 31.5  # top of the cab floor's hump over the transmission
        self.load_floor_z = d("body.load_height")
        self.belt_z = self.load_floor_z + d("body.box_depth")  # top of the box sides, and the cab's belt line
        self.hood_z = (48.4, 50.6)  # hood top at its leading and rear edges (the front clears the radiator cap)
        self.cowl_z = 46.0  # top of the dash panel, under the cowl
        self.roof_z = d("body.cab_height")
        self.apron_top_z = 45.5  # the aprons' top ledge, where the fenders bolt down
        self.support_z = (27.9, 46.9)  # radiator support: bottom (on its mounts), top
        self.bumper_z = (20.4, 28.4)  # front bumper face: bottom, top

        # ---- body stations, across the truck ----------------------------------------------
        self.body_half = d("body.width_max") / 2.0  # over the cab, fender and box sides
        self.box_inside_half = d("body.box_width") / 2.0
        self.wheelhouse_half = d("body.box_width_wheelhouses") / 2.0
        self.apron_x = 25.0  # engine compartment side wall: the fender apron's inner face, between the spring tower and the tire
        self.apron_ledge_x = 31.4  # the apron's top ledge runs out to here; the hood's edge and the fender's flange meet over it
        self.wheel_opening_r = 18.5  # front and rear wheel openings, round the axle centres
        self.driver_x = 14.5  # steering column and the driver's seat position

        # ---- where the systems meet the body ----------------------------------------------
        # Fuel filler doors, both in the left box side (1986 brochure photo): centre (y, z); the doors are door_w x door_h.
        self.filler_door = {"mid": (90.5, 44.0), "aft": (143.0, 44.0)}
        self.filler_door_size = (5.6, 6.4)
        # On the dash panel (engine side), all at firewall_y: booster axis, clutch master (from the truck layout), column.
        self.booster = Vector((11.0, self.firewall_y, 39.5))
        self.clutch_master = T.clutch_master
        self.column_dash = Vector((self.driver_x, self.firewall_y, 31.5))  # where the steering shaft passes through
        self.radiator_opening = (14.6, 28.7, 46.0)  # in the support: half width, bottom, top

        # ---- engine compartment: where the systems' own parts stand -------------------------------
        # Radiator: crossflow, aluminium core with plastic tanks, on the engine side of the support; its two
        # tanks' feet stand on rubber pads in cups on the support and an ear near the top of each tank is bolted
        # to the support (1985-86 mounting). The narrow inlet tank is on the truck's left and the wide outlet
        # tank on the right (maker's data for the replacement; Ford's drawing of the earlier copper radiator has
        # them the other way round).
        core_w, core_h = d("cooling.radiator.core_width"), d("cooling.radiator.core_height")
        tank_h = d("cooling.radiator.tank_height")
        self.rad_z = (self.support_z[0] + 0.4, self.support_z[0] + 0.4 + tank_h)  # tanks: bottom, top (on 0.25 in pads in the cups)
        self.rad_core_z = ((self.rad_z[0] + self.rad_z[1] - core_h) / 2.0, (self.rad_z[0] + self.rad_z[1] + core_h) / 2.0)
        self.rad_y = (self.support_y[1] + 0.1, self.support_y[1] + 2.3)  # tanks: front, rear
        self.rad_core_y = (self.rad_y[0] + 0.6, self.rad_y[0] + 0.6 + d("cooling.radiator.core_thickness"))
        self.rad_core_x = core_w / 2.0
        self.rad_tank_lh = (self.rad_core_x, self.rad_core_x + d("cooling.radiator.inlet_tank_width"))  # x: inner, outer
        self.rad_tank_rh = (-self.rad_core_x - d("cooling.radiator.outlet_tank_width"), -self.rad_core_x)
        self.rad_inlet = Vector(((self.rad_tank_lh[0] + self.rad_tank_lh[1]) / 2.0, self.rad_y[1] + 1.6, self.rad_z[1] - 1.95))  # open end of the neck, pointing rearward
        self.rad_outlet = Vector(((self.rad_tank_rh[0] + self.rad_tank_rh[1]) / 2.0, self.rad_y[1] + 1.6, self.rad_z[0] + 2.15))
        self.rad_filler = Vector((self.rad_inlet.x, (self.rad_y[0] + self.rad_y[1]) / 2.0, self.rad_z[1]))  # foot of the filler neck, on the left tank
        # Heater core tubes: two nipples through the dash panel on the right, at the heater case.
        self.heater_tubes = (Vector((-9.0, self.firewall_y, 40.6)), Vector((-11.0, self.firewall_y, 40.6)))
        # Heater hoses' lane back along the right of the engine, beside the valve cover: x, and the lower hose's
        # height at the front and rear of the head (the upper hose runs 0.95 in above it).
        self.heater_lane = (-4.05, 39.0, 36.63)
        # Coolant recovery and washer bottle: low in the left front corner, just behind the support, outboard of
        # the radiator's left tank; its bracket is screwed to the inner fender.
        self.bottle = (17.9, 23.7, -19.35, -14.75, 30.0, 40.5)  # x0, x1, y0, y1, z0, z1

        # ---- points on the other assemblies (vehicle frame) -----------------------------------
        E = self.E
        self.mount_seat = {  # underside of each engine mount's base plate, where its stud comes down
            "lh": self.eng((6.8, E.mount_y, -1.57)),
            "rh": self.eng((-6.8, E.mount_y, -1.57)),
        }
        self.pivot_lh = T.place("dana44_ttb", self.FA.pivot_lh)  # the left axle arm's eye: its bracket is part of the frame
        self.pivot_rh = T.place("dana44_ttb", self.FA.pivot_rh)

    # ---- other assemblies' points and directions, in the vehicle frame -----------------------

    def eng(self, point):
        return self.truck.place("300_i6", point)

    def eng_dir(self, vector):
        return self.truck.direction("300_i6", vector)

    def drv(self, point):
        return self.truck.place("np435_4spd", point)

    def drv_dir(self, vector):
        return self.truck.direction("np435_4spd", vector)

    def faxle(self, point):
        return self.truck.place("dana44_ttb", point)

    def raxle(self, point):
        return self.truck.place("ford_88_rear", point)

    # ---- the frame rails ---------------------------------------------------------------

    def rail(self, y):
        """Left rail at station ``y``: (outer face x, flange tips x, underside z, top z)."""
        T = self.truck
        outer = T.rail_outer(y)
        return outer, outer - T.rail_w, T.rail_bottom(y), T.rail_top(y)
