"""GLB export with Draco compression, plus a JSON manifest of every tagged node."""

import json
from pathlib import Path

import addon_utils
import bpy

from . import nodes


def _triangle_count(mesh) -> int:
    mesh.calc_loop_triangles()
    return len(mesh.loop_triangles)


def write_manifest(asset_name: str, path: Path):
    entries = []
    meshes_used = set()
    triangles_drawn = 0
    for node_id, obj in sorted(nodes.all_nodes().items()):
        entry = {
            "id": node_id,
            "kind": obj["kind"],
            "label": obj["label"],
            "parent": obj.parent.name if obj.parent else None,
        }
        if "group" in obj:
            entry["group"] = obj["group"]
            entry["seq"] = obj["seq"]
        if "threaded" in obj:
            entry["threaded"] = bool(obj["threaded"])
        if obj.type == "MESH":
            tris = _triangle_count(obj.data)
            entry["mesh"] = obj.data.name
            entry["tris"] = tris
            meshes_used.add(obj.data.name)
            triangles_drawn += tris
        entries.append(entry)

    manifest = {
        "asset": asset_name,
        "blender": bpy.app.version_string,
        "units": "metres",
        "axes": "glTF: +Y up, +Z vehicle front, +X vehicle left (driver side)",
        "totals": {
            "nodes": len(entries),
            "meshNodes": sum(1 for e in entries if "mesh" in e),
            "uniqueMeshes": len(meshes_used),
            "trianglesDrawn": triangles_drawn,
            "materials": len(bpy.data.materials),
        },
        "nodes": entries,
    }
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2)
        handle.write("\n")
    return manifest


def export_glb(asset_name: str, out_dir: Path, draco: bool = True):
    """Write ``<out_dir>/<asset_name>.glb`` and ``<asset_name>.manifest.json``."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    addon_utils.enable("io_scene_gltf2", default_set=False)

    glb_path = out_dir / f"{asset_name}.glb"
    bpy.ops.export_scene.gltf(
        filepath=str(glb_path),
        export_format="GLB",
        use_selection=False,
        export_yup=True,
        # Modifiers are not used; leaving this off keeps shared meshes instanced.
        export_apply=False,
        export_extras=True,
        export_materials="EXPORT",
        export_normals=True,
        export_texcoords=False,
        export_tangents=False,
        export_cameras=False,
        export_lights=False,
        export_animations=False,
        export_skins=False,
        export_morph=False,
        export_draco_mesh_compression_enable=draco,
        export_draco_mesh_compression_level=6,
        export_draco_position_quantization=14,
        export_draco_normal_quantization=10,
    )
    manifest = write_manifest(asset_name, out_dir / f"{asset_name}.manifest.json")
    size_kb = glb_path.stat().st_size / 1024.0
    totals = manifest["totals"]
    print(
        f"[f150] {asset_name}.glb  {size_kb:.1f} kB  "
        f"{totals['nodes']} nodes, {totals['uniqueMeshes']} meshes, {totals['trianglesDrawn']} tris drawn"
    )
    return glb_path
