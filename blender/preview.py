"""Render inspection images of a built GLB with Blender's Workbench engine.

    blender -b --factory-startup --python blender/preview.py -- --asset 300_i6 --out /tmp/preview

Options (after the ``--``):

    --asset NAME        asset in public/models (required), or ``truck`` for every built asset
                        placed where it sits in the truck
    --models DIR        read the GLB from this folder instead of public/models
    --out DIR           where the PNGs go (default blender/out/preview)
    --views a,b,c       any of: front back left right top bottom fl fr rl rr (the last four are
                        three-quarter views from above; f = front, r = rear, l = left, r = right)
    --hide p1,p2        hide every node whose id starts with one of these prefixes
    --only p1,p2        show only nodes whose id starts with one of these prefixes
    --focus p1,p2       frame the camera on these nodes (default: everything visible)
    --name TEXT         file name stem (default: the asset name)
    --size W,H          image size in pixels (default 1400,1000)
    --persp             perspective camera instead of orthographic

Normally run through ``npm run models:preview``. The images are for checking
geometry by eye; they are not shipped.
"""

import argparse
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent.parent

# Direction from the subject towards the camera, in Blender axes
# (+Z up, -Y is the front of the truck, +X is the truck's left side).
VIEWS = {
    "front": (0.0, -1.0, 0.0),
    "back": (0.0, 1.0, 0.0),
    "left": (1.0, 0.0, 0.0),
    "right": (-1.0, 0.0, 0.0),
    "top": (0.0, -0.001, 1.0),
    "bottom": (0.0, -0.001, -1.0),
    "fl": (0.8, -1.0, 0.55),
    "fr": (-0.8, -1.0, 0.55),
    "rl": (0.8, 1.0, 0.55),
    "rr": (-0.8, 1.0, 0.55),
    "fl_low": (0.8, -1.0, -0.45),
    "fr_low": (-0.8, -1.0, -0.45),
    "rl_low": (0.8, 1.0, -0.45),
    "rr_low": (-0.8, 1.0, -0.45),
}


def node_id(obj):
    return obj.get("id") or obj.name


def matches(obj, prefixes):
    ident = node_id(obj)
    return any(ident == p or ident.startswith(p + ".") or ident.startswith(p) for p in prefixes)


def corners(objects):
    points = []
    for obj in objects:
        if obj.type != "MESH":
            continue
        for corner in obj.bound_box:
            points.append(obj.matrix_world @ Vector(corner))
    return points


# Names for a whole vehicle, in place of an asset.
WHOLE = {"truck": "1986_ford_f150_4wd", "mustang": "1969_ford_mustang_gt"}


def load_vehicle(models_dir, vehicle):
    """Import every asset of a vehicle that has a GLB, each moved to its place in it.

    A GLB missing from ``models_dir`` is taken from public/models, so one
    freshly built asset can be looked at among the released ones.
    """
    import json

    sys.path.insert(0, str(ROOT / "blender"))
    from f150.specdata import Spec
    from f150.units import INCH
    from assets import vehicle_layout

    truck = vehicle_layout(Spec(ROOT / "spec", vehicle))
    with open(ROOT / "spec" / "assets.json", "r", encoding="utf-8") as handle:
        registry = json.load(handle)["assets"]
    loaded = 0
    for entry in registry:
        name = entry["name"]
        if name not in truck.placements:
            continue
        glb = models_dir / f"{name}.glb"
        if not glb.exists():
            glb = ROOT / "public" / "models" / f"{name}.glb"
        if not glb.exists():
            continue
        before = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=str(glb))
        # the placement is in inches; the imported scene is in metres
        placed = truck.matrix(name)
        placed.translation = placed.translation * INCH
        for obj in set(bpy.data.objects) - before:
            if obj.parent is None:
                obj.matrix_world = placed @ obj.matrix_world
        loaded += 1
    if not loaded:
        raise SystemExit("no built asset to place in the vehicle")


def main():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description="Render inspection views of a built GLB")
    parser.add_argument("--asset", required=True)
    parser.add_argument("--models", default=str(ROOT / "public" / "models"))
    parser.add_argument("--out", default=str(ROOT / "blender" / "out" / "preview"))
    parser.add_argument("--views", default="fl,fr,rl,rr")
    parser.add_argument("--hide", default="")
    parser.add_argument("--only", default="")
    parser.add_argument("--focus", default="")
    parser.add_argument("--name", default="")
    parser.add_argument("--size", default="1400,1000")
    parser.add_argument("--persp", action="store_true")
    parser.add_argument("--lighten", action="store_true", help="lift dark finishes so black parts show their shape")
    args = parser.parse_args(argv)

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    if args.asset in WHOLE:
        load_vehicle(Path(args.models), WHOLE[args.asset])
    else:
        glb = Path(args.models) / f"{args.asset}.glb"
        if not glb.exists():
            raise SystemExit(f"{glb} does not exist (run `npm run models -- {args.asset}`)")
        bpy.ops.import_scene.gltf(filepath=str(glb))
    scene = bpy.context.scene

    if args.lighten:
        for material in bpy.data.materials:
            r, g, b, a = material.diffuse_color
            if max(r, g, b) < 0.25:
                material.diffuse_color = (0.22 + r * 1.6, 0.22 + g * 1.6, 0.23 + b * 1.6, a)

    hide = [p for p in args.hide.split(",") if p]
    only = [p for p in args.only.split(",") if p]
    focus = [p for p in args.focus.split(",") if p]
    visible = []
    for obj in scene.objects:
        if obj.type != "MESH":
            continue
        shown = (not only or matches(obj, only)) and not (hide and matches(obj, hide))
        obj.hide_render = not shown
        if shown:
            visible.append(obj)
    if not visible:
        raise SystemExit("nothing left to render with these --only/--hide filters")
    bpy.context.view_layer.update()
    framed = [obj for obj in visible if matches(obj, focus)] if focus else visible
    points = corners(framed or visible)
    centre = sum(points, Vector()) / len(points)

    width, height = (int(v) for v in args.size.split(","))
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.film_transparent = False
    shading = scene.display.shading
    shading.light = "STUDIO"
    shading.color_type = "MATERIAL"
    shading.show_cavity = True
    shading.cavity_type = "BOTH"
    shading.curvature_ridge_factor = 1.2
    shading.curvature_valley_factor = 1.2
    shading.show_object_outline = True
    shading.show_shadows = False
    shading.show_specular_highlight = True
    scene.display.render_aa = "8"
    world = bpy.data.worlds.new("preview")
    world.color = (0.82, 0.83, 0.84)
    scene.world = world

    cam_data = bpy.data.cameras.new("preview")
    cam = bpy.data.objects.new("preview", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    cam_data.clip_start = 0.001
    cam_data.clip_end = 100.0

    stem = args.name or args.asset
    for view in [v for v in args.views.split(",") if v]:
        if view not in VIEWS:
            raise SystemExit(f"unknown view '{view}'. Known: {', '.join(VIEWS)}")
        direction = Vector(VIEWS[view]).normalized()
        rotation = (-direction).to_track_quat("-Z", "Y")
        cam.rotation_euler = rotation.to_euler()
        right = rotation @ Vector((1.0, 0.0, 0.0))
        up = rotation @ Vector((0.0, 1.0, 0.0))
        xs = [(p - centre).dot(right) for p in points]
        ys = [(p - centre).dot(up) for p in points]
        mid = centre + right * ((max(xs) + min(xs)) / 2.0) + up * ((max(ys) + min(ys)) / 2.0)
        span_x = max(xs) - min(xs)
        span_y = max(ys) - min(ys)
        aspect = width / height
        if args.persp:
            cam_data.type = "PERSP"
            cam_data.lens = 60.0
            half_fov = math.atan(cam_data.sensor_width / 2.0 / cam_data.lens)
            distance = max(span_x / 2.0, span_y / 2.0 * aspect) / math.tan(half_fov) * 1.25 + 0.3
            cam.location = mid + direction * distance
        else:
            cam_data.type = "ORTHO"
            cam_data.ortho_scale = max(span_x, span_y * aspect) * 1.08
            cam.location = mid + direction * 5.0
        scene.render.filepath = str(out_dir / f"{stem}_{view}.png")
        bpy.ops.render.render(write_still=True)
        print(f"[f150] preview {scene.render.filepath}")


main()
