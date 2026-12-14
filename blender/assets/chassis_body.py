"""Frame, fuel system, cooling, exhaust, brake and steering hydraulics, body and wiring: asset ``chassis_body``.

Drawn by the modules in ``assets/chassis``, run in dependency order (a
fastener's parent part has to exist before the fastener). This asset is drawn
in the vehicle frame itself; see ``chassis/layout.py``.
"""

from .chassis.layout import Layout
from .common import kit

ROOTS = ["chassis", "fuel", "cooling", "exhaust", "brakes", "steering", "body", "elec"]
MODULES = ["frame", "fuel", "exhaust", "sheetmetal", "cab", "box", "cooling", "brakes", "steering", "electrical"]


def build(spec):
    kit.run(spec, "chassis_body", ROOTS, "chassis", MODULES, Layout(spec))
