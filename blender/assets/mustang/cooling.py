"""Radiator, hoses, heater and air conditioning of the 1969 Mustang: asset ``mustang_cooling``.

Drawn by the modules in ``assets/mustang/coolant``, in the car's own frame. The water pump, the
thermostat and the compressor belong to ``351w_accessories``; their hoses are here.
"""

from ..common import kit
from .coolant.layout import Layout

MODULES = ["radiator", "coolant_hoses", "case", "refrigerant"]


def build(spec):
    kit.run(spec, "mustang_cooling", ["cooling", "ac"], "mustang.coolant", MODULES, Layout(spec))
