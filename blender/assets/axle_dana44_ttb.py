"""Dana 44 TTB front axle: axle arms, carrier and differential, shafts, hubs, brakes, suspension and steering linkage.

The work is split over the modules of ``assets.front_axle``; ``layout`` holds
the figures they share.
"""

from .common import kit
from .front_axle.layout import Layout

MODULES = ["arms", "differential", "knuckle", "wheel_end", "brake", "suspension", "steering"]


def build(spec):
    kit.run(spec, "dana44_ttb", ["faxle"], "front_axle", MODULES, Layout(spec))
