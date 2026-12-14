"""The 1969 Mustang's electrics: battery, relay, regulator, fuse panel, switches, plugs and every wire.

Asset ``mustang_electrical``, drawn in the car's own frame by the modules in ``assets/mustang/wiring``.
"""

from ..common import kit
from .wiring.layout import Layout

ROOTS = ["elec"]
MODULES = ["underhood", "inside", "plugs", "harness"]


def build(spec):
    kit.run(spec, "mustang_electrical", ROOTS, "mustang.wiring", MODULES, Layout(spec))
