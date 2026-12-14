"""Read access to the machine-readable spec that is generated from a vehicle's reference.

Builders ask this module for fastener counts, part labels, materials and
published dimensions instead of hard-coding them, so a model can never silently
disagree with the engineering reference. The same goes for threaded parts: a
builder may only tag a part as threaded if the reference has a row for it.
"""

import json
from pathlib import Path


class Spec:
    def __init__(self, spec_dir: Path, vehicle: str = "1986_ford_f150_4wd"):
        self.spec_dir = Path(spec_dir)
        self.vehicle = vehicle
        self.groups = {}
        self.threaded = {}
        self.parts = {}
        self.dims = {}
        self.wires = {}
        files = [self.spec_dir / "generated" / f"{vehicle}.json"]
        files += sorted((self.spec_dir / "fixtures").glob("*.json"))
        for path in files:
            if not path.exists():
                continue
            with open(path, "r", encoding="utf-8") as handle:
                data = json.load(handle)
            for group in data.get("fasteners", []):
                self.groups[group["id"]] = group
            for part in data.get("threadedParts", []):
                self.threaded[part["id"]] = part
            for dim in data.get("dimensions", []):
                self.dims[dim["id"]] = dim
            for wire in data.get("wires", []):
                self.wires[wire["id"]] = wire
            for root in data.get("partTree", []):
                self._index(root, None, root.get("asset"))

    def _index(self, node: dict, parent, asset):
        asset = node.get("asset", asset)
        entry = dict(node)
        entry["parent"] = parent
        entry["asset"] = asset
        entry["child_ids"] = [child["id"] for child in node.get("children", [])]
        entry.pop("children", None)
        self.parts[node["id"]] = entry
        for child in node.get("children", []):
            self._index(child, node["id"], asset)

    # ---- fasteners ----------------------------------------------------------

    def group(self, group_id: str) -> dict:
        try:
            return self.groups[group_id]
        except KeyError as exc:
            raise KeyError(
                f"fastener group '{group_id}' is not in the vehicle's reference (run `npm run spec`)"
            ) from exc

    def count(self, group_id: str) -> int:
        qty = self.group(group_id).get("qty")
        if not isinstance(qty, int):
            raise ValueError(
                f"fastener group '{group_id}' has no verified quantity yet; resolve it in the reference before modelling"
            )
        return qty

    def counted(self, group_id: str) -> bool:
        """True when the reference gives a verified quantity for the group."""
        return isinstance(self.group(group_id).get("qty"), int)

    def threaded_part(self, part_id: str) -> dict:
        try:
            return self.threaded[part_id]
        except KeyError as exc:
            raise KeyError(
                f"'{part_id}' has no row in a Part ID table of the vehicle's reference (run `npm run spec`)"
            ) from exc

    # ---- part tree ----------------------------------------------------------

    def part(self, part_id: str) -> dict:
        try:
            return self.parts[part_id]
        except KeyError as exc:
            raise KeyError(f"'{part_id}' is not in a part tree of the vehicle's reference (run `npm run spec`)") from exc

    def subtree(self, root_id: str):
        """Every part-tree entry at or under ``root_id``, parents first."""
        out = []
        stack = [root_id]
        while stack:
            entry = self.part(stack.pop())
            out.append(entry)
            stack.extend(reversed(entry["child_ids"]))
        return out

    # ---- dimensions and wires ----------------------------------------------

    def dim(self, dim_id: str) -> float:
        """A published dimension as a number, in the unit its row states (inches for nearly all)."""
        try:
            entry = self.dims[dim_id]
        except KeyError as exc:
            raise KeyError(f"dimension '{dim_id}' is not in the vehicle's reference (run `npm run spec`)") from exc
        if "value" not in entry:
            raise ValueError(f"dimension '{dim_id}' has no numeric value: '{entry.get('text')}'")
        return float(entry["value"])

    def wire(self, wire_id: str) -> dict:
        try:
            return self.wires[wire_id]
        except KeyError as exc:
            raise KeyError(f"wire '{wire_id}' is not in the vehicle's reference (run `npm run spec`)") from exc
