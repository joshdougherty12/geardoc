"""Spec-driven scene building.

``Builder`` creates every exported node from its line in the part tree of
docs/VEHICLE_SPEC.md: the id, label, kind, material and parent all come from
the reference, so a builder module only supplies shape and position.

Positions are given **in inches in the asset's own frame** (see "Coordinates
and units" in docs/ARCHITECTURE.md); the builder converts to metres and works
out each node's transform relative to its parent.
"""

from mathutils import Matrix, Vector

from . import fasteners, materials, nodes
from .solid import Solid
from .units import INCH

Z_AXIS = Vector((0.0, 0.0, 1.0))


def _rotation(aim=None, rot=None, spin: float = 0.0) -> Matrix:
    """4x4 rotation: ``aim`` points local +Z along a direction; ``rot`` is an Euler in degrees (XYZ)."""
    import math

    matrix = Matrix.Identity(4)
    if aim is not None:
        matrix = Z_AXIS.rotation_difference(Vector(aim).normalized()).to_matrix().to_4x4()
    elif rot is not None:
        rx, ry, rz = (math.radians(v) for v in rot)
        matrix = Matrix.Rotation(rz, 4, "Z") @ Matrix.Rotation(ry, 4, "Y") @ Matrix.Rotation(rx, 4, "X")
    if spin:
        matrix = matrix @ Matrix.Rotation(math.radians(spin), 4, "Z")
    return matrix


class Builder:
    def __init__(self, spec, asset_name: str, roots):
        self.spec = spec
        self.asset = asset_name
        self.roots = list(roots)
        self.world = {}
        self.objects = {}
        self.groups_built = set()

    # ---- helpers ------------------------------------------------------------

    def _entry(self, part_id: str) -> dict:
        entry = self.spec.part(part_id)
        if entry.get("asset") != self.asset:
            raise ValueError(f"'{part_id}' belongs to asset '{entry.get('asset')}', not '{self.asset}'")
        return entry

    def _parent(self, entry: dict):
        parent_id = entry["parent"]
        # A root of this asset may sit under a part that another asset draws (the carburetor under the engine).
        if parent_id is None or entry["id"] in self.roots:
            return None, Matrix.Identity(4)
        if parent_id not in self.objects:
            parent_entry = self._entry(parent_id)
            if parent_entry.get("material") is None and not parent_entry.get("kind"):
                self.assembly(parent_id)
            else:
                raise ValueError(f"'{entry['id']}': parent part '{parent_id}' has to be built first")
        return self.objects[parent_id], self.world[parent_id]

    def _place(self, obj, node_id: str, parent_world: Matrix, world: Matrix):
        obj.matrix_basis = parent_world.inverted() @ world
        self.world[node_id] = world
        self.objects[node_id] = obj
        return obj

    @staticmethod
    def _world(at, rotation: Matrix) -> Matrix:
        return Matrix.Translation(Vector(at) * INCH) @ rotation

    # ---- nodes --------------------------------------------------------------

    def assembly(self, node_id: str, at=(0.0, 0.0, 0.0)):
        """An empty for a part-tree line without a material. Created on demand by its first child."""
        if node_id in self.objects:
            return self.objects[node_id]
        entry = self._entry(node_id)
        if entry.get("material") is not None or entry.get("kind"):
            raise ValueError(f"'{node_id}' is a part in the reference, not an assembly")
        parent, parent_world = self._parent(entry)
        obj = nodes.assembly(node_id, entry["label"], parent=parent)
        return self._place(obj, node_id, parent_world, self._world(at, Matrix.Identity(4)))

    def part(
        self,
        node_id: str,
        shape,
        origin=None,
        at=None,
        aim=None,
        rot=None,
        spin: float = 0.0,
        index: int = None,
        material=None,
        label: str = None,
        wire_colours=None,
    ):
        """Create the node for a part-tree line.

        ``shape`` is a ``Solid`` or a finished mesh datablock (to share one mesh
        between instances).

        * Solid drawn in place (asset coordinates): leave ``at`` out. ``origin``
          picks the node's own origin (default: the middle of its bounding box).
        * Shape drawn around its own origin: give ``at`` (and ``aim``/``rot``/``spin``).

        ``index`` selects the instance of a part declared with ``xN``.
        ``material`` overrides the palette key from the reference (or gives a
        list of keys for a mesh with several material slots).
        """
        entry = self._entry(node_id)
        count = entry.get("count")
        if count:
            if index is None or not 1 <= index <= count:
                raise ValueError(f"'{node_id}' is x{count} in the reference: pass index 1..{count}")
            full_id = f"{node_id}.{index}"
            text = f"{label or entry['label']} {index}"
        else:
            if index is not None:
                raise ValueError(f"'{node_id}' is a single part in the reference; no index")
            full_id = node_id
            text = label or entry["label"]
        kind = entry.get("kind") or "part"
        if entry.get("material") is None and not entry.get("kind"):
            raise ValueError(f"'{node_id}' has no material in the reference: it is an assembly")
        parent, parent_world = self._parent(entry)

        if isinstance(shape, Solid):
            if at is None:
                if origin is None:
                    (x0, x1), (y0, y1), (z0, z1) = shape.bounds()
                    origin = ((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0)
                mesh = shape.mesh(full_id.replace(".", "_"), origin=origin)
                world = self._world(origin, Matrix.Identity(4))
            else:
                mesh = shape.mesh(full_id.replace(".", "_"), origin=origin or (0.0, 0.0, 0.0))
                world = self._world(at, _rotation(aim, rot, spin))
        else:
            mesh = shape
            world = self._world(at if at is not None else (0.0, 0.0, 0.0), _rotation(aim, rot, spin))

        if len(mesh.polygons) == 0:
            raise ValueError(f"'{full_id}' has an empty mesh: a cut or fuse in its builder left nothing")

        if material is None:
            keys = [entry["material"]]
        elif isinstance(material, (list, tuple)):
            keys = list(material)
        else:
            keys = [material]
        mats = None if len(mesh.materials) > 0 else [materials.get(key) for key in keys]
        extras = {}
        if entry.get("wire"):
            # A length of a wire from the reference's wire table: its colours come from that row.
            wire = self.spec.wire(entry["wire"])
            codes = wire_colours or [wire["base"]]
            mats = [materials.wire(code) for code in codes]
            extras["wire"] = entry["wire"]
        elif wire_colours:
            raise ValueError(f"'{node_id}' names no wire in the reference, so it cannot take wire colours")
        if entry.get("threaded"):
            self.spec.threaded_part(full_id)
            extras["threaded"] = True
        obj = nodes.part(full_id, text, mesh, mats, parent=parent, kind=kind, **extras)
        return self._place(obj, full_id, parent_world, world)

    def wire(self, node_id: str, path, radius: float = 0.07):
        """A harness wire along ``path`` (asset inches), in the colours of the wire-table row its line names.

        A striped wire gets the stripe as a second, thinner bead along its top.
        """
        wire = self.spec.wire(self._entry(node_id)["wire"])
        body = Solid.pipe([tuple(p) for p in path], radius, 8)
        codes = [wire["base"]]
        if wire.get("stripe"):
            lifted = [(p[0], p[1], p[2] + radius * 0.62) for p in path]
            body.join(Solid.pipe(lifted, radius * 0.5, 6), material=1)
            codes.append(wire["stripe"])
        return self.part(node_id, body, wire_colours=codes)

    def fasteners(self, group_id: str, label: str, mesh, placements):
        """The numbered fasteners of one group.

        ``placements`` is an ordered list of ``(point, direction)``: where the
        bearing face sits and which way the fastener comes out, in asset inches.
        The list order is the position numbering that tightening sequences use.
        A placement may add a third element, a mesh, for a group that mixes
        hardware (bolts and stud nuts in one sequence).
        """
        count = self.spec.count(group_id)
        if len(placements) != count:
            raise ValueError(f"{group_id}: the reference says {count} fasteners but the builder placed {len(placements)}")
        parent_id = group_id.rsplit(".", 1)[0]
        if parent_id not in self.objects:
            raise ValueError(f"{group_id}: the part it retains, '{parent_id}', has not been built")
        parent = self.objects[parent_id]
        parent_world = self.world[parent_id]
        created = []
        for position, placement in enumerate(placements, start=1):
            point, direction = placement[0], placement[1]
            item_mesh = placement[2] if len(placement) > 2 else mesh
            full_id = f"{group_id}.{position:02d}"
            obj = nodes.part(full_id, f"{label} {position}", item_mesh, parent=parent, kind="fastener", group=group_id, seq=position)
            created.append(self._place(obj, full_id, parent_world, self._world(point, _rotation(aim=direction))))
        self.groups_built.add(group_id)
        return created

    # ---- completeness ---------------------------------------------------------

    def expected_nodes(self):
        expected = []
        for root in self.roots:
            for entry in self.spec.subtree(root):
                if entry.get("asset") != self.asset:
                    continue
                if entry.get("count"):
                    expected.extend(f"{entry['id']}.{n}" for n in range(1, entry["count"] + 1))
                else:
                    expected.append(entry["id"])
        return expected

    def check(self):
        """Fail unless every part-tree line and every counted fastener group of the asset was built."""
        problems = []
        expected = self.expected_nodes()
        missing = [node_id for node_id in expected if node_id not in self.objects]
        if missing:
            problems.append(f"{len(missing)} part-tree nodes were not built: {', '.join(missing[:40])}")
        skipped = []
        for group_id, group in self.spec.groups.items():
            owner = self.spec.parts.get(group_id.rsplit(".", 1)[0])
            if owner is None or owner.get("asset") != self.asset:
                continue
            if isinstance(group.get("qty"), int) and group_id not in self.groups_built:
                problems.append(f"fastener group '{group_id}' has a verified count of {group['qty']} but was not placed")
            elif not isinstance(group.get("qty"), int):
                skipped.append(group_id)
        if problems:
            raise RuntimeError("model is incomplete:\n  - " + "\n  - ".join(problems))
        print(f"[f150] {self.asset}: {len(expected)} part-tree nodes, {len(self.groups_built)} fastener groups placed")
        if skipped:
            print(f"[f150] {self.asset}: {len(skipped)} fastener groups not modelled (count unverified): {', '.join(sorted(skipped))}")
        return skipped
