"""What runs under and behind the 1969 Mustang's engine: asset ``mustang_chassis``.

Fuel tank and lines, dual exhaust, power brake hydraulics and parking brake, clutch pedal linkage, speed
control. Drawn by the modules in ``assets/mustang/underbody``, in the car's own frame.
"""

from ..common import kit
from .underbody.layout import Layout

MODULES = ["fuel", "exhaust", "brakes", "parking", "clutch", "cruise"]


def build(spec):
    kit.run(spec, "mustang_chassis", ["fuel", "exhaust", "brakes", "cruise", "clutch"], "mustang.underbody", MODULES, Layout(spec))
