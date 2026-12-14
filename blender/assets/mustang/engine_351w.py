"""351 Windsor V8 long block: block, heads, covers, pan, timing set and everything that turns inside."""

from assets.common import kit

from .engine.layout import Layout

MODULES = ["block", "rotating", "valvetrain", "heads", "top", "front", "oil", "mounts"]


def build(spec):
    return kit.run(spec, "351w_v8", ["eng"], "mustang.engine", MODULES, Layout(spec))
