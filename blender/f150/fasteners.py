"""Threaded fasteners with real head dimensions.

Fastener local frame (so that every builder places fasteners the same way):

* origin: centre of the bearing face (underside of the head, or of the nut)
* +Z: out of the hole
* the shank runs along -Z

After glTF export Blender +Z becomes +Y. The web app does not animate removal:
a removed fastener or threaded part simply disappears.

Head and nut sizes follow the ASME inch series (B18.2.1 hex cap screws,
B18.2.2 hex nuts). Where the truck uses a non-standard head (flange bolts,
12-point, Torx) the builder passes the real across-flats size from
docs/VEHICLE_SPEC.md instead of relying on this table.
"""

import math

import bmesh
from mathutils import Vector

from . import materials, meshes, nodes
from .units import inch

# nominal diameter (in) -> (across flats, head height) for hex cap screws, inches
HEX_CAP_SCREW = {
    "1/4": (7 / 16, 5 / 32),
    "5/16": (1 / 2, 13 / 64),
    "3/8": (9 / 16, 15 / 64),
    "7/16": (5 / 8, 9 / 32),
    "1/2": (3 / 4, 5 / 16),
    "9/16": (13 / 16, 23 / 64),
    "5/8": (15 / 16, 25 / 64),
    "3/4": (1 + 1 / 8, 15 / 32),
}

# nominal diameter (in) -> (across flats, thickness) for finished hex nuts, inches
HEX_NUT = {
    "1/4": (7 / 16, 7 / 32),
    "5/16": (1 / 2, 17 / 64),
    "3/8": (9 / 16, 21 / 64),
    "7/16": (11 / 16, 3 / 8),
    "1/2": (3 / 4, 7 / 16),
    "9/16": (7 / 8, 31 / 64),
    "5/8": (15 / 16, 35 / 64),
    "3/4": (1 + 1 / 8, 41 / 64),
}

_mesh_cache = {}
nodes.on_reset(_mesh_cache.clear)


def aim(direction):
    """Euler rotation that points a fastener's removal axis (+Z) along ``direction``."""
    target = Vector(direction).normalized()
    return Vector((0.0, 0.0, 1.0)).rotation_difference(target).to_euler()


def nominal_inches(nominal: str) -> float:
    """'3/8' -> 0.375, '1/2' -> 0.5."""
    if "/" in nominal:
        num, den = nominal.split("/")
        return float(num) / float(den)
    return float(nominal)


def _hex_prism(bm, across_flats: float, z0: float, z1: float, top_chamfer: bool):
    """Hexagonal prism with flats parallel to X, and the usual 30 degree crown chamfer."""
    corner_radius = across_flats / math.sqrt(3.0)
    segments = 6
    phase = math.pi / 6.0
    lower = meshes.ring(bm, corner_radius, z0, segments, phase)
    if top_chamfer:
        relief = (corner_radius - across_flats / 2.0) * math.tan(math.radians(30.0))
        shoulder = meshes.ring(bm, corner_radius, z1 - relief, segments, phase)
        # The crown is the circle inscribed in the hexagon, drawn as 24 segments.
        crown = meshes.ring(bm, across_flats / 2.0 * 0.96, z1, 24, phase)
        meshes.bridge(bm, lower, shoulder)
        for i in range(segments):
            j = (i + 1) % segments
            fan = [crown[(i * 4 + k) % 24] for k in range(5)]
            bm.faces.new((shoulder[i], shoulder[j], *reversed(fan)))
        meshes.cap(bm, crown)
    else:
        upper = meshes.ring(bm, corner_radius, z1, segments, phase)
        meshes.bridge(bm, lower, upper)
        meshes.cap(bm, upper)
    return lower


DEFAULT_FINISH = "steel_black_oxide"


def hex_bolt_mesh(
    nominal: str,
    length_in: float,
    across_flats_in: float = None,
    head_height_in: float = None,
    finish: str = DEFAULT_FINISH,
):
    """Hex-head cap screw. ``length_in`` is measured under the head, as bolts are sold.

    The finish is part of the mesh's identity: same size + same finish = one shared mesh.
    """
    std_af, std_h = HEX_CAP_SCREW[nominal]
    af = across_flats_in if across_flats_in is not None else std_af
    head_h = head_height_in if head_height_in is not None else std_h
    key = ("hex_bolt", nominal, round(length_in, 4), round(af, 4), round(head_h, 4), finish)
    if key in _mesh_cache:
        return _mesh_cache[key]

    diameter = inch(nominal_inches(nominal))
    radius = diameter / 2.0
    length = inch(length_in)
    washer_face = inch(1 / 64)
    bm = bmesh.new()

    # Washer face under the head, then the hex itself.
    face_radius = inch(af) / 2.0 * 0.95
    meshes.revolve_profile(bm, [(face_radius, 0.0), (face_radius, washer_face)], 24, cap_top=False)
    bottom = _hex_prism(bm, inch(af), washer_face, inch(head_h), top_chamfer=True)
    meshes.cap(bm, bottom, flip=True)

    # Shank with a 45 degree point chamfer. Threads are not modelled as a helix;
    # a shallow root step marks the threaded length so it reads at close range.
    tip = radius * 0.15
    thread_len = min(length, max(2.0 * diameter + inch(0.25), length * 0.5))
    root = radius * 0.9
    profile = [
        (radius - tip, -length),
        (root, -length + tip),
        (root, -length + thread_len),
        (radius, -length + thread_len),
        (radius, 0.0),
    ]
    if thread_len >= length - 1e-9:
        profile = [(radius - tip, -length), (root, -length + tip), (root, 0.0)]
    meshes.revolve_profile(bm, profile, 16, cap_top=False)

    mesh = meshes.from_bmesh(f"hex_bolt_{nominal.replace('/', '-')}x{length_in:g}_af{af:.3f}_{finish}", bm)
    mesh.materials.append(materials.get(finish))
    _mesh_cache[key] = mesh
    return mesh


def hex_nut_mesh(nominal: str, across_flats_in: float = None, thickness_in: float = None, finish: str = DEFAULT_FINISH):
    """Finished hex nut, bearing face at z = 0, body extends +Z."""
    std_af, std_t = HEX_NUT[nominal]
    af = across_flats_in if across_flats_in is not None else std_af
    thickness = thickness_in if thickness_in is not None else std_t
    key = ("hex_nut", nominal, round(af, 4), round(thickness, 4), finish)
    if key in _mesh_cache:
        return _mesh_cache[key]

    bm = bmesh.new()
    bottom = _hex_prism(bm, inch(af), 0.0, inch(thickness), top_chamfer=True)
    meshes.cap(bm, bottom, flip=True)
    mesh = meshes.from_bmesh(f"hex_nut_{nominal.replace('/', '-')}_af{af:.3f}_{finish}", bm)
    mesh.materials.append(materials.get(finish))
    _mesh_cache[key] = mesh
    return mesh


def place_group(
    group_id: str,
    label: str,
    mesh,
    placements,
    parent,
    expected_count: int = None,
):
    """Create the numbered fasteners of one group.

    ``placements`` is an ordered list of ``(location, rotation_euler)``; the list
    index + 1 becomes the fastener's position number (``seq``), which is what
    tightening sequences in docs/VEHICLE_SPEC.md refer to. Node ids are
    ``<group_id>.<nn>``.
    """
    if expected_count is not None and len(placements) != expected_count:
        raise ValueError(
            f"{group_id}: spec says {expected_count} fasteners but the builder placed {len(placements)}"
        )
    created = []
    for index, (location, rotation) in enumerate(placements, start=1):
        created.append(
            nodes.part(
                f"{group_id}.{index:02d}",
                f"{label} {index}",
                mesh,
                parent=parent,
                kind="fastener",
                location=location,
                rotation=rotation,
                group=group_id,
                seq=index,
            )
        )
    return created


def place_threaded(
    spec,
    node_id: str,
    label: str,
    mesh,
    parent,
    material=None,
    kind: str = "part",
    location=(0.0, 0.0, 0.0),
    rotation=(0.0, 0.0, 0.0),
):
    """A part that is its own fastener: a plug, a switch, a spark plug, an oil filter.

    The reference must have a row for it in a ``Part ID`` table; that row is
    where the app reads its thread and torque. Same local frame as a bolt.
    """
    spec.threaded_part(node_id)
    return nodes.part(
        node_id,
        label,
        mesh,
        material,
        parent=parent,
        kind=kind,
        location=location,
        rotation=rotation,
        threaded=True,
    )


# --------------------------------------------------------------------------- more hardware
#
# The generators below are written with ``Solid`` (inches). Same local frame as
# above: the bearing face is at z = 0 and the fastener comes out along +Z.

NUMBER_SIZES = {"3": 0.099, "4": 0.112, "6": 0.138, "8": 0.164, "10": 0.190, "12": 0.216}


def diameter_inches(nominal: str) -> float:
    """'3/8' -> 0.375; '10' (a number size) -> 0.190."""
    if nominal in NUMBER_SIZES:
        return NUMBER_SIZES[nominal]
    return nominal_inches(nominal)


def _store(key, name: str, solid, finish: str):
    mesh = solid.mesh(name)
    mesh.materials.append(materials.get(finish))
    _mesh_cache[key] = mesh
    return mesh


def _crowned_hex(across_flats: float, z0: float, z1: float):
    """Hexagonal prism with the 30 degree crown chamfer, flats parallel to X."""
    from .solid import Solid, circle

    corner = across_flats / math.sqrt(3.0)
    relief = (corner - across_flats / 2.0) * math.tan(math.radians(30.0))
    prism = Solid.prism(circle(corner, 6, math.pi / 6.0), z0, z1)
    crown = Solid.revolve(
        [(corner + 0.02, z0 - 0.02), (corner + 0.02, z1 - relief - 0.0115), (across_flats / 2.0 * 0.97, z1 + 0.0005)], 24
    )
    return prism.common(crown)


def _shank(diameter: float, length: float, start: float = 0.0):
    """Shank from z = start down to z = -length, with a point chamfer and a thread-root step."""
    from .solid import Solid

    radius = diameter / 2.0
    tip = radius * 0.15
    thread_len = min(length, max(2.0 * diameter + 0.25, length * 0.5))
    root = radius * 0.9
    if thread_len >= length - 1e-6:
        profile = [(radius - tip, -length), (root, -length + tip), (root, start)]
    else:
        profile = [(radius - tip, -length), (root, -length + tip), (root, -length + thread_len), (radius, -length + thread_len), (radius, start)]
    return Solid.revolve(profile, 16)


def bolt_mesh(
    nominal: str,
    length_in: float,
    head: str = "hex",
    across_flats_in: float = None,
    head_height_in: float = None,
    washer_od_in: float = None,
    finish: str = DEFAULT_FINISH,
    top_stud=None,
):
    """Hex bolt with one of four under-head arrangements.

    ``top_stud`` = ``(nominal, length)`` adds a threaded stud standing on the head
    (a bolt that also carries a bracket).

    ``head``: ``hex`` plain; ``flange`` hex on an integral flange (Ford's "washer
    head"); ``washer`` hex with a captive flat washer (Ford's "screw and washer
    assembly"); ``lock`` hex with a split lock washer. The bearing face (z = 0)
    is the underside of the flange or washer.
    """
    from .solid import Solid

    if head == "hex" and top_stud is None:
        return hex_bolt_mesh(nominal, length_in, across_flats_in, head_height_in, finish)
    std_af, std_h = HEX_CAP_SCREW[nominal]
    af = across_flats_in if across_flats_in is not None else std_af
    head_h = head_height_in if head_height_in is not None else std_h
    diameter = nominal_inches(nominal)
    key = ("bolt", nominal, round(length_in, 4), head, round(af, 4), round(head_h, 4), washer_od_in, finish, top_stud)
    if key in _mesh_cache:
        return _mesh_cache[key]

    if head == "hex":
        t = 0.0
        under = Solid.cyl(af / 2.0 * 0.9, 0.0, 0.012, 20)
    elif head == "flange":
        od = washer_od_in if washer_od_in is not None else af * 1.42
        t = max(0.045, diameter * 0.16)
        under = Solid.revolve([(od / 2.0 - t * 0.35, 0.0), (od / 2.0, t * 0.45), (od / 2.0, t * 0.7), (af / 2.0 * 0.98, t)], 24)
    elif head == "washer":
        od = washer_od_in if washer_od_in is not None else diameter * 2.2
        t = max(0.05, diameter * 0.17)
        under = Solid.cyl(od / 2.0, 0.0, t, 24, chamfer=t * 0.2)
    elif head == "lock":
        od = washer_od_in if washer_od_in is not None else diameter * 1.75
        t = max(0.047, diameter * 0.22)
        under = Solid.tube(od / 2.0, diameter / 2.0 * 0.98, 0.0, t, 20)
        # the split in the ring
        under.cut(Solid.block(0.0, od, -0.012, 0.012, -0.01, t + 0.01).rot("x", 12))
    else:
        raise ValueError(f"unknown bolt head style '{head}'")
    solid = _crowned_hex(af, t, t + head_h)
    solid.join(under, _shank(diameter, length_in, start=t * 0.5))
    suffix = ""
    if top_stud is not None:
        solid.join(stud(top_stud[0], top_stud[1]).move(0.0, 0.0, t + head_h - 0.01))
        suffix = f"_stud{top_stud[0].replace('/', '-')}"
    name = f"bolt_{head}_{nominal.replace('/', '-')}x{length_in:g}_af{af:.3f}{suffix}_{finish}"
    return _store(key, name, solid, finish)


def nut_mesh(
    nominal: str,
    style: str = "hex",
    across_flats_in: float = None,
    thickness_in: float = None,
    washer_od_in: float = None,
    finish: str = DEFAULT_FINISH,
):
    """Hex nut: ``hex``, ``jam`` (thin), ``washer`` (on a flat washer) or ``lock`` (on a split lock washer)."""
    from .solid import Solid

    if style == "hex" and washer_od_in is None:
        return hex_nut_mesh(nominal, across_flats_in, thickness_in, finish)
    std_af, std_t = HEX_NUT[nominal]
    af = across_flats_in if across_flats_in is not None else std_af
    thickness = thickness_in if thickness_in is not None else (std_t * 0.6 if style == "jam" else std_t)
    diameter = nominal_inches(nominal)
    key = ("nut", nominal, style, round(af, 4), round(thickness, 4), washer_od_in, finish)
    if key in _mesh_cache:
        return _mesh_cache[key]
    base = 0.0
    parts = []
    if style == "washer":
        od = washer_od_in if washer_od_in is not None else diameter * 2.2
        base = max(0.05, diameter * 0.17)
        parts.append(Solid.tube(od / 2.0, diameter / 2.0, 0.0, base, 24))
    elif style == "lock":
        od = washer_od_in if washer_od_in is not None else diameter * 1.75
        base = max(0.047, diameter * 0.22)
        ring = Solid.tube(od / 2.0, diameter / 2.0 * 0.98, 0.0, base, 20)
        ring.cut(Solid.block(0.0, od, -0.012, 0.012, -0.01, base + 0.01).rot("x", 12))
        parts.append(ring)
    solid = _crowned_hex(af, base, base + thickness)
    solid.cut(Solid.cyl(diameter / 2.0 * 0.9, base - 0.05, base + thickness + 0.05, 16))
    solid.join(*parts)
    name = f"nut_{style}_{nominal.replace('/', '-')}_af{af:.3f}_{finish}"
    return _store(key, name, solid, finish)


def machine_screw_mesh(nominal: str, length_in: float, head: str = "fillister", finish: str = "zinc_plated"):
    """Slotted machine screw in a number size ('8', '10', ...) or a fraction.

    ``head``: ``fillister`` (tall cylinder, slightly domed), ``pan`` or ``round``.
    """
    from .solid import Solid

    key = ("machine_screw", nominal, round(length_in, 4), head, finish)
    if key in _mesh_cache:
        return _mesh_cache[key]
    d = diameter_inches(nominal)
    if head == "fillister":
        hd, hh = d * 1.64, d * 0.66
        body = Solid.revolve([(hd / 2.0, 0.0), (hd / 2.0, hh * 0.8), (hd / 2.0 * 0.82, hh), (0.0, hh * 1.06)], 20)
    elif head == "pan":
        hd, hh = d * 1.9, d * 0.58
        body = Solid.revolve([(hd / 2.0, 0.0), (hd / 2.0, hh * 0.55), (hd / 2.0 * 0.8, hh * 0.92), (0.0, hh)], 20)
    elif head == "round":
        hd, hh = d * 1.85, d * 0.72
        profile = [(hd / 2.0 * math.cos(math.radians(a)), hh * math.sin(math.radians(a))) for a in (0, 25, 50, 72)] + [(0.0, hh)]
        body = Solid.revolve(profile, 20)
    else:
        raise ValueError(f"unknown machine screw head '{head}'")
    slot_w = max(0.03, d * 0.2)
    body.cut(Solid.block(-hd, hd, -slot_w / 2.0, slot_w / 2.0, hh * 0.55, hh * 1.5))
    body.join(_shank(d, length_in))
    return _store(key, f"screw_{head}_{nominal.replace('/', '-')}x{length_in:g}_{finish}", body, finish)


def wing_nut_mesh(nominal: str = "1/4", finish: str = "zinc_plated"):
    """Wing nut: a tapered boss with two ears."""
    from .solid import Solid

    key = ("wing_nut", nominal, finish)
    if key in _mesh_cache:
        return _mesh_cache[key]
    d = nominal_inches(nominal)
    boss = Solid.cyl(d * 1.05, 0.0, d * 1.5, 20, top_radius=d * 0.8)
    boss.cut(Solid.cyl(d / 2.0 * 0.9, -0.05, d * 2.0, 12))
    for side in (1.0, -1.0):
        ear = Solid.prism(
            [(d * 0.7, d * 0.25), (d * 2.3, d * 1.3), (d * 2.45, d * 2.3), (d * 1.9, d * 2.55), (d * 0.75, d * 1.45)], -d * 0.16, d * 0.16
        )
        ear.rot("x", 90)
        if side < 0:
            ear.rot("z", 180)
        boss.join(ear)
    return _store(key, f"wing_nut_{nominal.replace('/', '-')}_{finish}", boss, finish)


def stud(nominal: str, length_in: float):
    """A plain stud as a ``Solid`` (inches), standing on z = 0. Studs belong to the part they are fitted in."""
    from .solid import Solid

    d = diameter_inches(nominal)
    r = d / 2.0
    return Solid.revolve([(r * 0.9, 0.0), (r * 0.9, length_in - r * 0.15), (r * 0.75, length_in)], 12)
