"""The 1969 Mustang's interior: asset ``mustang_interior``.

Drawn in the car's own frame by the modules in ``assets/mustang/cabin``.
"""

from ..common import kit
from .cabin.layout import Layout

ROOTS = ["cabin"]
MODULES = ["dash", "gauges", "column", "pedals", "seats", "console", "trim"]


def build(spec):
    kit.run(spec, "mustang_interior", ROOTS, "mustang.cabin", MODULES, Layout(spec))
