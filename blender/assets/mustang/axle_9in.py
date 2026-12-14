"""Ford 9-inch rear axle with its drum brakes, leaf springs, staggered shocks and wheels: asset ``ford_9in_rear``.

Drawn by the modules in ``assets/mustang/rear_axle``, run in dependency order (a fastener's parent
part has to exist before the fastener). The wheel and tire are in ``assets/mustang/wheel.py``, which
the front end uses too.
"""

from ..common import kit
from .rear_axle.layout import Layout

MODULES = ["housing", "carrier", "differential", "pinion", "wheel_end", "brake", "suspension"]


def build(spec):
    kit.run(spec, "ford_9in_rear", ["raxle"], "mustang.rear_axle", MODULES, Layout(spec))
