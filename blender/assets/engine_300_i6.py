"""4.9L 300 inline six: asset ``300_i6``. Its carburetor is an asset of its own (``carter_yfa.py``).

The engine is drawn by the modules in ``assets/engine``; this file runs them in
dependency order (a fastener's parent part has to exist before the fastener).

``F150_ENGINE_ONLY=block,rotating`` builds just those modules and skips the
completeness check: for looking at work in progress, never for a release build.
"""

import importlib
import os
import time

from f150.tree import Builder

from .engine.layout import Layout

MODULES = [
    "block",
    "rotating",
    "valvetrain",
    "head",
    "front",
    "oil",
    "manifolds",
    "air_cleaner",
    "ignition",
    "cooling",
    "accessories",
]


def build(spec):
    layout = Layout(spec)
    builder = Builder(spec, "300_i6", ["eng"])
    only = [name for name in os.environ.get("F150_ENGINE_ONLY", "").split(",") if name]
    for name in MODULES:
        if only and name not in only:
            continue
        started = time.time()
        module = importlib.import_module(f"assets.engine.{name}")
        module.build(builder, layout)
        print(f"[f150] engine.{name}: {time.time() - started:.1f} s")
    if only:
        print(f"[f150] partial build ({', '.join(only)}): completeness check skipped")
    else:
        builder.check()
