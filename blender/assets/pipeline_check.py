"""Phase 1 pipeline check plate. A test fixture, not a truck part.

It exercises everything later assets depend on:

* the fastener generator at every inch size from 1/4 to 3/4 (head sizes can be
  measured in the viewer against the ASME table)
* an order-independent group, an order-dependent group, and a group that is not
  vertical (so the removal axis convention is proven after the glTF axis swap)
* a part retained by a fastener group, with a gasket underneath
* a threaded part (a plug that is its own fastener)
* mesh instancing, palette materials, node extras, Draco, and the manifest
"""

import math

from f150 import fasteners, materials, meshes, nodes
from f150.units import inch

SIZES = ["1/4", "5/16", "3/8", "7/16", "1/2", "9/16", "5/8", "3/4"]

PLATE_X = 11.0
PLATE_Y = 6.0
PLATE_Z = 1.25


def build(spec):
    root = nodes.assembly("fixture", "Pipeline check fixture")

    plate_mesh = meshes.box("fixture_plate", inch(PLATE_X), inch(PLATE_Y), inch(PLATE_Z), chamfer=inch(0.04))
    plate = nodes.part("fixture.plate", "Base plate", plate_mesh, materials.get("cast_iron_machined"), parent=root)
    top = inch(PLATE_Z)

    # One bolt of every size, heads up, in a row. Each size is its own mesh.
    row = nodes.assembly("fixture.plate.size_row", "Size-reference row", parent=plate)
    count = spec.count("fixture.plate.size_bolt")
    if count != len(SIZES):
        raise ValueError("fixture spec and SIZES disagree")
    pitch = 1.25
    start_x = -pitch * (len(SIZES) - 1) / 2.0
    for index, size in enumerate(SIZES, start=1):
        mesh = fasteners.hex_bolt_mesh(size, 1.0, finish="zinc_plated")
        nodes.part(
            f"fixture.plate.size_bolt.{index:02d}",
            f"{size} in hex cap screw",
            mesh,
            parent=row,
            kind="fastener",
            location=(inch(start_x + pitch * (index - 1)), inch(1.9), top),
            group="fixture.plate.size_bolt",
            seq=index,
        )

    # A round cover on a gasket, held by six identical bolts (one shared mesh).
    centre = (inch(-2.75), inch(-0.9), top)
    gasket_t = inch(1 / 32)
    cover_t = inch(0.3)
    gasket_mesh = meshes.cylinder("fixture_cover_gasket", inch(1.9), 0.0, gasket_t, segments=48)
    cover_mesh = meshes.cylinder("fixture_cover", inch(1.9), 0.0, cover_t, segments=48, chamfer=inch(0.05))
    nodes.part(
        "fixture.cover_gasket",
        "Cover gasket",
        gasket_mesh,
        materials.get("gasket_paper"),
        parent=plate,
        kind="gasket",
        location=centre,
    )
    cover = nodes.part(
        "fixture.cover",
        "Round cover",
        cover_mesh,
        materials.get("aluminum_cast"),
        parent=plate,
        location=(centre[0], centre[1], centre[2] + gasket_t),
    )
    ring_radius = inch(1.45)
    placements = []
    for i in range(spec.count("fixture.cover.bolt")):
        angle = 2.0 * math.pi * i / 6.0
        placements.append(((ring_radius * math.cos(angle), ring_radius * math.sin(angle), cover_t), (0.0, 0.0, 0.0)))
    fasteners.place_group(
        "fixture.cover.bolt",
        "Cover bolt",
        fasteners.hex_bolt_mesh("3/8", 1.0),
        placements,
        parent=cover,
        expected_count=spec.count("fixture.cover.bolt"),
    )

    # Two bolts threaded into the front edge: removal direction is horizontal.
    front_y = -inch(PLATE_Y) / 2.0
    edge = []
    for x in (2.0, 3.5):
        edge.append(((inch(x), front_y, top / 2.0), fasteners.aim((0.0, -1.0, 0.0))))
    fasteners.place_group(
        "fixture.plate.edge_bolt",
        "Edge bolt",
        fasteners.hex_bolt_mesh("5/16", 1.0, finish="zinc_dichromate"),
        edge,
        parent=plate,
        expected_count=spec.count("fixture.plate.edge_bolt"),
    )

    # A stud with a nut, to check the nut generator and nut seating.
    stud_mesh = meshes.cylinder("fixture_stud", inch(3 / 16), 0.0, inch(1.0), segments=16, chamfer=inch(0.02))
    stud = nodes.part(
        "fixture.plate.stud",
        "3/8 in stud",
        stud_mesh,
        materials.get("steel_machined"),
        parent=plate,
        location=(inch(1.0), inch(-1.0), top),
    )
    nodes.part(
        "fixture.plate.stud_nut",
        "3/8-16 hex nut",
        fasteners.hex_nut_mesh("3/8", finish="zinc_plated"),
        parent=stud,
        location=(0.0, 0.0, inch(0.25)),
    )

    # A plug that screws in by its own thread: tagged `threaded`, listed in the spec.
    fasteners.place_threaded(
        spec,
        "fixture.plate.plug",
        "Threaded plug",
        fasteners.hex_bolt_mesh("1/2", 0.5, finish="zinc_plated"),
        parent=plate,
        location=(inch(4.2), inch(-1.0), top),
    )
    return root
