"""Ford 8.8 in rear axle with its drum brakes and leaf springs: asset ``ford_88_rear``.

Drawn by the modules in ``assets/rear_axle``, run in dependency order (a
fastener's parent part has to exist before the fastener).
"""

from .common import kit
from .rear_axle.layout import Layout

MODULES = ["housing", "differential", "wheel_end", "brake", "suspension"]


def build(spec):
    kit.run(spec, "ford_88_rear", ["raxle"], "rear_axle", MODULES, Layout(spec))
