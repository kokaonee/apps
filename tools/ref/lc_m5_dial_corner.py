"""Dec 15 2026: the corner dial's upper quarter re-traced without smoothing. BMW's line runs straight from the full end
down and out, then turns in a tight corner (~y 485..500) and runs down; the first trace (lc_m5_dial.json, smoothed)
rounded that corner off. Here: for each trace point above y 545, the brightness peak of the photo's line (rectified,
warp of the M5 photo by lc_m5_curve.json's H) along the trace's normal; the trace moved onto it, the offsets smoothed
(sigma ~4.5 px), blended back into the old trace from y 520 to 545. Writes lc_m5_dial.json's "points" anew (the old ones
kept as "points_v1").
Usage: python3 lc_m5_dial_corner.py <warp.png>"""
import json, os, sys
import cv2
import numpy as np
from scipy.ndimage import gaussian_filter1d

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, 'lc_m5_dial.json')
ref = json.load(open(P))
d = np.array(ref.get('points_v1') or ref['points'], float)
m = cv2.cvtColor(cv2.imread(sys.argv[1]), cv2.COLOR_BGR2GRAY).astype(np.float32)
m = cv2.GaussianBlur(m, (3, 3), 0.8)


def samp(x, y):
    return cv2.getRectSubPix(m, (1, 1), (float(x), float(y)))[0, 0]


T = np.gradient(d, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
N = np.c_[-T[:, 1], T[:, 0]]
off = np.zeros(len(d)); ok = np.zeros(len(d), bool)
for i, p in enumerate(d):
    if p[1] > 548: continue
    o = np.arange(-6, 6.01, 0.25)
    v = np.array([samp(*(p + N[i] * k)) for k in o])
    k = int(np.argmax(v))
    if 0 < k < len(o) - 1 and v[k] > 95:
        a, b, c = v[k - 1], v[k], v[k + 1]
        den = a - 2 * b + c
        off[i] = o[k] + (0.25 * 0.5 * (a - c) / den if den else 0); ok[i] = True
idx = np.arange(len(d))
off = np.interp(idx, idx[ok], off[ok])
w = np.clip((545 - d[:, 1]) / 25.0, 0, 1)
off = gaussian_filter1d(off, 10, mode='nearest')          # ~4.5 px: the offset, not the curve, so the old trace's
new = d + N * (off * w)[:, None]                          # smoothness stays and only the corner sharpens
ref['points_v1'] = d.round(2).tolist()
ref['points'] = new.round(2).tolist()
ref['corner_note'] = 'upper quarter re-traced on the photo, Dec 15 2026 (tools/ref/lc_m5_dial_corner.py)'
json.dump(ref, open(P, 'w'))
print('moved', np.abs(off * w).max().round(2), 'px max')

# Rebuild the upper quarter as BMW draws it: a straight run from the full end, a round corner, a straight run down,
# then the trace; the corner's radius the one that fits the photo's line best (r 12 read too hard in the car's view,
# Dec 15 2026: BMW's turn is soft).
b = new


def fit_line(sel):
    P = b[sel]; c = P.mean(0); u = np.linalg.svd(P - c)[2][0]
    if u[1] < 0: u = -u                                   # pointing down (the trace runs top to bottom)
    return c, u


c1, u1 = fit_line((b[:, 1] > 455) & (b[:, 1] < 476))
c2, u2 = fit_line((b[:, 1] > 494) & (b[:, 1] < 507))
def build(CORNER_R):
    A = np.c_[u1, -u2]; t = np.linalg.solve(A, c2 - c1); V = c1 + u1 * t[0]          # the corner's vertex
    phi = np.arccos(np.clip(u1 @ u2, -1, 1)); k = CORNER_R * np.tan(phi / 2)
    T1, T2 = V - u1 * k, V + u2 * k                                                     # where the round starts / ends
    nrm = (u2 - u1); nrm /= np.linalg.norm(nrm); C = V + nrm * CORNER_R / np.cos(phi / 2)
    a1, a2 = np.arctan2(*(T1 - C)[::-1]), np.arctan2(*(T2 - C)[::-1])
    if a2 - a1 > np.pi: a2 -= 2 * np.pi
    if a1 - a2 > np.pi: a2 += 2 * np.pi
    arc = [C + CORNER_R * np.array([np.cos(a), np.sin(a)]) for a in np.linspace(a1, a2, 24)]
    top = [T1 - u1 * s for s in np.arange(np.linalg.norm(T1 - b[0]) // 1, 0, -1.0)]    # from the trace's top down to T1
    j = int(np.argmin(np.where(b[:, 1] > T2[1] + 6, np.abs((b - T2) @ np.array([-u2[1], u2[0]])), 1e9)))
    down = [T2 + u2 * s for s in np.arange(1.0, (b[j] - T2) @ u2, 1.0)]
    pts = np.array(top + arc + down + list(b[j:]))
    return pts, V, phi


from scipy.spatial import cKDTree
sel = (b[:, 1] > 468) & (b[:, 1] < 508)
def err(r):
    pts = build(r)[0]
    return float(np.sqrt(np.mean(cKDTree(pts).query(b[sel])[0] ** 2)))
errs = {r: err(r) for r in range(6, 61, 2)}
CORNER_R = float(min(errs, key=errs.get))
print('corner radius by the photo:', CORNER_R, 'rms %.2f px' % errs[CORNER_R], {r: round(e, 2) for r, e in errs.items() if r % 6 == 0})
pts, V, phi = build(CORNER_R)
ref['points'] = pts.round(2).tolist()
ref['corner'] = {'vertex': V.round(2).tolist(), 'radius': CORNER_R, 'turn_deg': round(float(np.degrees(phi)), 1)}
json.dump(ref, open(P, 'w'))
print('corner at', V.round(1), 'turn', round(float(np.degrees(phi)), 1), 'deg, radius', CORNER_R)
