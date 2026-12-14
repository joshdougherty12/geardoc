"""Everything on the front of the 351W, and the starter: asset ``351w_accessories``.

Drawn by the modules in ``assets/mustang/accessories``, in the engine's own frame.
"""

from ..common import kit
from .accessories.layout import Layout

# the bracket the pump hangs on comes before the pump, so the order follows the bolts' parents
MODULES = ["pump", "drive", "alternator", "compressor", "steering_pump", "starter"]


def build(spec):
    kit.run(spec, "351w_accessories", ["eng.cool", "eng.acc"], "mustang.accessories", MODULES, Layout(spec))
