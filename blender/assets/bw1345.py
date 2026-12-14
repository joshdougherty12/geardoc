"""BorgWarner 13-45 transfer case: asset ``bw1345_tcase``, in the transmission's own frame."""

from .common import kit
from .drivetrain.layout import Layout

MODULES = ["bw1345_case", "bw1345_internals"]


def build(spec):
    kit.run(spec, "bw1345_tcase", ["tcase"], "drivetrain", MODULES, Layout(spec))
