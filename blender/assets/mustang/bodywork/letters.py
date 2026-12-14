"""Letters as raised strokes: MUSTANG on the deck lid, GT on the gas cap."""

import math

from f150.solid import Solid

STROKES = {
    "M": (1.0, [[(0, 0), (0, 1), (0.5, 0.3), (1, 1), (1, 0)]]),
    "U": (0.8, [[(0, 1), (0, 0.22), (0.22, 0), (0.58, 0), (0.8, 0.22), (0.8, 1)]]),
    "S": (0.75, [[(0.75, 0.82), (0.58, 1), (0.17, 1), (0, 0.83), (0, 0.66), (0.17, 0.53), (0.58, 0.47), (0.75, 0.34), (0.75, 0.17), (0.58, 0), (0.17, 0), (0, 0.18)]]),
    "T": (0.8, [[(0, 1), (0.8, 1)], [(0.4, 1), (0.4, 0)]]),
    "A": (0.9, [[(0, 0), (0.45, 1), (0.9, 0)], [(0.17, 0.34), (0.73, 0.34)]]),
    "N": (0.85, [[(0, 0), (0, 1), (0.85, 0), (0.85, 1)]]),
    "G": (0.85, [[(0.85, 0.8), (0.64, 1), (0.21, 1), (0, 0.79), (0, 0.21), (0.21, 0), (0.64, 0), (0.85, 0.21), (0.85, 0.5), (0.48, 0.5)]]),
}


def width(ch, height):
    return STROKES[ch][0] * height


def letter(ch, height, stroke, thick):
    """One letter standing on XY with its lower left corner at the origin, ``thick`` tall in Z."""
    out = Solid()
    h = stroke / 2.0
    for line in STROKES[ch][1]:
        pts = [(x * height, y * height) for x, y in line]
        for k, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
            d = math.hypot(x1 - x0, y1 - y0)
            ux, uy = (x1 - x0) / d, (y1 - y0) / d
            a, b = h * 0.55, d + h * 0.55
            top = thick + 0.002 * (k % 2)  # strokes that cross at a joint must not share a face
            out.join(Solid.prism([(x0 + ux * t - uy * w, y0 + uy * t + ux * w) for t, w in ((-a, -h), (b, -h), (b, h), (-a, h))], 0.0, top))
    return out


def word(text, height, stroke, thick, pitch=None, gap=None):
    """A word centred on the origin. ``pitch``: centre to centre of the letters; or ``gap`` between them."""
    out = Solid()
    if pitch is not None:
        x = -pitch * (len(text) - 1) / 2.0
        for ch in text:
            out.join(letter(ch, height, stroke, thick).move(x - width(ch, height) / 2.0, -height / 2.0, 0.0))
            x += pitch
        return out
    total = sum(width(ch, height) for ch in text) + gap * (len(text) - 1)
    x = -total / 2.0
    for ch in text:
        out.join(letter(ch, height, stroke, thick).move(x, -height / 2.0, 0.0))
        x += width(ch, height) + gap
    return out
