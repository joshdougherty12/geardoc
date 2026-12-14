"""Unit helpers. The Blender scene is in metres (what glTF expects).

The truck is an inch-dimensioned design, so builders author in inches and
convert at the call site: ``inch(4.0)`` for the 4.000 in bore, and so on.
"""

INCH = 0.0254
MM = 0.001


def inch(value: float) -> float:
    """Inches to metres."""
    return value * INCH


def mm(value: float) -> float:
    """Millimetres to metres."""
    return value * MM


def frac(whole: int, num: int = 0, den: int = 1) -> float:
    """Fractional inches to metres: ``frac(0, 7, 16)`` is 7/16 in."""
    return inch(whole + num / den)
