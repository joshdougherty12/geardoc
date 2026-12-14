"""351W induction, ignition, exhaust manifolds and fuel pump, drawn in the engine's frame."""

from assets.common import kit

from .induction.layout import Layout

MODULES = ["manifold", "exhaust", "distributor", "leads", "fuel", "cleaner", "hoses"]
ROOTS = ["eng.intake", "eng.exh", "eng.fuel_pump", "eng.ign", "eng.vac", "eng.air"]


def build(spec):
    return kit.run(spec, "351w_induction", ROOTS, "mustang.induction", MODULES, Layout(spec))
