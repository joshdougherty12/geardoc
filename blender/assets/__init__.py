"""One builder module per GLB asset. Each exposes ``build(spec)``.

The asset name -> module mapping lives in spec/assets.json (``builder``).
"""


def vehicle_layout(spec):
    """Where each assembly sits in a vehicle: an object with ``placements``, ``wheelbase`` and ``matrix(asset)``."""
    if spec.vehicle == "1969_ford_mustang_gt":
        from .mustang.car import Car

        return Car(spec)
    from .common.truck import Truck

    return Truck(spec)
