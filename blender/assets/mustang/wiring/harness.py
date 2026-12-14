"""The wires, each its own node in its own colours, and the tape round the bundles."""

from f150.solid import Solid

from . import forms
from .layout import GROMMETS, LOOMS

SMOOTH = 65.0  # a six-sided wire is shaded round


def build(B, L):
    H = L.harness
    ids = [entry["id"] for entry in L.spec.subtree("elec.harness") if entry.get("wire")]
    missing = sorted({i.rsplit(".", 1)[1] for i in ids} ^ set(H.runs))
    if missing:
        raise ValueError(f"wires without a route, or routes without a wire: {', '.join(missing)}")
    for part_id in ids:
        name = part_id.rsplit(".", 1)[1]
        row = L.spec.wire(B.spec.part(part_id)["wire"])
        codes = [row["base"]] + ([row["stripe"]] if row.get("stripe") else [])
        cable = H.radius(name) > 0.12
        solid = forms.tube(H.paths(name), H.radius(name), 8 if cable else 6, len(codes) > 1)
        ends = H.ends.get(name, [])
        for end in ends:
            solid.join(end.solid(), material=len(codes))
        if ends:
            codes = codes + ["GY"]
        (x0, x1), (y0, y1), (z0, z1) = solid.bounds()
        middle = ((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0)
        B.part(part_id, solid.mesh(part_id.replace(".", "_"), origin=middle, sharp_angle_deg=SMOOTH), at=middle, wire_colours=codes)

    tape = {}
    for part, trunk, a, b in LOOMS:
        tape.setdefault(part, Solid()).join(L.trunk[trunk].tape(a, b))
    for part, trunk, s in GROMMETS:
        t = L.trunk[trunk]
        r = t.radius(s)
        ring = Solid.revolve([(r - 0.02, -0.18), (r + 0.1, -0.18), (r + 0.24, -0.08), (r + 0.24, 0.08), (r + 0.1, 0.18), (r - 0.02, 0.18)], 16, closed=True)
        tape[part].join(ring.aim(t.at(s + 0.1) - t.at(s - 0.1), t.at(s)))
    for part, solid in tape.items():
        (x0, x1), (y0, y1), (z0, z1) = solid.bounds()
        middle = ((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0)
        B.part(f"elec.harness.{part}", solid.mesh(f"elec_harness_{part}", origin=middle, sharp_angle_deg=45.0), at=middle)
