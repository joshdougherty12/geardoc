"""Small things the drivetrain and axle builders share: the module runner, mirrored placement, a few stock shapes."""

import importlib
import math
import os
import time

from mathutils import Vector

from f150 import fasteners, materials
from f150.solid import Solid
from f150.tree import Builder

TAU = math.tau


def run(spec, asset, roots, package, modules, layout):
    """Build an asset from the modules of ``assets.<package>``, in order.

    ``F150_ONLY=housing,diff`` builds just those modules and skips the
    completeness check: for looking at work in progress, never for a release.
    """
    builder = Builder(spec, asset, roots)
    only = [name for name in os.environ.get("F150_ONLY", "").split(",") if name]
    for name in modules:
        if only and name not in only:
            continue
        started = time.time()
        module = importlib.import_module(f"assets.{package}.{name}")
        module.build(builder, layout)
        print(f"[f150] {package}.{name}: {time.time() - started:.1f} s")
    if only:
        print(f"[f150] partial build ({', '.join(only)}): completeness check skipped")
    else:
        builder.check()
    return builder


class Side:
    """Left or right copy of something drawn once for the left.

    Shapes are drawn in a local frame whose +X points outboard and whose origin
    sits ``x0`` out from the asset's centre line. ``solid`` moves a shape drawn
    that way into place (mirrored for the right side); ``p`` and ``d`` do the
    same for a point and a direction.
    """

    def __init__(self, name, x0=0.0, y0=0.0, z0=0.0):
        if name not in ("lh", "rh"):
            raise ValueError("side is 'lh' or 'rh'")
        self.name = name
        self.sign = 1.0 if name == "lh" else -1.0
        self.x0, self.y0, self.z0 = x0, y0, z0

    def solid(self, shape):
        if self.sign < 0.0:
            shape.mirror("x")
        return shape.move(self.sign * self.x0, self.y0, self.z0)

    def p(self, x, y=0.0, z=0.0):
        return (self.sign * (self.x0 + x), self.y0 + y, self.z0 + z)

    def d(self, x, y=0.0, z=0.0):
        return (self.sign * x, y, z)

    def id(self, template):
        """``"raxle.{}.drum"`` -> ``"raxle.lh.drum"``."""
        return template.format(self.name)


def custom_mesh(key, name, build, finish):
    """A fastener-library mesh made by ``build()`` (a Solid in the fastener frame), cached under ``key``."""
    cache = fasteners._mesh_cache
    if key not in cache:
        fasteners._store(key, name, build(), finish)
    return cache[key]


def bolt_nut_mesh(nominal, length, grip, head="hex", finish=fasteners.DEFAULT_FINISH, washer=False):
    """A through bolt with its nut already on it: one fastener that comes out as a unit.

    Bearing face of the head at z = 0; the nut's bearing face is ``grip`` down the shank.
    """
    key = ("bolt_nut", nominal, round(length, 4), round(grip, 4), head, finish, washer)

    def build():
        af, head_h = fasteners.HEX_CAP_SCREW[nominal]
        d = fasteners.nominal_inches(nominal)
        solid = fasteners._crowned_hex(af, 0.0, head_h)
        solid.join(Solid.cyl(af / 2.0 * 0.9, 0.0, 0.012, 20), fasteners._shank(d, length))
        nut_af, nut_t = fasteners.HEX_NUT[nominal]
        nut = fasteners._crowned_hex(nut_af, 0.0, nut_t).rot("x", 180).move(0.0, 0.0, -grip)
        solid.join(nut)
        if washer:
            solid.join(Solid.tube(d * 1.1, d / 2.0, -grip - 0.0, -grip + 0.0001 + 0.09, 20).move(0.0, 0.0, 0.0))
        return solid

    return custom_mesh(key, f"bolt_nut_{nominal.replace('/', '-')}x{length:g}_g{grip:g}_{finish}", build, finish)


def extension_spring(p0, p1, coil_r, wire_r=0.045, turns=None, hook=0.35, segments=10):
    """Close-wound extension spring from hook point ``p0`` to hook point ``p1`` (asset inches)."""
    a, b = Vector(p0), Vector(p1)
    length = (b - a).length
    body = max(length - 2.0 * hook, length * 0.4)
    count = turns if turns is not None else max(4, int(body / (2.6 * wire_r)))
    pitch = body / count
    start = (length - body) / 2.0
    path = [(0.0, 0.0, 0.0), (0.0, 0.0, start * 0.6), (coil_r, 0.0, start)]
    steps = count * segments
    for i in range(1, steps + 1):
        t = i / segments
        path.append((coil_r * math.cos(TAU * t), coil_r * math.sin(TAU * t), start + pitch * t))
    path += [(0.0, 0.0, start + body + (length - start - body) * 0.4), (0.0, 0.0, length)]
    return Solid.pipe(path, wire_r, 6).aim(b - a, a)


def compression_spring(p0, p1, coil_r, wire_r=0.05, turns=5, segments=10):
    """Open-wound compression spring between two points."""
    a, b = Vector(p0), Vector(p1)
    length = (b - a).length
    path = []
    steps = turns * segments
    for i in range(steps + 1):
        t = i / segments
        path.append((coil_r * math.cos(TAU * t), coil_r * math.sin(TAU * t), length * i / steps))
    return Solid.pipe(path, wire_r, 6).aim(b - a, a)


def plug_mesh_solid(thread_d, length, head_d=None, head_h=0.3, drive="square_socket", hex_af=None):
    """Pipe or straight-thread plug as a Solid in the fastener frame (bearing face z = 0, thread toward -Z).

    ``drive``: ``square_socket`` (recessed square), ``hex`` (external hex of ``hex_af``) or ``square`` (raised square head).
    """
    r = thread_d / 2.0
    thread = Solid.revolve([(r * 0.86, -length), (r * 0.92, -length + 0.05), (r, 0.0)], 20)
    if drive == "hex":
        af = hex_af if hex_af is not None else thread_d * 1.25
        return fasteners._crowned_hex(af, 0.0, head_h).join(thread)
    if drive == "square":
        side = thread_d * 0.62
        head = Solid.cyl(r * 1.02, 0.0, head_h * 0.35, 20).join(Solid.block(-side / 2.0, side / 2.0, -side / 2.0, side / 2.0, 0.0, head_h, chamfer=0.02))
        return head.join(thread)
    hd = (head_d if head_d is not None else thread_d) / 2.0
    head = Solid.cyl(hd, 0.0, head_h * 0.5, 24, chamfer=0.02)
    side = thread_d * 0.45
    head.cut(Solid.block(-side / 2.0, side / 2.0, -side / 2.0, side / 2.0, head_h * 0.5 - 0.22, head_h))
    return head.join(thread)
