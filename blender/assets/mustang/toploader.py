"""Clutch, Ford Toploader four-speed, floor shifter, rear mount and driveshaft: asset ``ford_toploader_4spd``.

Drawn by the modules in ``assets/mustang/gearbox``, run in dependency order (a fastener's parent
part has to exist before the fastener). All in the gearbox's own tilted frame, the driveshaft included.
"""

from ..common import kit
from .gearbox.layout import Layout

MODULES = ["bell", "clutch", "case", "gears", "synchros", "rails", "shifter", "support", "driveline"]


def build(spec):
    kit.run(spec, "ford_toploader_4spd", ["trans", "driveline"], "mustang.gearbox", MODULES, Layout(spec))
