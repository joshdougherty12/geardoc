"""Putting a Sheet in the model, and the small shapes several modules use."""

import numpy as np

from f150.solid import Solid

from .surface import GAP, Sheet, densify, spline, unit


def put(builder, node_id, sheet, origin=None, material=None):
    """Make a part-tree node of a ``Sheet`` drawn in the car's frame."""
    if isinstance(sheet, Solid):
        return builder.part(node_id, sheet, origin=origin, material=material)
    if origin is None:
        lo, hi = sheet.bounds()
        origin = tuple((lo + hi) / 2.0)
    if GAP in sheet.m:
        # the faces that line a panel gap are drawn dark, as the gap reads on the car
        keys = list(material) if isinstance(material, (list, tuple)) else [material or builder._entry(node_id)["material"]]
        sheet = sheet.copy()
        sheet.m = [len(keys) if m == GAP else m for m in sheet.m]
        material = keys + ["paint_matte_black"]
    mesh = sheet.mesh(node_id.replace(".", "_"), origin)
    return builder.part(node_id, mesh, at=origin, material=material)


def both(sheet):
    """A left half and its mirror image."""
    return sheet.copy().join(sheet.mirrored())


def sided(sheet, side):
    return sheet if side == "lh" else sheet.mirrored()


SIDES = ("lh", "rh")


def sign(side):
    return 1.0 if side == "lh" else -1.0


def ruled(a, b, rows=2, bow=0.0):
    """Rows of points from line ``a`` to line ``b`` (same count), bulged ``bow`` along the patch's normal halfway."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    t = np.linspace(0.0, 1.0, rows)[:, None, None]
    p = a[None] * (1 - t) + b[None] * t
    if bow:
        along = np.gradient(a, axis=0)
        n = unit(np.cross(b - a, along))
        p = p + (4.0 * t * (1 - t) * bow) * n[None]
    return p


def tube(path, radius, sides=10, mat=0, cap=True):
    """A round bar along a smooth path, as a Sheet."""
    s = Sheet()
    s.solid(Solid.pipe([tuple(p) for p in path], radius, sides, cap=cap), mat)
    return s


def strip(path, profile, up=(0.0, 0.0, 1.0), mat=0, closed=False, frame=None):
    """A moulding: a closed ``profile`` of (across, up) swept along ``path``.

    ``frame`` gives, per path point, the ``up`` direction; "across" is square to it and to the path.
    """
    p = np.asarray(path, float)
    if closed:
        tan = np.roll(p, -1, axis=0) - np.roll(p, 1, axis=0)
    else:
        tan = np.gradient(p, axis=0)
    tan = unit(tan)
    ups = np.broadcast_to(np.asarray(up, float), p.shape) if frame is None else np.asarray(frame, float)
    ups = unit(ups - tan * np.sum(ups * tan, axis=1, keepdims=True))
    across = np.cross(tan, ups)
    rings = [[tuple(p[i] + across[i] * a + ups[i] * h) for a, h in profile] for i in range(len(p))]
    return Solid.loft(rings, closed=closed)


def frame(at, out, along):
    """A 4 x 4 matrix: local +Z along ``out``, local +X along ``along`` (as nearly as it can be), origin ``at``."""
    from mathutils import Matrix, Vector

    z = Vector(out).normalized()
    x = Vector(along)
    x = (x - z * x.dot(z)).normalized()
    y = z.cross(x)
    m = Matrix((x, y, z)).transposed().to_4x4()
    m.translation = Vector(at)
    return m


def stuck(solid, at, out, along):
    """A shape drawn on the XY plane (standing up in +Z), put on a surface."""
    return solid.transform(frame(at, out, along))
