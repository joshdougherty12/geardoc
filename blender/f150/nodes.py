"""Scene-graph helpers: every exported node gets a stable id and typed extras.

Node contract (see docs/ARCHITECTURE.md, "GLB node contract"):

* object name == ``id`` (lowercase dotted path, e.g. ``eng.valve_cover``)
* custom properties, exported as glTF ``extras`` and read by the web app as
  ``object.userData``:
    - ``id``     the same dotted id
    - ``kind``   assembly | part | gasket | fastener | unit | wire | connector | hose
    - ``label``  human-readable name
    - ``group``  fastener group id (fasteners only)
    - ``seq``    1-based position number inside the group (fasteners only)
    - ``threaded`` true on a part that is its own fastener (plug, switch, filter)
"""

import re

import bpy

ID_PATTERN = re.compile(r"^[a-z0-9_]+(\.[a-z0-9_]+)*$")
KINDS = {"assembly", "part", "gasket", "fastener", "unit", "wire", "connector", "hose"}
MAX_NAME = 63  # Blender truncates object names beyond this, which would break ids.

_registry = {}
_reset_hooks = []


def on_reset(callback):
    """Register a cache-clearing callback; mesh caches must not outlive a scene."""
    _reset_hooks.append(callback)


def reset_scene():
    """Empty file with no default cube, camera or light."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _registry.clear()
    for callback in _reset_hooks:
        callback()


def _check_id(node_id: str):
    if not ID_PATTERN.match(node_id):
        raise ValueError(f"bad node id '{node_id}': use lowercase dotted segments of [a-z0-9_]")
    if len(node_id) > MAX_NAME:
        raise ValueError(f"node id '{node_id}' is longer than {MAX_NAME} characters")
    if node_id in _registry:
        raise ValueError(f"duplicate node id '{node_id}'")


def _register(obj, node_id: str, kind: str, label: str, parent=None, **extras):
    if kind not in KINDS:
        raise ValueError(f"unknown kind '{kind}' for '{node_id}'")
    _check_id(node_id)
    bpy.context.scene.collection.objects.link(obj)
    if obj.name != node_id:
        raise RuntimeError(f"Blender renamed '{node_id}' to '{obj.name}'")
    obj["id"] = node_id
    obj["kind"] = kind
    obj["label"] = label
    for key, value in extras.items():
        if value is not None:
            obj[key] = value
    if parent is not None:
        obj.parent = parent
    _registry[node_id] = obj
    return obj


def assembly(node_id: str, label: str, parent=None, location=(0.0, 0.0, 0.0), rotation=(0.0, 0.0, 0.0)):
    """An empty that groups parts. Its origin is the assembly's datum."""
    obj = bpy.data.objects.new(node_id, None)
    obj.empty_display_type = "PLAIN_AXES"
    obj.empty_display_size = 0.05
    obj.location = location
    obj.rotation_euler = rotation
    return _register(obj, node_id, "assembly", label, parent)


def part(
    node_id: str,
    label: str,
    mesh,
    material=None,
    parent=None,
    kind: str = "part",
    location=(0.0, 0.0, 0.0),
    rotation=(0.0, 0.0, 0.0),
    **extras,
):
    """A mesh node.

    ``material`` is a palette material or a list of them (one per slot). Pass
    ``None`` for library meshes that already carry their material (fasteners).
    Materials live on the mesh, so two objects that share a mesh share a finish.
    """
    obj = bpy.data.objects.new(node_id, mesh)
    existing = [slot for slot in mesh.materials]
    if material is None:
        if not existing:
            raise ValueError(f"'{node_id}': mesh '{mesh.name}' has no material and none was given")
    else:
        wanted = list(material) if isinstance(material, (list, tuple)) else [material]
        if not existing:
            for item in wanted:
                mesh.materials.append(item)
        elif [m.name for m in existing] != [m.name for m in wanted]:
            raise ValueError(f"mesh '{mesh.name}' is shared but '{node_id}' asked for different materials")
    obj.location = location
    obj.rotation_euler = rotation
    return _register(obj, node_id, kind, label, parent, **extras)


def get(node_id: str):
    return _registry[node_id]


def all_nodes():
    return dict(_registry)
