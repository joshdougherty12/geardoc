"""Front and rear driveshafts: asset ``f150_driveshafts``, in the transmission's own frame."""

from .common import kit
from .drivetrain.layout import Layout


def build(spec):
    kit.run(spec, "f150_driveshafts", ["driveline"], "drivetrain", ["driveshafts"], Layout(spec))
