"""The 9-inch's hypoid gear set: the ring gear is drawn, and the pinion is cut by it.

Frame: the axle's own (inches, +X left, -Y front). The ring gear turns about the X axis with its
teeth facing -X; the pinion turns about a line parallel to Y, below and to the right of it.

The ring's teeth are a height field over (radius, angle). The pinion's surface is what is left of
a plain cone after the ring has been rolled past it at the gear ratio, so the two mesh in every
position without touching, as a pair cut on the same machine would.
"""

import math

import numpy as np

from f150.solid import Solid

TAU = math.tau
CLEARANCE = 0.035  # pinion tips to ring roots
BACKLASH = 0.012  # taken off the pinion's flanks (drawn wide enough to see; the real one is 0.010)
TIP, ROOT = 0.105, 0.385  # half widths of a ring tooth's tip and root, in tooth pitches
SPIRAL = (4.0, 30.0)  # ring spiral angle at the inner and outer ends of the teeth, degrees


class HypoidSet:
    def __init__(self, ring_teeth, pinion_teeth, pinion_x, pinion_z, head, tip_r, ring_r, depth):
        """``head``: pinion's small and large end Y; ``tip_r``: its radius there; ``ring_r``: inner and outer tooth radius."""
        self.ng, self.np = ring_teeth, pinion_teeth
        self.px, self.pz = pinion_x, pinion_z
        self.y_small, self.y_big = head
        self.r_small, self.r_big = tip_r
        self.r_in, self.r_out = ring_r
        self.depth = depth
        # the ring's root cone passes under the pinion's tips
        y_in = -math.sqrt(self.r_in**2 - self.pz**2)
        y_out = -math.sqrt(self.r_out**2 - self.pz**2)
        self.root_in = self.px + self.tip_radius(y_in) + CLEARANCE
        self.root_out = self.px + self.tip_radius(y_out) + CLEARANCE
        self.ratio = ring_teeth / pinion_teeth
        self.alpha0 = 0.0

    def tip_radius(self, y):
        t = (y - self.y_small) / (self.y_big - self.y_small)
        return self.r_small + (self.r_big - self.r_small) * t

    # ---- the ring ------------------------------------------------------------

    def root_x(self, R):
        return self.root_in + (self.root_out - self.root_in) * (R - self.r_in) / (self.r_out - self.r_in)

    def tooth_depth(self, R):
        """A little shallower at the inner end."""
        return self.depth * (0.80 + 0.20 * (R - self.r_in) / (self.r_out - self.r_in))

    def spiral(self, R):
        """Angle a tooth has turned through by radius ``R`` (the integral of tan(spiral angle) / R)."""
        a0, a1 = (math.tan(math.radians(a)) for a in SPIRAL)
        k = (a1 - a0) / (self.r_out - self.r_in)
        c = a0 - k * self.r_in
        return c * np.log(R / self.r_in) + k * (R - self.r_in)

    def ring_x(self, R, alpha):
        """X of the ring's tooth surface; the metal is on the +X side of it."""
        phase = (alpha - self.alpha0 - self.spiral(R)) * self.ng / TAU
        f = np.abs(phase - np.round(phase))
        up = np.clip((ROOT - f) / (ROOT - TIP), 0.0, 1.0)
        return self.root_x(R) - self.tooth_depth(R) * up

    def ring_solid(self, back_x, bore_r, layers=5):
        """Ring gear with its back face at ``back_x``."""
        step = TAU / self.ng
        fracs = (-ROOT, -TIP, TIP, ROOT)

        def ring(R, x=None, twist=None):
            pts = []
            turn = float(self.spiral(np.float64(R))) if twist is None else twist
            for i in range(self.ng):
                for f in fracs:
                    a = self.alpha0 + turn + (i + f) * step
                    xx = x if x is not None else float(self.ring_x(np.float64(R), np.float64(a)))
                    pts.append((xx, R * math.cos(a), R * math.sin(a)))
            return pts

        t_in = float(self.spiral(np.float64(self.r_in)))
        t_out = float(self.spiral(np.float64(self.r_out)))
        root_in = float(self.root_x(self.r_in)) + 0.03
        root_out = float(self.root_x(self.r_out)) + 0.03
        edge = self.r_out + 0.05
        rings = [ring(edge - 0.10, back_x, t_out), ring(edge, back_x - 0.10, t_out), ring(edge, root_out, t_out)]
        for k in range(layers + 1):
            R = self.r_out + (self.r_in - self.r_out) * k / layers
            rings.append(ring(R))
        rings += [ring(bore_r, root_in, t_in), ring(bore_r, back_x, t_in)]
        return Solid.loft(rings, closed=True)

    # ---- the pinion ----------------------------------------------------------

    def _gap_angle(self, y):
        """Pinion angle of a tooth space's middle at station ``y`` (0 = the side that faces the ring)."""
        R = np.sqrt(y * y + self.pz * self.pz)
        alpha = np.arctan2(self.pz, y)
        psi = (alpha - self.alpha0 - self.spiral(R)) * self.ng / TAU
        return psi * TAU / self.np

    def pinion_rings(self, layers=9, per_tooth=12):
        ys = np.linspace(self.y_small, self.y_big, layers)
        frac = (np.arange(per_tooth)) / per_tooth  # from the middle of a tooth space
        gaps = np.array([self._gap_angle(y) for y in ys])
        gaps = np.unwrap(gaps)
        phi = gaps[:, None] + frac[None, :] * TAU / self.np
        t = np.linspace(-2.2, 2.2, 221) * TAU / self.ng  # ring angles rolled through
        rho = np.linspace(0.55, 1.0, 120)  # share of the tip radius
        out = np.zeros_like(phi)
        for i, y in enumerate(ys):
            tip = self.tip_radius(y)
            floor = tip - self.depth * 1.05
            for j in range(per_tooth):
                best = tip
                for m in (-1, 0, 1):
                    world = phi[i, j] % (TAU / self.np) + m * TAU / self.np - self.ratio * t  # angle in the car as it rolls
                    world = (world + math.pi) % TAU - math.pi
                    near = np.abs(world) < 1.2
                    if not near.any():
                        continue
                    w, tt = world[near], t[near]
                    r = rho[:, None] * tip
                    x = self.px + r * np.cos(w)[None, :]
                    z = self.pz + r * np.sin(w)[None, :]
                    R = np.sqrt(y * y + z * z)
                    alpha = np.arctan2(z, np.full_like(z, y))
                    ringx = self.ring_x(np.maximum(R, 1.0), alpha - tt[None, :])
                    hit = (x > ringx - BACKLASH) & (R > self.r_in - 0.25) & (R < self.r_out + 0.3)
                    any_hit = hit.any(axis=0)
                    if any_hit.any():
                        first = np.argmax(hit, axis=0)[any_hit]
                        best = min(best, float((rho[first] * tip).min()))
                out[i, j] = max(best, floor)
        rings = []
        for i, y in enumerate(ys):
            pts = []
            for k in range(self.np):
                for j in range(per_tooth):
                    a = phi[i, j] + k * TAU / self.np
                    pts.append((self.px + out[i, j] * math.cos(a), float(y), self.pz + out[i, j] * math.sin(a)))
            rings.append(pts)
        return ys, out, rings
