"""Constructive solid modelling for the builders.

A ``Solid`` wraps a bmesh and is authored **in inches** (every source dimension
for this truck is in inches). ``Solid.mesh()`` converts to metres and returns a
finished mesh datablock: smooth shading with hard creases, no modifiers, so
objects that share the datablock stay instanced in the exported GLB.

Shapes are made from primitives (boxes, cylinders, lathed and extruded
profiles, lofts, pipes) and combined with real booleans, so a bore is a hole
and a flange has its bolt holes. Booleans run through Blender's exact solver on
temporary objects that are deleted again before anything is exported.

Most methods change the solid in place and return it, so calls chain::

    head = Solid.block(-4, 4, -29, 0, 0, 3.5).cut(Solid.cyl(0.25, -1, 5).move(2, -3, 0))
"""

import math

import bmesh
import bpy
from mathutils import Matrix, Vector

from . import meshes
from .units import INCH

TAU = math.tau
_tmp_counter = 0


# --------------------------------------------------------------------------- 2D profiles


def circle(radius: float, segments: int = 32, phase: float = 0.0, centre=(0.0, 0.0)):
    """Counter-clockwise circle as a list of (x, y)."""
    cx, cy = centre
    return [
        (cx + radius * math.cos(phase + TAU * i / segments), cy + radius * math.sin(phase + TAU * i / segments))
        for i in range(segments)
    ]


def arc(radius: float, start_deg: float, end_deg: float, steps: int, centre=(0.0, 0.0)):
    """Points on an arc, both ends included, angles in degrees (counter-clockwise if end > start)."""
    cx, cy = centre
    points = []
    for i in range(steps + 1):
        angle = math.radians(start_deg + (end_deg - start_deg) * i / steps)
        points.append((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
    return points


def rect(width: float, height: float, centre=(0.0, 0.0)):
    cx, cy = centre
    w, h = width / 2.0, height / 2.0
    return [(cx - w, cy - h), (cx + w, cy - h), (cx + w, cy + h), (cx - w, cy + h)]


def rrect(width: float, height: float, radius: float, steps: int = 4, centre=(0.0, 0.0)):
    """Rounded rectangle, counter-clockwise, always ``4 * (steps + 1)`` points."""
    cx, cy = centre
    r = max(min(radius, width / 2.0 - 1e-6, height / 2.0 - 1e-6), 1e-6)
    w, h = width / 2.0 - r, height / 2.0 - r
    points = []
    for (sx, sy, a0) in ((1, -1, -90.0), (1, 1, 0.0), (-1, 1, 90.0), (-1, -1, 180.0)):
        points.extend(arc(r, a0, a0 + 90.0, steps, (cx + sx * w, cy + sy * h)))
    return points


def obround(length: float, radius: float, steps: int = 8, centre=(0.0, 0.0), angle_deg: float = 0.0):
    """Slot shape: two half circles of ``radius`` whose centres are ``length`` apart along X."""
    half = length / 2.0
    points = arc(radius, -90.0, 90.0, steps, (half, 0.0)) + arc(radius, 90.0, 270.0, steps, (-half, 0.0))
    return rotate2d(points, angle_deg, centre)


def rotate2d(points, angle_deg: float, offset=(0.0, 0.0)):
    c, s = math.cos(math.radians(angle_deg)), math.sin(math.radians(angle_deg))
    ox, oy = offset
    return [(ox + x * c - y * s, oy + x * s + y * c) for x, y in points]


def hull2d(points):
    """Convex hull (counter-clockwise) of 2D points: Andrew's monotone chain."""
    pts = sorted(set((round(x, 9), round(y, 9)) for x, y in points))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def lugs(centres, radius: float, steps: int = 12):
    """Outline that wraps circles of ``radius`` at each centre: a flange with ears.

    ``centres`` may carry a per-point radius as a third element.
    """
    cloud = []
    for item in centres:
        r = item[2] if len(item) > 2 else radius
        cloud.extend(circle(r, steps * 4, centre=(item[0], item[1])))
    return hull2d(cloud)


def fillet_polygon(points, radius, steps: int = 4):
    """Round the corners of a closed polygon with ``radius`` (clamped per corner).

    ``radius`` may be one number or a list with one radius per corner; 0 leaves
    that corner sharp.
    """
    out = []
    count = len(points)
    radii = list(radius) if isinstance(radius, (list, tuple)) else [radius] * count
    for i in range(count):
        prev = Vector(points[i - 1])
        cur = Vector(points[i])
        nxt = Vector(points[(i + 1) % count])
        radius = radii[i]
        if radius <= 0.0:
            out.append(tuple(cur))
            continue
        a = (prev - cur)
        b = (nxt - cur)
        la, lb = a.length, b.length
        if la < 1e-9 or lb < 1e-9:
            out.append(tuple(cur))
            continue
        a.normalize()
        b.normalize()
        cos_t = max(-1.0, min(1.0, a.dot(b)))
        theta = math.acos(cos_t)
        if theta < 1e-3 or abs(theta - math.pi) < 1e-3:
            out.append(tuple(cur))
            continue
        tan_half = math.tan(theta / 2.0)
        r = min(radius, 0.45 * la * tan_half, 0.45 * lb * tan_half)
        dist = r / tan_half
        start = cur + a * dist
        end = cur + b * dist
        bis = (a + b).normalized()
        centre = cur + bis * (r / math.sin(theta / 2.0))
        v0 = start - centre
        v1 = end - centre
        a0 = math.atan2(v0.y, v0.x)
        a1 = math.atan2(v1.y, v1.x)
        delta = a1 - a0
        while delta > math.pi:
            delta -= TAU
        while delta < -math.pi:
            delta += TAU
        for k in range(steps + 1):
            ang = a0 + delta * k / steps
            out.append((centre.x + r * math.cos(ang), centre.y + r * math.sin(ang)))
    return out


# --------------------------------------------------------------------------- 3D paths


def fillet_path(points, radius: float, steps: int = 6):
    """Polyline in 3D with every interior corner replaced by an arc of ``radius``."""
    pts = [Vector(p) for p in points]
    if len(pts) < 3:
        return pts
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        prev, cur, nxt = pts[i - 1], pts[i], pts[i + 1]
        a = prev - cur
        b = nxt - cur
        la, lb = a.length, b.length
        if la < 1e-9 or lb < 1e-9:
            continue
        a.normalize()
        b.normalize()
        cos_t = max(-1.0, min(1.0, a.dot(b)))
        theta = math.acos(cos_t)
        if theta > math.pi - 1e-3 or theta < 1e-3:
            out.append(cur)
            continue
        tan_half = math.tan(theta / 2.0)
        r = min(radius, 0.48 * la * tan_half, 0.48 * lb * tan_half)
        dist = r / tan_half
        start = cur + a * dist
        end = cur + b * dist
        centre = cur + (a + b).normalized() * (r / math.sin(theta / 2.0))
        v0 = start - centre
        v1 = end - centre
        axis = v0.cross(v1)
        if axis.length < 1e-12:
            out.append(cur)
            continue
        axis.normalize()
        sweep = v0.angle(v1)
        for k in range(steps + 1):
            out.append(centre + Matrix.Rotation(sweep * k / steps, 3, axis) @ v0)
    out.append(pts[-1])
    return out


def _frames(path):
    """Parallel-transport frames (tangent, normal, binormal) along a polyline."""
    pts = [Vector(p) for p in path]
    count = len(pts)
    tangents = []
    for i in range(count):
        if i == 0:
            t = pts[1] - pts[0]
        elif i == count - 1:
            t = pts[-1] - pts[-2]
        else:
            t = (pts[i + 1] - pts[i]).normalized() + (pts[i] - pts[i - 1]).normalized()
        tangents.append(t.normalized())
    seed = Vector((0.0, 0.0, 1.0))
    if abs(tangents[0].dot(seed)) > 0.9:
        seed = Vector((1.0, 0.0, 0.0))
    normal = (seed - tangents[0] * seed.dot(tangents[0])).normalized()
    frames = []
    for i in range(count):
        if i > 0:
            axis = tangents[i - 1].cross(tangents[i])
            if axis.length > 1e-9:
                angle = tangents[i - 1].angle(tangents[i])
                normal = Matrix.Rotation(angle, 3, axis.normalized()) @ normal
            normal = (normal - tangents[i] * normal.dot(tangents[i])).normalized()
        frames.append((pts[i], tangents[i], normal, tangents[i].cross(normal)))
    return frames


# --------------------------------------------------------------------------- the solid


class Solid:
    """A closed mesh under construction, in inches."""

    __slots__ = ("bm",)

    def __init__(self, bm=None):
        self.bm = bm if bm is not None else bmesh.new()

    # ---- primitives -------------------------------------------------------

    @classmethod
    def block(cls, x0, x1, y0, y1, z0, z1, chamfer: float = 0.0):
        """Axis-aligned box from its extents."""
        solid = cls()
        bm = solid.bm
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0)), verts=bm.verts)
        bmesh.ops.translate(bm, vec=((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0), verts=bm.verts)
        if chamfer > 0.0:
            bmesh.ops.bevel(bm, geom=list(bm.edges), offset=chamfer, segments=1, profile=0.5, affect="EDGES", clamp_overlap=True)
        return solid

    @classmethod
    def box(cls, sx, sy, sz, chamfer: float = 0.0):
        """Box centred in X and Y, standing on z = 0."""
        return cls.block(-sx / 2.0, sx / 2.0, -sy / 2.0, sy / 2.0, 0.0, sz, chamfer)

    @classmethod
    def revolve(cls, profile, segments: int = 32, closed: bool = False, phase: float = 0.0):
        """Lathe ``(radius, z)`` points around Z.

        An open profile is capped at any end whose radius is above zero; a point
        with radius 0 becomes a pole. ``closed=True`` joins the last point back
        to the first (a ring-shaped section such as a hollow cylinder).
        """
        solid = cls()
        bm = solid.bm
        rings = []
        for radius, z in profile:
            if radius <= 1e-9:
                rings.append([bm.verts.new((0.0, 0.0, z))])
            else:
                rings.append(meshes.ring(bm, radius, z, segments, phase))
        pairs = list(zip(rings, rings[1:]))
        if closed:
            pairs.append((rings[-1], rings[0]))
        for lower, upper in pairs:
            if len(lower) == 1 and len(upper) == 1:
                continue
            if len(lower) == 1:
                for i in range(segments):
                    bm.faces.new((lower[0], upper[(i + 1) % segments], upper[i]))
            elif len(upper) == 1:
                for i in range(segments):
                    bm.faces.new((lower[i], lower[(i + 1) % segments], upper[0]))
            else:
                meshes.bridge(bm, lower, upper)
        if not closed:
            if len(rings[0]) > 1:
                meshes.cap(bm, rings[0], flip=True)
            if len(rings[-1]) > 1:
                meshes.cap(bm, rings[-1])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return solid

    @classmethod
    def cyl(cls, radius, z0, z1, segments: int = 32, chamfer: float = 0.0, top_radius=None, phase: float = 0.0):
        """Cylinder (or cone with ``top_radius``) along Z."""
        r1 = radius if top_radius is None else top_radius
        c = min(chamfer, radius * 0.5, r1 * 0.5, abs(z1 - z0) * 0.5)
        if c > 0.0:
            profile = [(radius - c, z0), (radius, z0 + c), (r1, z1 - c), (r1 - c, z1)]
        else:
            profile = [(radius, z0), (r1, z1)]
        return cls.revolve(profile, segments, phase=phase)

    @classmethod
    def tube(cls, outer, inner, z0, z1, segments: int = 32, chamfer: float = 0.0):
        """Hollow cylinder along Z."""
        c = min(chamfer, (outer - inner) * 0.4, abs(z1 - z0) * 0.4)
        if c > 0.0:
            profile = [(inner, z0), (outer - c, z0), (outer, z0 + c), (outer, z1 - c), (outer - c, z1), (inner, z1)]
        else:
            profile = [(inner, z0), (outer, z0), (outer, z1), (inner, z1)]
        return cls.revolve(profile, segments, closed=True)

    @classmethod
    def sphere(cls, radius, segments: int = 24, rings: int = 12):
        profile = [(radius * math.sin(math.pi * i / rings), -radius * math.cos(math.pi * i / rings)) for i in range(rings + 1)]
        profile[0] = (0.0, -radius)
        profile[-1] = (0.0, radius)
        return cls.revolve(profile, segments)

    @classmethod
    def prism(cls, outline, z0, z1):
        """Extrude a closed 2D outline (list of (x, y)) from z0 to z1."""
        solid = cls()
        bm = solid.bm
        lower = [bm.verts.new((x, y, z0)) for x, y in outline]
        upper = [bm.verts.new((x, y, z1)) for x, y in outline]
        meshes.bridge(bm, lower, upper)
        bm.faces.new(tuple(reversed(lower)))
        bm.faces.new(tuple(upper))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return solid

    @classmethod
    def loft(cls, rings, cap_start: bool = True, cap_end: bool = True, closed: bool = False):
        """Skin a list of rings; each ring is a list of 3D points with the same count."""
        solid = cls()
        bm = solid.bm
        loops = [[bm.verts.new(tuple(p)) for p in ring] for ring in rings]
        for lower, upper in zip(loops, loops[1:]):
            meshes.bridge(bm, lower, upper)
        if closed:
            meshes.bridge(bm, loops[-1], loops[0])
        else:
            if cap_start:
                bm.faces.new(tuple(reversed(loops[0])))
            if cap_end:
                bm.faces.new(tuple(loops[-1]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return solid

    @classmethod
    def stack(cls, sections):
        """Loft 2D outlines placed at heights: ``[(z, outline), ...]`` with equal point counts."""
        return cls.loft([[(x, y, z) for x, y in outline] for z, outline in sections])

    @classmethod
    def rbox(cls, sx, sy, sz, rv, rt: float = 0.0, rb: float = 0.0, steps: int = 4, taper: float = 0.0):
        """Box with rounded vertical edges (``rv``), and rounded top (``rt``) and bottom (``rb``) edges.

        Centred in X and Y, standing on z = 0. ``taper`` narrows the top by that
        much per side (draft on a stamping or casting).
        """
        levels = []
        if rb > 0.0:
            for k in range(steps + 1):
                a = math.radians(90.0 * k / steps)
                levels.append((rb - rb * math.sin(a), rb * (1.0 - math.cos(a))))
        else:
            levels.append((0.0, 0.0))
        if rt > 0.0:
            for k in range(steps + 1):
                a = math.radians(90.0 * k / steps)
                levels.append((sz - rt + rt * math.sin(a), rt * (1.0 - math.cos(a))))
        else:
            levels.append((sz, 0.0))
        sections = []
        for z, inset in levels:
            shrink = inset + taper * (z / sz if sz else 0.0)
            sections.append((z, rrect(sx - 2.0 * shrink, sy - 2.0 * shrink, max(rv - shrink, 1e-4), steps)))
        return cls.stack(sections)

    @classmethod
    def pipe(cls, path, radius, segments: int = 12, cap: bool = True, radii=None):
        """Round bar or hose along a 3D polyline. ``radii`` gives one radius per path point."""
        rings = []
        for index, (origin, _tangent, normal, binormal) in enumerate(_frames(path)):
            r = radii[index] if radii is not None else radius
            rings.append(
                [origin + normal * (r * math.cos(TAU * k / segments)) + binormal * (r * math.sin(TAU * k / segments)) for k in range(segments)]
            )
        return cls.loft(rings, cap_start=cap, cap_end=cap)

    @classmethod
    def sweep(cls, outline, path, cap: bool = True, scales=None):
        """Sweep a 2D outline along a 3D polyline (outline x -> frame normal, y -> binormal)."""
        rings = []
        for index, (origin, _tangent, normal, binormal) in enumerate(_frames(path)):
            s = scales[index] if scales is not None else 1.0
            rings.append([origin + normal * (x * s) + binormal * (y * s) for x, y in outline])
        return cls.loft(rings, cap_start=cap, cap_end=cap)

    @classmethod
    def torus(cls, major, minor, segments: int = 32, minor_segments: int = 12):
        profile = [(major + minor * math.cos(TAU * k / minor_segments), minor * math.sin(TAU * k / minor_segments)) for k in range(minor_segments)]
        return cls.revolve(profile, segments, closed=True)

    @classmethod
    def helix(cls, radius, wire_radius, pitch, turns, segments_per_turn: int = 16, wire_segments: int = 8, flat_ends: bool = True):
        """Coil spring along Z starting at z = wire_radius. Closed end coils when ``flat_ends``."""
        steps = int(turns * segments_per_turn)
        path = []
        z = wire_radius
        for i in range(steps + 1):
            t = i / segments_per_turn
            angle = TAU * t
            if flat_ends:
                edge = min(t, turns - t)
                lead = pitch * min(1.0, max(edge, 0.0) / 0.75) if turns > 1.5 else pitch
                lead = max(lead, 2.0 * wire_radius)
            else:
                lead = pitch
            if i > 0:
                z += lead / segments_per_turn
            path.append((radius * math.cos(angle), radius * math.sin(angle), z))
        return cls.pipe(path, wire_radius, wire_segments)

    # ---- transforms -------------------------------------------------------

    def transform(self, matrix):
        bmesh.ops.transform(self.bm, matrix=matrix, verts=self.bm.verts)
        if matrix.determinant() < 0.0:
            bmesh.ops.reverse_faces(self.bm, faces=self.bm.faces)
        return self

    def move(self, x=0.0, y=0.0, z=0.0):
        bmesh.ops.translate(self.bm, vec=(x, y, z), verts=self.bm.verts)
        return self

    def rot(self, axis: str, degrees: float, about=(0.0, 0.0, 0.0)):
        pivot = Matrix.Translation(Vector(about))
        return self.transform(pivot @ Matrix.Rotation(math.radians(degrees), 4, axis.upper()) @ pivot.inverted())

    def aim(self, direction, at=(0.0, 0.0, 0.0)):
        """Rotate so that the solid's +Z points along ``direction``, then move it to ``at``."""
        quat = Vector((0.0, 0.0, 1.0)).rotation_difference(Vector(direction).normalized())
        return self.transform(Matrix.Translation(Vector(at)) @ quat.to_matrix().to_4x4())

    def scale(self, x=1.0, y=1.0, z=1.0):
        return self.transform(Matrix.Diagonal((x, y, z, 1.0)))

    def mirror(self, axis: str = "x"):
        factors = {"x": (-1.0, 1.0, 1.0), "y": (1.0, -1.0, 1.0), "z": (1.0, 1.0, -1.0)}[axis.lower()]
        return self.scale(*factors)

    def copy(self):
        return Solid(self.bm.copy())

    # ---- combination ------------------------------------------------------

    def join(self, *others, material: int = None):
        """Add other solids' geometry as-is (no boolean). ``material`` sets their slot index."""
        for other in others:
            if other is None:
                continue
            temp = bpy.data.meshes.new("_join")
            other.bm.to_mesh(temp)
            before = len(self.bm.faces)
            self.bm.from_mesh(temp)
            bpy.data.meshes.remove(temp)
            if material is not None:
                self.bm.faces.ensure_lookup_table()
                for face in self.bm.faces[before:]:
                    face.material_index = material
        return self

    def set_material(self, index: int):
        for face in self.bm.faces:
            face.material_index = index
        return self

    def _boolean(self, others, operation: str):
        others = [o for o in others if o is not None and len(o.bm.faces) > 0]
        if not others:
            return self
        global _tmp_counter
        _tmp_counter += 1
        tool = others[0].copy() if len(others) > 1 else others[0]
        if len(others) > 1:
            tool.join(*others[1:])
        for bm in (self.bm, tool.bm):
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        mesh_a = bpy.data.meshes.new(f"_csg_a{_tmp_counter}")
        mesh_b = bpy.data.meshes.new(f"_csg_b{_tmp_counter}")
        self.bm.to_mesh(mesh_a)
        tool.bm.to_mesh(mesh_b)
        obj_a = bpy.data.objects.new(f"_csg_a{_tmp_counter}", mesh_a)
        obj_b = bpy.data.objects.new(f"_csg_b{_tmp_counter}", mesh_b)
        collection = bpy.context.scene.collection
        collection.objects.link(obj_a)
        collection.objects.link(obj_b)
        try:
            modifier = obj_a.modifiers.new("csg", "BOOLEAN")
            modifier.operation = operation
            modifier.solver = "EXACT"
            modifier.object = obj_b
            modifier.use_self = len(others) > 1
            depsgraph = bpy.context.evaluated_depsgraph_get()
            depsgraph.update()
            evaluated = obj_a.evaluated_get(depsgraph)
            result = bmesh.new()
            result.from_mesh(evaluated.to_mesh())
            evaluated.to_mesh_clear()
        finally:
            bpy.data.objects.remove(obj_a)
            bpy.data.objects.remove(obj_b)
            bpy.data.meshes.remove(mesh_a)
            bpy.data.meshes.remove(mesh_b)
        self.bm.free()
        self.bm = result
        return self

    def cut(self, *others):
        """Boolean difference: remove the other solids from this one."""
        return self._boolean(others, "DIFFERENCE")

    def fuse(self, *others):
        """Boolean union."""
        return self._boolean(others, "UNION")

    def common(self, *others):
        """Boolean intersection."""
        return self._boolean(others, "INTERSECT")

    # ---- detail -----------------------------------------------------------

    def bevel(self, width: float, min_angle_deg: float = 40.0, segments: int = 1, max_angle_deg: float = 181.0):
        """Chamfer (or round, with ``segments`` > 1) every edge whose faces meet sharper than ``min_angle_deg``."""
        bm = self.bm
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        lo, hi = math.radians(min_angle_deg), math.radians(max_angle_deg)
        edges = [e for e in bm.edges if len(e.link_faces) == 2 and lo <= e.calc_face_angle(0.0) <= hi]
        if edges:
            bmesh.ops.bevel(bm, geom=edges, offset=width, segments=segments, profile=0.5, affect="EDGES", clamp_overlap=True)
        return self

    def drill(self, points, diameter, depth=None, axis=(0.0, 0.0, 1.0), segments: int = 16, through: float = 50.0):
        """Round holes at ``points``, drilled against ``axis`` (the holes open towards +axis).

        ``depth`` None drills right through (``through`` inches each way).
        """
        cutters = []
        for point in points:
            if depth is None:
                cutter = Solid.cyl(diameter / 2.0, -through, through, segments)
            else:
                cutter = Solid.cyl(diameter / 2.0, -depth, 0.05, segments)
            cutters.append(cutter.aim(axis, point))
        return self.cut(*cutters)

    # ---- measurement ------------------------------------------------------

    def bounds(self):
        xs = [v.co.x for v in self.bm.verts]
        ys = [v.co.y for v in self.bm.verts]
        zs = [v.co.z for v in self.bm.verts]
        return (min(xs), max(xs)), (min(ys), max(ys)), (min(zs), max(zs))

    def triangles(self) -> int:
        return sum(len(face.verts) - 2 for face in self.bm.faces)

    # ---- output -----------------------------------------------------------

    def mesh(self, name: str, origin=(0.0, 0.0, 0.0), sharp_angle_deg: float = meshes.SHARP_ANGLE_DEG):
        """Finished mesh datablock in metres. ``origin`` (inches) becomes the mesh's local origin."""
        bm = self.bm.copy()
        ox, oy, oz = origin
        if ox or oy or oz:
            bmesh.ops.translate(bm, vec=(-ox, -oy, -oz), verts=bm.verts)
        bmesh.ops.scale(bm, vec=(INCH, INCH, INCH), verts=bm.verts)
        return meshes.from_bmesh(name, bm, sharp_angle_deg)
