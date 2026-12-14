"""Build GLB assets headlessly.

    blender -b --factory-startup --python-exit-code 1 --python blender/build.py -- --asset pipeline_check

Normally run through `npm run models`, which finds Blender and validates the output.
"""

import argparse
import importlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "blender"))

import bpy  # noqa: E402

from f150 import export, materials, nodes  # noqa: E402
from f150.specdata import Spec  # noqa: E402

INCH = 0.0254


def write_placements(spec, out_dir):
    """Write a vehicle's part of placements.json: where each assembly's own origin sits in it.

    Each GLB is built around its own datum (glTF axes: +X the truck's left, +Y up,
    +Z toward the front, metres). A placement is that datum's position in the
    truck, in the same axes, and the angle the assembly is turned about +X:
    negative tips its rear end down (Ford's engine and driveline angle).
    """
    from assets import vehicle_layout

    layout = vehicle_layout(spec)
    placements = {}
    for name, (origin, tilt) in sorted(layout.placements.items()):
        # vehicle frame (inches; +X left, +Y rearward, +Z up) to glTF (metres; +X left, +Y up, +Z forward)
        position = [round(origin.x * INCH, 6) + 0.0, round(origin.z * INCH, 6) + 0.0, round(-origin.y * INCH, 6) + 0.0]  # + 0.0 drops "-0.0"
        placements[name] = {"position": position, "rotationX": round(-tilt, 6) + 0.0}
    path = Path(out_dir) / "placements.json"
    data = {
        "units": "metres",
        "axes": "glTF: +Y up, +Z vehicle front, +X vehicle left (driver side)",
        "origin": "ground under the middle of the front axle",
        "vehicles": {},
    }
    if path.exists():
        with open(path, "r", encoding="utf-8") as handle:
            data["vehicles"] = json.load(handle).get("vehicles", {})
    data["vehicles"][spec.vehicle] = {"wheelbase": round(layout.wheelbase * INCH, 6), "placements": placements}
    draft = path.with_suffix(f".{os.getpid()}")  # put in place whole: another build may be reading it
    with open(draft, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)
        handle.write("\n")
    os.replace(draft, path)


def main():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description="Build GLB assets")
    parser.add_argument("--asset", action="append", required=True, help="asset name from spec/assets.json")
    parser.add_argument("--out", default=str(ROOT / "public" / "models"))
    parser.add_argument("--spec", default=str(ROOT / "spec"))
    parser.add_argument("--no-draco", action="store_true")
    parser.add_argument("--save-blend", action="store_true", help="also write blender/out/<asset>.blend for inspection")
    args = parser.parse_args(argv)

    spec_dir = Path(args.spec)
    with open(spec_dir / "assets.json", "r", encoding="utf-8") as handle:
        registry = {entry["name"]: entry for entry in json.load(handle)["assets"]}

    specs = {}
    for name in args.asset:
        if name not in registry:
            raise SystemExit(f"unknown asset '{name}'. Known: {', '.join(sorted(registry))}")
        entry = registry[name]
        try:
            module = importlib.import_module(f"assets.{entry['builder']}")
        except ModuleNotFoundError as exc:
            if exc.name and not f"assets.{entry['builder']}".startswith(exc.name):
                raise  # the builder is there; something it imports is not
            raise SystemExit(f"asset '{name}' is {entry['status']}: no builder module yet ({exc})")

        nodes.reset_scene()
        materials.load_palette(spec_dir)
        vehicle = entry.get("vehicle", "1986_ford_f150_4wd")
        if vehicle not in specs:
            specs[vehicle] = Spec(spec_dir, vehicle)
        module.build(specs[vehicle])
        export.export_glb(name, Path(args.out), draco=not args.no_draco)
        if args.save_blend:
            blend_dir = ROOT / "blender" / "out"
            blend_dir.mkdir(exist_ok=True)
            bpy.ops.wm.save_as_mainfile(filepath=str(blend_dir / f"{name}.blend"))

    for spec in specs.values():
        write_placements(spec, args.out)


main()
