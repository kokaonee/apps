"""Live Cockpit's scale art (Dec 14 2026, BMW's M view): the line, its outer line, the marks with their notches and the
fading lines to the numbers, drawn here once as R8 images (coverage x brightness) that the lcp shader samples; the
shader keeps only what moves (needles, glow, bars, the red rev band's extent). Drawing them here lets the line follow
BMW's curve exactly (any smooth curve, not the shader's few arcs) and costs the cluster's GPU one texture read.

Used by tools/gen_livecockpit.py; needs numpy and scipy (on the Mac / in the build, not on the car).
"""
import base64, math, zlib
import numpy as np
from scipy.spatial import cKDTree


class Path:
    """A dense polyline (layer px) with arc length, point/normal at s and the nearest s to a point."""

    def __init__(self, pts):
        P = np.asarray(pts, float)
        keep = np.r_[True, np.linalg.norm(np.diff(P, axis=0), axis=1) > 1e-6]
        P = P[keep]
        c = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        u = np.r_[np.arange(0, c[-1], 0.5), c[-1]]          # every 0.5 px (the drawing looks up the nearest point)
        self.P = np.c_[np.interp(u, c, P[:, 0]), np.interp(u, c, P[:, 1])]
        self.cum = np.r_[0, np.cumsum(np.linalg.norm(np.diff(self.P, axis=0), axis=1))]
        self.total = float(self.cum[-1])
        T = np.gradient(self.P, axis=0)
        self.T = T / np.linalg.norm(T, axis=1)[:, None]
        self.N = np.c_[-self.T[:, 1], self.T[:, 0]]     # inwards (into the scale): the shader's sd > 0 side
        self.tree = cKDTree(self.P)

    def at(self, s):
        s = min(max(s, 0), self.total)
        x = np.interp(s, self.cum, self.P[:, 0]); y = np.interp(s, self.cum, self.P[:, 1])
        i = min(int(np.searchsorted(self.cum, s)), len(self.P) - 1)
        return (float(x), float(y)), (float(self.N[i, 0]), float(self.N[i, 1])), (float(self.T[i, 0]), float(self.T[i, 1]))

    def s_of(self, x, y):
        d, i = self.tree.query([x, y])
        # refine on the neighbouring segments
        best = (d, self.cum[i])
        for j in (i - 1, i):
            if 0 <= j < len(self.P) - 1:
                a, b = self.P[j], self.P[j + 1]; ab = b - a; L = np.dot(ab, ab)
                h = min(max(np.dot([x, y] - a, ab) / L, 0), 1) if L > 0 else 0
                q = a + ab * h; dd = math.hypot(q[0] - x, q[1] - y)
                if dd < best[0]: best = (dd, self.cum[j] + h * math.sqrt(L))
        return float(best[1])

    def cut(self, s_end):
        """This path up to arc length s_end."""
        k = int(np.searchsorted(self.cum, s_end))
        (x, y), _, _ = self.at(s_end)
        return Path(np.vstack([self.P[:k], [[x, y]]]))


def cov(d):
    return np.clip(0.5 - d, 0, 1)


class Canvas:
    """An R8 image over a box of the layer (left frame), drawn by max of coverage x brightness."""

    def __init__(self, box):
        self.x0, self.y0, self.w, self.h = box
        ys, xs = np.mgrid[0:self.h, 0:self.w]
        self.X = xs + self.x0 + 0.5; self.Y = ys + self.y0 + 0.5      # pixel centres, layer px
        self.img = np.zeros((self.h, self.w), float)

    def put(self, a):
        np.maximum(self.img, a, out=self.img)

    def seg(self, a, b, hw0, br0, hw1=None, br1=None, pad=6):
        """A stroke a..b, half width hw0 -> hw1 and brightness br0 -> br1 along it."""
        hw1 = hw0 if hw1 is None else hw1; br1 = br0 if br1 is None else br1
        x0 = int(math.floor(min(a[0], b[0]) - pad - self.x0)); x1 = int(math.ceil(max(a[0], b[0]) + pad - self.x0))
        y0 = int(math.floor(min(a[1], b[1]) - pad - self.y0)); y1 = int(math.ceil(max(a[1], b[1]) + pad - self.y0))
        x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, self.w), min(y1, self.h)
        if x1 <= x0 or y1 <= y0: return
        X = self.X[y0:y1, x0:x1]; Y = self.Y[y0:y1, x0:x1]
        bx, by = b[0] - a[0], b[1] - a[1]; L2 = bx * bx + by * by or 1e-9
        h = np.clip(((X - a[0]) * bx + (Y - a[1]) * by) / L2, 0, 1)
        d = np.hypot(X - a[0] - bx * h, Y - a[1] - by * h)
        v = cov(d - (hw0 + (hw1 - hw0) * h)) * (br0 + (br1 - br0) * h)
        sub = self.img[y0:y1, x0:x1]; np.maximum(sub, v, out=sub)

    def along(self, path, sd, hw, br, fade_start=0.0, s_from=0.0):
        """A line sd px inside (+) / outside (-) the path, half width hw; fading in over fade_start px from s_from."""
        Q = np.c_[self.X.ravel(), self.Y.ravel()]
        d, i = path.tree.query(Q, distance_upper_bound=abs(sd) + hw + 4)
        ok = np.isfinite(d)
        v = np.zeros(len(Q))
        ii = i[ok]; q = Q[ok]
        rel = q - path.P[ii]
        sdd = (rel * path.N[ii]).sum(1)
        along_ = (rel * path.T[ii]).sum(1)
        s = path.cum[ii] + along_
        # past the ends: the distance from the end point
        endc = (s < 0) | (s > path.total)
        dist = np.abs(sdd - sd)
        dist = np.where(endc, np.hypot(np.maximum(-s, s - path.total), sdd - sd), dist)
        a = cov(dist - hw) * br
        if fade_start > 0: a *= np.clip((s - s_from) / fade_start, 0, 1) ** 1.5
        v[ok] = a
        self.put(v.reshape(self.h, self.w))

    def r8(self):
        return np.clip(np.round(self.img * 255), 0, 255).astype(np.uint8)


def pack(img):
    """An R8 image as stored in the scale file: zlib, base64."""
    return base64.b64encode(zlib.compress(img.tobytes(), 9)).decode()


# BMW's M view, measured on the M5 photo rectified to the layer (Dec 14 2026): the line ~2 px bright, an outer line
# ~6 px outside it, dimmer; short square marks; the numbered marks a small notch (a tent, its tip ~7.5 px in) with a
# soft line from its tip towards the number, fading; the top end a notch too
LINE_HW, OUTER_SD, OUTER_HW, OUTER_BR = 1.2, -6.0, 0.6, 0.42
MINOR_IN, MINOR_LEN, MINOR_HW, MINOR_BR = 0.6, 6.5, 0.85, 0.95
TENT_HALF, TENT_DEPTH, TENT_HW = 3.8, 6.8, 1.2
LONG_HW, LONG_BR, LONG_GLOW = 0.95, 0.62, 0.14
START_FADE = 40.0          # the line fades in from its start by the middle (as before)


def draw_scale(cv, path, marks, minor, last_at_end=True, band=False):
    """marks: [(s, end point or None)] for the numbered marks; minor: [s] for the small ones."""
    if band:
        cv.along(path, OUTER_SD, 1.6, 1.0, START_FADE)
        return
    cv.along(path, 0.0, LINE_HW, 1.0, START_FADE)
    cv.along(path, OUTER_SD, OUTER_HW, OUTER_BR, START_FADE)
    for s in minor:
        (x, y), (nx, ny), _ = path.at(s)
        cv.seg((x + nx * MINOR_IN, y + ny * MINOR_IN), (x + nx * MINOR_LEN, y + ny * MINOR_LEN), MINOR_HW, MINOR_BR)
    for k, (s, end) in enumerate(marks):
        if last_at_end and k == len(marks) - 1: s = min(s, path.total - TENT_HALF)
        (x, y), (nx, ny), (tx, ty) = path.at(s)
        tip = (x + nx * TENT_DEPTH, y + ny * TENT_DEPTH)
        for sg in (-1, 1):
            foot = (x + tx * TENT_HALF * sg, y + ty * TENT_HALF * sg)
            cv.seg(foot, tip, TENT_HW, 1.0)
        if end is not None:      # bright by the notch, gone towards the number, with a faint glow round it
            mid = (tip[0] + (end[0] - tip[0]) * 0.7, tip[1] + (end[1] - tip[1]) * 0.7)
            cv.seg(tip, mid, LONG_HW, LONG_BR, LONG_HW * 0.8, 0.12)
            cv.seg(mid, end, LONG_HW * 0.8, 0.12, LONG_HW * 0.7, 0.0)
            cv.seg(tip, mid, 2.6, LONG_GLOW, 2.0, 0.0, pad=8)


def needle_axis(path, s, end):
    """The needle at a value: (point where it crosses the line, unit direction inwards): on the axis of the mark's soft
    line (from its notch's tip to its end), backed out to the line."""
    (x, y), (nx, ny), _ = path.at(s)
    tip = (x + nx * TENT_DEPTH, y + ny * TENT_DEPTH)
    dx, dy = end[0] - tip[0], end[1] - tip[1]; L = math.hypot(dx, dy) or 1
    dx, dy = dx / L, dy / L
    back = TENT_DEPTH / max(dx * nx + dy * ny, 0.3)
    return (tip[0] - dx * back, tip[1] - dy * back), (dx, dy)


# BMW's M view corner dial (fuel; the hybrid battery mirrored): measured on the M5 photo (Dec 14 2026)
DIAL_DIR = (0.97, -0.24)        # the soft lines and the needle run right and a little up, as BMW's
DIAL_BAR = (12.0, 46.0)         # the needle: from this far in, this long


def draw_dial(cv, path, marks, minor, red_to, red=False):
    """path from the dial's bottom end (s 0, empty) up to its top end (full); marks: [(s, end or None)] notched with a
    soft line; minor: [s]; red_to: the reserve's end (s). red: draw only the reserve (the red texture)."""
    if red:
        cv.along(path.cut(red_to), 0.0, LINE_HW + 0.3, 1.0)
        return
    rest = Path(path.P[np.searchsorted(path.cum, red_to):])
    cv.along(rest, 0.0, LINE_HW, 1.0)
    cv.along(path, OUTER_SD, OUTER_HW, OUTER_BR)
    for s in minor:
        (x, y), (nx, ny), _ = path.at(s)
        cv.seg((x + nx * MINOR_IN, y + ny * MINOR_IN), (x + nx * MINOR_LEN, y + ny * MINOR_LEN), MINOR_HW, MINOR_BR)
    for s, end in marks:
        s = min(s, path.total - TENT_HALF)
        (x, y), (nx, ny), (tx, ty) = path.at(s)
        tip = (x + nx * TENT_DEPTH, y + ny * TENT_DEPTH)
        for sg in (-1, 1):
            cv.seg((x + tx * TENT_HALF * sg, y + ty * TENT_HALF * sg), tip, TENT_HW, 1.0)
        if end is not None:
            mid = (tip[0] + (end[0] - tip[0]) * 0.7, tip[1] + (end[1] - tip[1]) * 0.7)
            cv.seg(tip, mid, LONG_HW, LONG_BR, LONG_HW * 0.8, 0.12)
            cv.seg(mid, end, LONG_HW * 0.8, 0.12, LONG_HW * 0.7, 0.0)


def dial_needle(path, s):
    """The dial's needle at arc length s: [start x, y, dx, dy] (a bar DIAL_BAR[1] long from DIAL_BAR[0] px in)."""
    (x, y), (nx, ny), _ = path.at(s)
    return [round(x + nx * DIAL_BAR[0], 2), round(y + ny * DIAL_BAR[0], 2), DIAL_DIR[0], DIAL_DIR[1]]
