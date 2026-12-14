"""Autolite 4300 four-barrel carburetor, drawn where the intake manifold holds it."""

from assets.common import kit

from .carburetor.layout import Layout

MODULES = ["castings", "inside", "air", "linkage"]


def build(spec):
    return kit.run(spec, "autolite_4300_4v", ["eng.carb"], "mustang.carburetor", MODULES, Layout(spec))
