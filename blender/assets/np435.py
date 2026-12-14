"""Clutch, New Process 435 four-speed and the rear support under it: asset ``np435_4spd``.

Drawn around the crankshaft axis where it crosses the clutch housing's engine face.
"""

from .common import kit
from .drivetrain.layout import Layout

MODULES = ["clutch", "np435_case", "np435_gears", "np435_cover", "support"]


def build(spec):
    kit.run(spec, "np435_4spd", ["trans"], "drivetrain", MODULES, Layout(spec))
