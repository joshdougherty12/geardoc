"""1969 Mustang front end: control arms, springs and shocks, disc brakes, hubs and wheels, steering gear, linkage and power assist.

Drawn by the modules in ``assets/mustang/frontend``; ``layout`` holds the figures they share. The
wheel and tire come from ``assets/mustang/wheel.py``, the same as the rear axle's.
"""

from ..common import kit
from .frontend.layout import Layout

MODULES = ["arms", "springs", "knuckle", "brake", "gear", "linkage", "assist", "hoses"]


def build(spec):
    kit.run(spec, "mustang_front_end", ["faxle", "steering"], "mustang.frontend", MODULES, Layout(spec))
