import json, math, numpy as np
from scipy.optimize import least_squares
left = json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'lc_outline_trace.json')))
top = [(x, y) for x, y in [(300,1125),(320,1111),(340,1097),(360,1084),(380,1071),(400,1059),(420,1048),(440,1039),(460,1031),(480,1024),(500,1019),(520,1014),(540,1010),(560,1006),(580,1002),(600,998),(620,995),(640,991),(660,988),(680,986),(700,982),(720,980),(740,977),(760,975),(780,972),(800,970),(820,968),(840,966),(860,964),(880,962),(900,961),(920,959),(940,957),(960,956),(980,954),(1000,952),(1020,950),(1040,948),(1060,946)] if x >= 340]
sx = (742 - 96) / (1065 - 31); sy = (636 - 64) / (1946 - 946)
D = np.array([(96 + (px - 31) * sx, 64 + (py - 946) * sy) for px, py in left + top] + [(x, 636) for x in range(330, 700, 20)])

def fillet(corners):
    pts, arcs = [list(corners[0][:2])], []
    for i in range(1, len(corners) - 1):
        (ax, ay, _), (bx, by, r), (cx, cy, _) = corners[i - 1], corners[i], corners[i + 1]
        u = ((ax - bx), (ay - by)); v = ((cx - bx), (cy - by))
        lu, lv = math.hypot(*u), math.hypot(*v)
        u = (u[0] / lu, u[1] / lu); v = (v[0] / lv, v[1] / lv)
        ang = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))
        if r <= 0 or ang > math.pi - 1e-3:
            pts.append([bx, by]); arcs.append(None); continue
        t = r / math.tan(ang / 2)
        p1 = (bx + u[0] * t, by + u[1] * t); p2 = (bx + v[0] * t, by + v[1] * t)
        bis = (u[0] + v[0], u[1] + v[1]); lb = math.hypot(*bis); bis = (bis[0] / lb, bis[1] / lb)
        d = r / math.sin(ang / 2); c = (bx + bis[0] * d, by + bis[1] * d)
        a1 = math.atan2(p1[1] - c[1], p1[0] - c[0]); a2 = math.atan2(p2[1] - c[1], p2[0] - c[0])
        sw = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
        pts.append(list(p1)); arcs.append(None)
        pts.append(list(p2)); arcs.append((c, r, sw, a1))
    pts.append(list(corners[-1][:2])); arcs.append(None)
    return pts, arcs

def sample(corners, n=12):
    pts, arcs = fillet(corners); out = []
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]; g = arcs[i]
        for k in range(n):
            h = k / n
            if g: c, r, sw, a0 = g; out.append((c[0] + r * math.cos(a0 + sw * h), c[1] + r * math.sin(a0 + sw * h)))
            else: out.append((a[0] + (b[0] - a[0]) * h, a[1] + (b[1] - a[1]) * h))
    out.append(tuple(pts[-1])); return np.array(out), pts, arcs

def corners_of(p):
    bx, br, mx, my, mr, lx, ly, lr, ux, uy, ur = p
    return [(752, 636, 0), (bx, 636, br), (mx, my, mr), (lx, ly, lr), (ux, uy, ur), (742, 64, 0)]

def valid(cs):
    pts, arcs = fillet(cs)
    # tangents must not overrun: consecutive points along the path should progress
    for i in range(len(pts) - 1):
        if math.hypot(pts[i+1][0]-pts[i][0], pts[i+1][1]-pts[i][1]) < 0 : return False
    return True

def resid(p):
    cs = corners_of(p)
    S, pts, arcs = sample(cs, 30)
    # straight pieces between fillets must have non-negative length in the right direction
    pen = []
    for i in range(1, len(pts) - 2, 1):
        if arcs[i] is None and i > 0 and arcs[i-1] is not None and arcs[i+1] is not None: pass
    d = np.sqrt(((D[:, None, :] - S[None, :, :]) ** 2).sum(-1)).min(1)
    # reverse: path points near the data (no loops)
    d2 = np.sqrt(((S[:, None, :] - D[None, :, :]) ** 2).sum(-1)).min(1)
    return np.concatenate([d, 0.3 * d2])

p0 = [300, 60, 164, 498, 300, 96, 346, 150, 250, 122, 360]
lo = [200, 10, 100, 400, 20, 60, 280, 20, 150, 60, 50]; hi = [420, 200, 260, 620, 1500, 140, 420, 400, 400, 200, 900]
r = least_squares(resid, p0, bounds=(lo, hi))
p = r.x; print('rms', np.sqrt((resid(p)[:len(D)] ** 2).mean()), 'max', resid(p)[:len(D)].max())
print([round(v, 1) for v in p])
cs = corners_of(p)
pts, arcs = fillet(cs); print(len(pts) + 3, 'points with the step')
json.dump({'D': D.tolist(), 'p': p.tolist()}, open('/tmp/lc_fit.json', 'w'))
# current shape error
cur = [300, 60, 164, 498, 300, 96, 346, 150, 250, 122, 360]
print('current rms', np.sqrt((resid(cur)[:len(D)] ** 2).mean()), 'max', resid(cur)[:len(D)].max())
