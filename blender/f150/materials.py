"""Palette-driven materials (flat PBR colours, no image textures)."""

import json
from pathlib import Path

import bpy

_PALETTE = None


def load_palette(spec_dir: Path) -> dict:
    global _PALETTE
    with open(Path(spec_dir) / "palette.json", "r", encoding="utf-8") as handle:
        _PALETTE = json.load(handle)
    return _PALETTE


def _srgb_to_linear(channel: float) -> float:
    if channel <= 0.04045:
        return channel / 12.92
    return ((channel + 0.055) / 1.055) ** 2.4


def hex_to_linear_rgba(hex_color: str, alpha: float = 1.0):
    text = hex_color.lstrip("#")
    r, g, b = (int(text[i : i + 2], 16) / 255.0 for i in (0, 2, 4))
    return (_srgb_to_linear(r), _srgb_to_linear(g), _srgb_to_linear(b), alpha)


def _make(name: str, color: str, metallic: float, roughness: float, alpha: float = 1.0, clearcoat: float = 0.0):
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    bsdf = material.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = hex_to_linear_rgba(color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if clearcoat > 0.0:
        bsdf.inputs["Coat Weight"].default_value = clearcoat
        bsdf.inputs["Coat Roughness"].default_value = 0.05
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
        material.blend_method = "BLEND"
    # Viewport colour, so a .blend opened for inspection looks like the export.
    material.diffuse_color = hex_to_linear_rgba(color, alpha)
    material.metallic = metallic
    material.roughness = roughness
    return material


def get(name: str):
    """Material for a palette key such as ``cast_iron``. Created once, then shared."""
    if _PALETTE is None:
        raise RuntimeError("materials.load_palette() must be called before materials.get()")
    existing = bpy.data.materials.get(name)
    if existing is not None:
        return existing
    try:
        entry = _PALETTE["materials"][name]
    except KeyError as exc:
        raise KeyError(f"'{name}' is not in spec/palette.json") from exc
    return _make(name, entry["color"], entry["metallic"], entry["roughness"], entry.get("alpha", 1.0), entry.get("clearcoat", 0.0))


def wire(code: str):
    """Material for a Ford wire colour abbreviation such as ``DG`` (insulation, not metal)."""
    if _PALETTE is None:
        raise RuntimeError("materials.load_palette() must be called before materials.wire()")
    name = f"wire_{code}"
    existing = bpy.data.materials.get(name)
    if existing is not None:
        return existing
    try:
        entry = _PALETTE["wire"][code]
    except KeyError as exc:
        raise KeyError(f"wire colour '{code}' is not in spec/palette.json") from exc
    return _make(name, entry["color"], 0.0, 0.55)
