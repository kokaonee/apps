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


# BMW's M view corner dial (fuel; the hybrid battery mirrored): measured on the M5 photo rectified to the layer
# (Dec 14 2026). The line runs from the empty mark (a notch, red, at the bottom) up to the full one (the top end, a notch
# turning in); below 1/8 the line is red (the reserve) and runs on a little past empty, fading. The outer line ~7 px
# outside ends just past empty. The needle is a 6 px bar starting on an inner line 16.5 px in from the line and pointing
# right, a little up (-16.8 degrees at empty .. -4.6 at full, as the marks' soft lines); the inner line and a dark fill
# inside it are lit from empty up to the needle (the shader: the side of the needle's line towards empty).
DIAL_OUTER_SD = -7.0
DIAL_INNER, DIAL_FILL = 16.5, 26.0
DIAL_ANG = (-16.8, -4.6)
DIAL_LEN = 58.0
DIAL_SOFT = 34.0


def dial_dir(f):
    a = math.radians(DIAL_ANG[0] + (DIAL_ANG[1] - DIAL_ANG[0]) * min(max(f, 0), 1))
    return math.cos(a), math.sin(a)


def _from(path, s):
    return Path(path.P[int(np.searchsorted(path.cum, s)):])


DIAL_TENT_DEPTH, DIAL_TENT_HALF, DIAL_TENT_HW = 10.0, 3.4, 1.3   # the dial's notches: open (the line gives way), deeper
DIAL_SOFT_HW, DIAL_SOFT_BR = 1.5, 0.92
DIAL_LINE_HW, DIAL_LINE_BR = 1.05, 0.9                         # BMW's dial line a touch finer and greyer than the scale's                          # the soft lines start broad and bright (M5 photo)


def _soft(cv, tip, d, length, br=DIAL_SOFT_BR):
    end = (tip[0] + d[0] * length, tip[1] + d[1] * length)
    mid = (tip[0] + d[0] * length * 0.45, tip[1] + d[1] * length * 0.45)
    cv.seg(tip, mid, DIAL_SOFT_HW, br, 1.0, br * 0.35)
    cv.seg(mid, end, 1.0, br * 0.35, 0.6, 0.0)
    cv.seg(tip, mid, 3.0, LONG_GLOW * 1.4, 2.2, 0.0, pad=8)


def _tent(cv, path, s):
    """An open notch: legs from the line at s -/+ DIAL_TENT_HALF in to a tip (the line itself leaves the gap)."""
    (x, y), (nx, ny), (tx, ty) = path.at(s)
    tip = (x + nx * DIAL_TENT_DEPTH, y + ny * DIAL_TENT_DEPTH)
    for sg in (-1, 1):
        (bx, by), _, _ = path.at(s + sg * DIAL_TENT_HALF)
        cv.seg((bx, by), tip, DIAL_TENT_HW, 1.0)
    return tip


def _piece(path, a, b):
    return Path(path.P[int(np.searchsorted(path.cum, a)):int(np.searchsorted(path.cum, b)) + 1])


def dial_root(path, s):
    (x, y), (nx, ny), _ = path.at(s)
    return x + nx * DIAL_INNER, y + ny * DIAL_INNER


def draw_dial(box, path, s_of_f):
    """path from past the empty end (s 0) up to the full end's notch; s_of_f(f) its arc length at a level 0..1.
    Returns the dial texture (RGBA8, alpha 255: uploads premultiply): r the white lines, g the red ones, b the inner line
    and fill (the shader shows it on the needle's empty side)."""
    s0, s8, s1 = s_of_f(0), s_of_f(0.125), path.total
    W, R, F = Canvas(box), Canvas(box), Canvas(box)
    sh = s_of_f(0.5)
    W.along(_piece(path, s8 + 1.5, sh - DIAL_TENT_HALF), 0.0, DIAL_LINE_HW, DIAL_LINE_BR)
    W.along(_piece(path, sh + DIAL_TENT_HALF, s1), 0.0, DIAL_LINE_HW, DIAL_LINE_BR)
    W.along(_from(path, s0 - 5.0), DIAL_OUTER_SD, OUTER_HW, OUTER_BR)
    for f in (0.25, 0.75):
        (x, y), (nx, ny), _ = path.at(s_of_f(f))
        W.seg((x + nx * MINOR_IN, y + ny * MINOR_IN), (x + nx * MINOR_LEN, y + ny * MINOR_LEN), MINOR_HW, MINOR_BR)
    _soft(W, _tent(W, path, sh), dial_dir(0.5), DIAL_SOFT * 1.25)
    # the full end: the line turns back down and in to the notch's tip (BMW: a long leg, ~45 degrees)
    (x, y), (nx, ny), (tx, ty) = path.at(s1)
    tip = (x + nx * 10.7 - tx * 2.6, y + ny * 10.7 - ty * 2.6)
    W.seg((x, y), tip, DIAL_TENT_HW, 1.0)
    _soft(W, tip, dial_dir(1.0), DIAL_SOFT * 0.5)      # short: BMW's ends before the '1'
    # the reserve: red from 1/8 down to empty's open notch, nothing past it but a red soft line and glow
    R.along(_piece(path, s0 + DIAL_TENT_HALF, s8 - 1.5), 0.0, LINE_HW, 0.9)
    rt = _tent(R, path, s0)
    _soft(R, rt, dial_dir(0.0), DIAL_SOFT * 0.9, 0.8)
    d0 = dial_dir(0.0)
    R.seg((rt[0] + d0[0] * 2, rt[1] + d0[1] * 2 + 4), (rt[0] + d0[0] * 26, rt[1] + d0[1] * 26 + 5), 4.0, 0.16, 2.0, 0.0, pad=6)
    # the inner line: along the line DIAL_INNER px in, at empty turning out along the needle's direction there
    cs = s0 - 6.0
    (cx, cy) = dial_root(path, cs)
    d0 = dial_dir(0.0)
    tail = [(cx + d0[0] * t, cy + d0[1] * t) for t in np.arange(36.0, 0.0, -1.0)]
    k = int(np.searchsorted(path.cum, cs))
    k1 = int(np.searchsorted(path.cum, path.total - 3.0))
    inner = Path(tail + [tuple(p) for p in (path.P[k:k1] + path.N[k:k1] * DIAL_INNER)])
    Q = np.c_[F.X.ravel(), F.Y.ravel()]
    d, i = inner.tree.query(Q, distance_upper_bound=DIAL_FILL + 3)
    ok = np.isfinite(d); ii = np.where(ok, i, 0)
    rel = Q - inner.P[ii]
    sd = (rel * inner.N[ii]).sum(1); sa = inner.cum[ii] + (rel * inner.T[ii]).sum(1)
    inside = ok & (sa > 0) & (sa < inner.total)
    tailfade = np.clip(sa / 14.0, 0, 1)
    line = cov(np.abs(sd) - 0.7) * 0.5
    fill = np.where(sd > 0, 0.19 * (1 - np.clip(sd / DIAL_FILL, 0, 1) ** 2), 0)
    F.img = (np.where(inside, np.maximum(line, fill) * tailfade, 0)).reshape(F.h, F.w)
    out = np.dstack([W.r8(), R.r8(), F.r8(), np.full((F.h, F.w), 255, np.uint8)])
    return out


def dial_needle(path, s, f):
    """The dial's needle at arc length s, level f: [root x, y, dx, dy] (a bar DIAL_LEN long from the inner line)."""
    rx, ry = dial_root(path, s); dx, dy = dial_dir(f)
    return [round(rx, 2), round(ry, 2), round(dx, 4), round(dy, 4)]


# BMW's M view, the speed and rev scales (M5 photo, Dec 15 2026): a lit line TRACK_IN px inside the scale's line from 0 up
# to the needle, turning in at 0, and a grey fill inside it (the shader shows both from 0 up to the needle)
TRACK_IN, TRACK_FILL, TRACK_HW, TRACK_BR, TRACK_FILL_BR = 13.0, 30.0, 1.15, 0.92, 0.3


def draw_track(box, path, s0, s1, tail_dir):
    """The track's image (R8, 0..1) in box: path's inner line from s0 to s1, at s0 a tail along tail_dir (unit)."""
    F = Canvas(box)
    k0, k1 = int(np.searchsorted(path.cum, s0)), int(np.searchsorted(path.cum, s1))
    arc = path.P[k0:k1] + path.N[k0:k1] * TRACK_IN
    c = arc[0]
    tail = [(c[0] + tail_dir[0] * t, c[1] + tail_dir[1] * t) for t in np.arange(30.0, 0.0, -1.0)]
    inner = Path(tail + [tuple(p) for p in arc])
    Q = np.c_[F.X.ravel(), F.Y.ravel()]
    d, i = inner.tree.query(Q, distance_upper_bound=TRACK_FILL + 3)
    ok = np.isfinite(d); ii = np.where(ok, i, 0)
    rel = Q - inner.P[ii]
    sd = (rel * inner.N[ii]).sum(1); sa = inner.cum[ii] + (rel * inner.T[ii]).sum(1)
    inside = ok & (sa > 0) & (sa < inner.total)
    fade = np.clip(sa / 22.0, 0, 1) * np.clip((inner.total - sa) / 6.0, 0, 1)
    line = cov(np.abs(sd) - TRACK_HW) * TRACK_BR
    fill = np.where(sd > 0, TRACK_FILL_BR * (1 - np.clip(sd / TRACK_FILL, 0, 1)) ** 1.4, 0)
    F.img = np.where(inside, np.maximum(line, fill) * fade, 0).reshape(F.h, F.w)
    return F.r8()
