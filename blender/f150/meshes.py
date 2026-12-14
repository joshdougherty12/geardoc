"""Small bmesh primitives shared by the builders.

All primitives are built directly with bmesh (no modifiers), so objects that use
the same mesh datablock stay instanced in the exported GLB.
"""

import math

import bmesh
import bpy

SHARP_ANGLE_DEG = 30.0


def finish(mesh, sharp_angle_deg: float = SHARP_ANGLE_DEG):
    """Smooth shading with hard creases above ``sharp_angle_deg`` (crisp CAD edges)."""
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    mesh.set_sharp_from_angle(angle=math.radians(sharp_angle_deg))
    mesh.update()
    return mesh


def from_bmesh(name: str, bm, sharp_angle_deg: float = SHARP_ANGLE_DEG):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-7)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    # Booleans now and then leave two faces on the same vertices; drop them so the exporter gets a clean mesh.
    faces = len(mesh.polygons)
    if mesh.validate() and len(mesh.polygons) != faces:
        print(f"[f150] note: {name}: removed {faces - len(mesh.polygons)} duplicate faces")
    return finish(mesh, sharp_angle_deg)


def ring(bm, radius: float, z: float, segments: int, phase: float = 0.0):
    """A closed loop of vertices in the XY plane at height ``z``."""
    verts = []
    for i in range(segments):
        angle = phase + 2.0 * math.pi * i / segments
        verts.append(bm.verts.new((radius * math.cos(angle), radius * math.sin(angle), z)))
    return verts


def bridge(bm, lower, upper):
    """Quad strip between two rings with the same vertex count."""
    count = len(lower)
    for i in range(count):
        j = (i + 1) % count
        bm.faces.new((lower[i], lower[j], upper[j], upper[i]))


def cap(bm, loop, flip: bool = False):
    bm.faces.new(tuple(reversed(loop)) if flip else tuple(loop))


def revolve_profile(bm, profile, segments: int, phase: float = 0.0, cap_bottom: bool = True, cap_top: bool = True):
    """Lathe a list of ``(radius, z)`` points (bottom to top) around the Z axis.

    Leave a cap off where the end is buried inside another shell of the same mesh.
    """
    rings = [ring(bm, radius, z, segments, phase) for radius, z in profile]
    for lower, upper in zip(rings, rings[1:]):
        bridge(bm, lower, upper)
    if cap_bottom:
        cap(bm, rings[0], flip=True)
    if cap_top:
        cap(bm, rings[-1])
    return rings


def cylinder(name: str, radius: float, z0: float, z1: float, segments: int = 24, chamfer: float = 0.0):
    bm = bmesh.new()
    c = min(chamfer, radius * 0.5, (z1 - z0) * 0.5)
    if c > 0.0:
        profile = [(radius - c, z0), (radius, z0 + c), (radius, z1 - c), (radius - c, z1)]
    else:
        profile = [(radius, z0), (radius, z1)]
    revolve_profile(bm, profile, segments)
    return from_bmesh(name, bm)


def box(name: str, size_x: float, size_y: float, size_z: float, chamfer: float = 0.0, origin=(0.0, 0.0, 0.0)):
    """Box centred on ``origin`` in X/Y, sitting from ``origin.z`` up to ``origin.z + size_z``."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(size_x, size_y, size_z), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(origin[0], origin[1], origin[2] + size_z / 2.0), verts=bm.verts)
    if chamfer > 0.0:
        bmesh.ops.bevel(
            bm, geom=list(bm.edges), offset=chamfer, segments=1, profile=0.5, affect="EDGES", clamp_overlap=True
        )
    return from_bmesh(name, bm)
