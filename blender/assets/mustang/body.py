"""The 1969 Mustang SportsRoof's body, glass, trim and lamps: asset ``mustang_body``.

Drawn in the car's own frame by the modules in ``assets/mustang/bodywork``.
"""

from ..common import kit
from .bodywork.layout import Layout

ROOTS = ["body"]
MODULES = ["skins", "front", "glass", "rear", "structure", "trim"]


def build(spec):
    kit.run(spec, "mustang_body", ROOTS, "mustang.bodywork", MODULES, Layout(spec))
