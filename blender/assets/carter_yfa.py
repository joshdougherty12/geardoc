"""Carter YFA one-barrel carburetor and its mounting stack: asset ``carter_yfa_1bbl``.

Drawn in the engine's own frame, where the intake manifold holds it, so the app
can hang it on the engine model (or another carburetor in its place).
"""

from f150.tree import Builder

from .engine import carburetor
from .engine.layout import Layout


def build(spec):
    builder = Builder(spec, "carter_yfa_1bbl", ["eng.carb", "eng.carb_stack"])
    carburetor.build(builder, Layout(spec))
    builder.check()
