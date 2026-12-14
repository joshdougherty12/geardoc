"""The ``Curve`` tables of the interior's and the body's reference sections: named lines as lists of (x, y, z) inches."""

from pathlib import Path

FOLDER = Path(__file__).resolve().parents[4] / "docs" / "vehicles" / "1969_ford_mustang_gt"


def curves(name):
    """Every curve of one section file."""
    found = {}
    header = None
    for line in (FOLDER / name).read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            header = None
            continue
        cells = [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
        if header is None:
            header = cells
        elif header[0] == "Curve" and not set(cells[0]) <= set("-: "):
            found.setdefault(cells[0], []).append(tuple(float(c) for c in cells[1:4]))
    return found
