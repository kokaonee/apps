#!/usr/bin/env python3
"""Write apps/cluster_themes/hud/layouts/livecockpit.json, the Live Cockpit theme (edit this, not the JSON).

    python3 tools/gen_livecockpit.py

After BMW's Live Cockpit Professional M Performance view (angular outline, after M8 / Z4 M40i photos): the speed
scale on the left, the rev scale on the right, the digital speed and the gear each over a line, fuel in the lower left
corner. Added for this theme: the hybrid battery in the lower right corner (where BMW's PHEVs show it), and two bracket
gauges in the panels like BMW's sport displays: oil on the left, gearbox oil on the right. The Waze map opens in the
middle as an oval (mapLive). The scale outline is drawn here (CORNERS), the numbers set along it; the corner dials
come from mview.json.
"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lc_scale_art as art

HERE = os.path.dirname(os.path.abspath(__file__))
LAYOUTS = os.path.join(HERE, '..', 'apps', 'cluster_themes', 'hud', 'layouts')
FONTS = os.path.join(HERE, '..', 'apps', 'cluster_themes', 'hud', 'fonts')
W = 1920
mv = json.load(open(os.path.join(LAYOUTS, 'mview.json')))
base = mv['widgets'][0]

# the scale's line, like BMW's M Performance view (M8 / Z4 M40i photos, Nov 23 2026): straight pieces with rounded
# corners, see SHAPE / RADII below, the top running nearly level (3 degrees),
# clear of the hood (visible.js HOOD). Corners: (x, y, corner radius), from the end by the middle (a short
# raised piece, then a step down, as BMW's bottom line by the check-control area) round to the top end. Written as
# points where straight pieces and arcs meet plus "arcs" [cx, cy, r, sweep] per piece, as the shader takes it.
# The contour is 0.19.19's (SHAPE: corners with the radii it had), which the user liked; only the transitions are
# softer (RADII). A wider fillet alone would cut each corner and pull the line towards the middle, so each corner point
# moves outwards along its bisector until the wider arc's apex sits where 0.19.19's apex was (solve_corners).
# Dec 3 2026: the outline after photos of BMW's own view (user): the top nearly level, then one wide sweep down to the
# outermost point at about 120 km/h, from there a straight slant down to a rounded corner and the bottom line (no
# upright side any more). Corners traced from the photo and scaled to this layout (scale top y 64, bottom y 636, the
# outermost point x 104). SHAPE's radii equal RADII here, so solve_corners leaves the corners where they are.
# Dec 3 2026, second pass: fitted to the outer line traced from the user's photo of BMW's view (least squares over the
# corners and radii, the photo scaled so its top end, outermost point and bottom line meet ours; rms 3 px).
# Dec 14 2026 (BMW's M view, the user's M5 press photo): the line itself is BMW's curve now (tools/ref/lc_m5_curve.json,
# EXACT below), drawn into the scale art; SHAPE is only the shader's approximation of it (glow, trail, the rev band's
# extent): fitted to that curve (rms 3 px).
SHAPE = [(842, 619, 0), (776, 619, 20), (752, 636, 20), (264.9, 636, 113), (158.4, 509.6, 520), (74.2, 338.0, 104),
         (272.9, 113.1, 482), (742.5, 70.1, 0)]
RADII = [0, 20, 20, 113, 520, 104, 482, 0]
KEEP_Y = {1, 2, 3}       # the corners of the bottom lines stay at their height (level lines)

# The two diagonal sides (30-120 and 150-210 km/h; the rev scale is the mirror) bow outwards a little (user, Nov 23
# 2026): a corner in each side's middle, BOW px out, with a wide fillet over the middle part of the side. The shader
# takes 16 points: the two small corners of the step by the middle go sharp (radius 0) to make room.
BOW = 0   # Dec 3 2026: off, BMW's slant is straight (bowed() then leaves the corners as they are)


def _tangent(prev, b, nxt, r):
    """How far a corner's fillet reaches along its sides."""
    if r <= 0: return 0
    u = _unit(prev[0] - b[0], prev[1] - b[1]); v = _unit(nxt[0] - b[0], nxt[1] - b[1])
    ang = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))
    return r / math.tan(ang / 2)


def bowed(corners):
    """The solved corners with a gentle outward bow in the middle of the two diagonal sides (after (x, 636) and after
    the outer bend's upper corner); its fillet spans 70 % of the straight part the side's end fillets leave free."""
    if BOW <= 0: return list(corners)
    c = [list(x) for x in corners]
    c[1][2] = c[2][2] = 0
    for a in (5, 3):
        p0, p1 = c[a], c[a + 1]
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        t0, t1 = _tangent(c[a - 1], p0, p1, p0[2]), _tangent(p0, p1, c[a + 2], p1[2])
        s = (t0 + L - t1) / 2                                      # the middle of the straight part left between
        free = (L - t1 - t0) / 2
        nx, ny = (p1[1] - p0[1]) / L, -(p1[0] - p0[0]) / L         # outwards
        mid = (p0[0] + (p1[0] - p0[0]) * s / L + nx * BOW, p0[1] + (p1[1] - p0[1]) * s / L + ny * BOW)
        half = (math.atan2(BOW, s) + math.atan2(BOW, L - s)) / 2   # half the bend at the bow, roughly
        r = round(0.7 * free / math.tan(half))
        c.insert(a + 1, [round(mid[0], 2), round(mid[1], 2), r])
    return [tuple(x) for x in c]




def _unit(x, y):
    l = math.hypot(x, y); return (x / l, y / l)


def _apex(prev, b, nxt, r):
    """The arc's apex (its point on the bisector) of a corner b with radius r, and the bisector (pointing inwards)."""
    u = _unit(prev[0] - b[0], prev[1] - b[1]); v = _unit(nxt[0] - b[0], nxt[1] - b[1])
    ang = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))
    bis = _unit(u[0] + v[0], u[1] + v[1])
    d = r / math.sin(ang / 2) - r if r > 0 else 0
    return (b[0] + bis[0] * d, b[1] + bis[1] * d), bis


def solve_corners(shape, radii, rounds=40):
    pts = [list(c[:2]) for c in shape]
    want = [None] + [_apex(shape[i - 1], shape[i], shape[i + 1], shape[i][2])[0] if shape[i][2] < 1000 else None
                     for i in range(1, len(shape) - 1)] + [None]
    for _ in range(rounds):
        for i in range(1, len(pts) - 1):
            if radii[i] <= 0 or shape[i][2] >= 1000: continue      # sharp, or a side's gentle bow: stays put
            a, bis = _apex(pts[i - 1], pts[i], pts[i + 1], radii[i])
            ex, ey = want[i][0] - a[0], want[i][1] - a[1]
            k = ex * bis[0] + ey * bis[1]                     # the error along the bisector
            if i in KEEP_Y:                                    # a corner on the level bottom line: along it only
                pts[i][0] += k / bis[0] if abs(bis[0]) > 0.2 else 0
            else:
                pts[i][0] += bis[0] * k; pts[i][1] += bis[1] * k
    return [(round(p[0], 2), round(p[1], 2), r) for p, r in zip(pts, radii)]


CORNERS = bowed(solve_corners(SHAPE, RADII))
START_X = CORNERS[0][0]


def fillet(corners):
    pts, arcs = [list(corners[0][:2])], []
    for i in range(1, len(corners) - 1):
        (ax, ay, _), (bx, by, r), (cx, cy, _) = corners[i - 1], corners[i], corners[i + 1]
        u = ((ax - bx), (ay - by)); v = ((cx - bx), (cy - by))
        lu, lv = math.hypot(*u), math.hypot(*v)
        u = (u[0] / lu, u[1] / lu); v = (v[0] / lv, v[1] / lv)
        ang = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))          # the inner angle at the corner
        if r <= 0 or ang > math.pi - 1e-3:
            pts.append([bx, by]); arcs.append([0, 0, 0, 0]); continue
        t = r / math.tan(ang / 2)                                           # corner to the tangent points
        p1 = (bx + u[0] * t, by + u[1] * t); p2 = (bx + v[0] * t, by + v[1] * t)
        bis = (u[0] + v[0], u[1] + v[1]); lb = math.hypot(*bis); bis = (bis[0] / lb, bis[1] / lb)
        d = r / math.sin(ang / 2)
        c = (bx + bis[0] * d, by + bis[1] * d)
        a1 = math.atan2(p1[1] - c[1], p1[0] - c[0]); a2 = math.atan2(p2[1] - c[1], p2[0] - c[0])
        sw = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi                  # the short way round
        pts.append([round(p1[0], 2), round(p1[1], 2)]); arcs.append([0, 0, 0, 0])         # the straight piece to it
        pts.append([round(p2[0], 2), round(p2[1], 2)]); arcs.append([round(c[0], 3), round(c[1], 3), r, round(sw, 6)])
    pts.append(list(corners[-1][:2])); arcs.append([0, 0, 0, 0])
    return pts, arcs


new_path, new_arcs = fillet(CORNERS)
assert len(new_path) <= 16, 'the shader takes 16 points'


def pieces():
    """(length, point at h 0..1, unit tangent at h) of each piece."""
    out = []
    for i, g in enumerate(new_arcs):
        a, b = new_path[i], new_path[i + 1]
        if g[2]:
            c, r, sw = (g[0], g[1]), g[2], g[3]
            a0 = math.atan2(a[1] - c[1], a[0] - c[0])
            pt = lambda h, c=c, r=r, sw=sw, a0=a0: (c[0] + r * math.cos(a0 + sw * h), c[1] + r * math.sin(a0 + sw * h))
            tg = lambda h, sw=sw, a0=a0: (-math.sin(a0 + sw * h) * math.copysign(1, sw), math.cos(a0 + sw * h) * math.copysign(1, sw))
            out.append((abs(r * sw), pt, tg))
        else:
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            out.append((L, lambda h, a=a, b=b: (a[0] + (b[0] - a[0]) * h, a[1] + (b[1] - a[1]) * h),
                        lambda h, a=a, b=b, L=L: ((b[0] - a[0]) / L, (b[1] - a[1]) / L)))
    return out


PIECES = pieces()
TOTAL = sum(p[0] for p in PIECES)


def at_a(s):
    """The shader's approximation: the point and the inward normal (into the scale) at arc length s."""
    for L, pt, tg in PIECES:
        if s <= L or L == PIECES[-1][0] and pt is PIECES[-1][1]:
            h = max(0, min(1, s / L)); t = tg(h)
            return pt(h), (-t[1], t[0])      # the shader's sd > 0 side: d.y * t.x - d.x * t.y > 0
        s -= L
    return PIECES[-1][1](1), (0, 1)


def s_at_x_a(x, y):
    """The shader's approximation: arc length of the line's point nearest (x, y)."""
    best, bs, s0 = 1e9, 0, 0
    for L, pt, _ in PIECES:
        for k in range(201):
            q = pt(k / 200); dd = math.hypot(q[0] - x, q[1] - y)
            if dd < best: best, bs = dd, s0 + L * k / 200
        s0 += L
    return bs


# BMW's line exactly: the step by the middle (the approximation's first pieces, down to the bottom line), then the
# traced curve; cut at the 330 km/h mark below
_ref = json.load(open(os.path.join(HERE, 'ref', 'lc_m5_curve.json')))
_step = []
for L, pt, tg in PIECES[:4]:
    for k in range(max(2, int(L * 2))):
        _step.append(pt(k / max(2, int(L * 2))))
EXACT = art.Path(_step + _ref['points'])


def at(s):
    """The point and the inward normal (into the scale) at arc length s of BMW's line."""
    p, n, _ = EXACT.at(s)
    return p, n


def s_at_x(x, y):
    """Arc length of BMW's line's point nearest (x, y)."""
    return EXACT.s_of(x, y)


# 0 on the bottom line at x 520 (30 then still on it, as BMW's; the marks miss the corners), the top mark (330 km/h, 200 mph, 8000 rpm) 30 px before the end (clear of the line's fade)
# Dec 3 2026 (BMW's own view): 120 km/h (60 mph) at the outermost point, so the numbers sit where BMW's do; 0 follows
def _outermost():
    best, bs, s0 = 1e9, 0, 0
    for L, pt, _ in PIECES:
        for k in range(401):
            q = pt(k / 400)
            if q[0] < best: best, bs = q[0], s0 + L * k / 400
        s0 += L
    return bs
# two rates (the shader's u_knot): 0 on the bottom line at x 405 (photo), 120 km/h at the outermost point, 330 30 px before the end
KNOT = 120 / 330
_s1 = TOTAL - 30
scale = [round(s_at_x_a(405, 636), 1), round(_s1, 1), round(_outermost(), 1), KNOT]


# Dec 3 2026: BMW's numbered marks traced from the user's photo laid over this layout (the photo scaled as the outline,
# tools/ref): for 0, 30 .. 330 km/h the mark's point on the line and its inner end (layout px, left half). The scale follows
# them (the shader's u_sk / u_tv): values in between evenly, each mark's slant and length as BMW's (long on the sides, short
# along the top, where the numbers sit close to the line); the rev scale and mph use the same table by fraction.
# re-measured (Dec 3 2026, 19:45) on a 4-5x grid of the warped photo: the centre of each mark's stub (where it hangs off
# the line; the scale position) and where its thin line ends (just short of the number; at 0 the needle's direction,
# BMW has only the stub there; at 330 only the stub)
OEM_MARKS = [((402, 635), (465, 604)), ((281, 623), (350, 596)), ((200, 547), (268, 523)), ((144, 455), (208, 446)),
             ((103, 357), (170, 357)), ((153, 269), (218, 280)), ((227, 201), (290, 216)), ((315, 145), (352, 164)),
             ((420, 109), (456, 134)), ((525, 97), (553, 117)), ((633, 83), (660, 108)), ((740, 75), (740, 84))]
# and where BMW's numbers sit (their centres, same photo): along the marks on the sides, beside them along the top
OEM_LABELS = [(473, 580), (365, 582), (297, 519), (239, 435), (203, 355), (252, 278), (323, 221), (387, 173), (470, 149),
              (561, 131), (652, 125), (737, 117)]
LABEL_VEC = [(lx - e[0], ly - e[1]) for (lx, ly), (b, e) in zip(OEM_LABELS, OEM_MARKS)]
EXACT = EXACT.cut(EXACT.s_of(*OEM_MARKS[-1][0]))       # the line ends at the 330 mark (its notch at the end)
SCALE_TABLE = [round(s_at_x(*b), 1) for b, e in OEM_MARKS]
SCALE_TABLE_A = [round(s_at_x_a(*b), 1) for b, e in OEM_MARKS]      # the same marks on the shader's approximation
TICK_VEC = []
for (b, e), sk in zip(OEM_MARKS, SCALE_TABLE):
    (px, py), _ = at(sk)
    TICK_VEC.append([round(e[0] - px, 1), round(e[1] - py, 1)])
scale = [SCALE_TABLE_A[0], SCALE_TABLE_A[-1], 0, 0]


def scale_s(f):
    """Arc length of the scale's fraction f (0..1), along the traced table."""
    x = min(max(f, 0), 1) * (len(SCALE_TABLE) - 1); i = min(int(x), len(SCALE_TABLE) - 2)
    return SCALE_TABLE[i] + (SCALE_TABLE[i + 1] - SCALE_TABLE[i]) * (x - i)


def label_vec(f):
    x = min(max(f, 0), 1) * (len(LABEL_VEC) - 1); i = min(int(x), len(LABEL_VEC) - 2); h = x - i
    return LABEL_VEC[i][0] + (LABEL_VEC[i + 1][0] - LABEL_VEC[i][0]) * h, LABEL_VEC[i][1] + (LABEL_VEC[i + 1][1] - LABEL_VEC[i][1]) * h


def tick_vec(f):
    x = min(max(f, 0), 1) * (len(TICK_VEC) - 1); i = min(int(x), len(TICK_VEC) - 2); h = x - i
    return [TICK_VEC[i][0] + (TICK_VEC[i + 1][0] - TICK_VEC[i][0]) * h, TICK_VEC[i][1] + (TICK_VEC[i + 1][1] - TICK_VEC[i][1]) * h]

# the marks and numbers lean towards the middle instead of standing square off the line, as BMW's (photo, Dec 3 2026:
# square only at 120 km/h, where the line is upright; above it they slant down-right, below it up-right): the direction
# is the inward normal plus TICK_LEAN of +x (fits the photo's marks at 270, 240, 150, 90, 60 and 30 within a few degrees)
TICK_LEAN = 0.35

BAR = [22, 18, 202, 292]          # inner bracket gauges: offset inside the chevron edge, width, top y, bottom y
BAR2 = [110, 18]                  # outer ones: offset, width (same top and bottom)
PANEL = [[790, 30], [530, 398], [650, 640], 34]
# the map window's top and bottom: flush with the grey panels, which start PANEL[3] px inside the line (y 64 / 636)
HOLE_T, HOLE_B = 64 + PANEL[3], 636 - PANEL[3]


# the chevron's tip rounded over PANEL_ROUND px of x (the shader's edgeX: a smooth max of the two straight edges), as the
# panel edge of BMW's own view curves round the middle (photos, Dec 3 2026)
PANEL_ROUND = 140


def chevron_x(y):
    (tx, ty), (mx, my), (bx, by) = PANEL[0], PANEL[1], PANEL[2]
    e1 = tx + (mx - tx) * (y - ty) / (my - ty)
    e2 = mx + (bx - mx) * (y - my) / (by - my)
    hk = max(PANEL_ROUND - abs(e1 - e2), 0) / PANEL_ROUND
    return max(e1, e2) + hk * hk * PANEL_ROUND * 0.25


# the scale art and the needles' axis (lc_scale_art), drawn from BMW's line, the marks' table and the marks' ends
def _marks(n, steps):
    """(numbered marks [(s, end or None)], minor marks [s]) for n numbers apart, steps each."""
    big, small = [], []
    for j in range(n * steps + 1):
        f = j / (n * steps); s = scale_s(f)
        if j % steps: small.append(s); continue
        k = j // steps
        (x, y), _ = at(s); tv = tick_vec(f)
        big.append((s, None if k in (0, n) else (x + tv[0], y + tv[1])))
    return big, small


_xs = EXACT.P[:, 0]; _ys = EXACT.P[:, 1]
ART_BOX = [int(_xs.min()) - 12, int(_ys.min()) - 12, 0, 0]
ART_BOX[2] = int(math.ceil(_xs.max())) + 14 - ART_BOX[0]; ART_BOX[3] = min(660, int(math.ceil(_ys.max())) + 12) - ART_BOX[1]
ART = {}
for name, (n, steps) in (('kmh', (11, 3)), ('mph', (10, 2)), ('rpm', (8, 2))):
    cv = art.Canvas(ART_BOX); art.draw_scale(cv, EXACT, *_marks(n, steps)); ART[name] = art.pack(cv.r8())
cv = art.Canvas(ART_BOX); art.draw_scale(cv, EXACT, [], [], band=True); ART['band'] = art.pack(cv.r8())
# the lit track and grey fill from 0 up to the needle (both scales: the rev one is the speed one mirrored); at 0 it turns
# in, half along the line back, half inwards
_p0, _n0, _t0 = EXACT.at(scale_s(0))
_td = np.array([-_t0[0] + _n0[0] * 0.5, -_t0[1] + _n0[1] * 0.5]); _td /= np.linalg.norm(_td)
ART['track'] = art.pack(art.draw_track(ART_BOX, EXACT, scale_s(0), scale_s(1), _td))
ART['trackZero'] = [round(v, 1) for v in _p0]
# the corner dial (fuel; the battery mirrored), BMW's M view: its line from past empty (the bottom) up to the full end's
# notch (the top); see lc_scale_art.draw_dial
_dial = json.load(open(os.path.join(HERE, 'ref', 'lc_m5_dial.json')))['points'][::-1]
DIAL = art.Path([[180.0, 638.6]] + _dial + [[35.5, 448.8]])
# round the bend into the level bottom (the trace ends ~19 degrees steep there) so the inner line 16.5 px in stays smooth
import numpy as np
from scipy.ndimage import gaussian_filter1d
_w = np.clip((DIAL.P[:, 0] - 92.0) / 12.0, 0, 1)[:, None] * (DIAL.P[:, 1] > 560)[:, None]
DIAL = art.Path(DIAL.P * (1 - _w) + gaussian_filter1d(DIAL.P, 14, axis=0, mode='nearest') * _w)
DIAL_LABELS = {'1': (69.5, 470), '1/2': (102, 543), '0': (157, 597)}        # their centres (photo; '1' set off by our
                                                                              # wider 1's half, Dec 15 2026)
# the battery dial's numbers where BMW sets the right corner dial's (the M5's oil gauge, measured Dec 15 2026; screen
# px): the three-figure top one lower and further in than a mirrored '1' would sit, clear of the line and the end notch
SOC_LABELS = {'100': (1838, 481.5), '50': (1816, 544.5), '0': (1763.5, 597.5)}
_dq = [DIAL.s_of(153.5, 638.6), DIAL.s_of(88, 624), DIAL.s_of(45, 573), DIAL.s_of(14, 510), DIAL.total]   # 0, 1/4 .. 1


def dial_s(f):
    x = min(max(f, 0), 1) * 4; i = min(int(x), 3)
    return _dq[i] + (_dq[i + 1] - _dq[i]) * (x - i)


DIAL_BOX = [0, 436, 220, 214]
ART['dial'] = art.pack(art.draw_dial(DIAL_BOX, DIAL, dial_s))
ART['dialBox'] = DIAL_BOX
DIAL_LUT = [art.dial_needle(DIAL, dial_s(j / 40), j / 40) for j in range(41)]
NEEDLE_LUT = []
for j in range(241):
    f = j / 240; s = scale_s(f); (x, y), _ = at(s); tv = tick_vec(f)
    (bx, by), (dx, dy) = art.needle_axis(EXACT, s, (x + tv[0], y + tv[1]))
    NEEDLE_LUT.append([round(bx, 2), round(by, 2), round(dx, 4), round(dy, 4), round(s_at_x_a(x, y), 1)])
SCALES = os.path.join(HERE, '..', 'apps', 'cluster_themes', 'hud', 'scales')
os.makedirs(SCALES, exist_ok=True)
with open(os.path.join(SCALES, 'livecockpit.json'), 'w') as f:
    json.dump(dict(_about='Live Cockpit scale art (R8, zlib + base64, left frame; the rev scale is drawn mirrored), '
                   'from tools/gen_livecockpit.py / lc_scale_art.py.', box=ART_BOX, **ART), f)
    f.write('\n')


def mirror(w):
    w = dict(w)
    w['x'] = W - w['x'] - w['w']
    if w.get('align') == 'left': w['align'] = 'right'
    elif w.get('align') == 'right': w['align'] = 'left'
    return w


widgets = [{
    'id': 'lcp', 'type': 'lcp', 'class': 'content', 'z': 1, 'x': 0, 'y': 0, 'w': W, 'h': 660,
    'path': new_path, 'arcs': new_arcs, 'scale': scale,
    'dial': base['dial'], 'dialAng': base['dialAng'],
    # the lines under the speed and under the gear at one height (M Performance view: both figures stand on them)
    'line': [296, 700, 410, START_X],        # under the speed; no bottom line beyond the scale's own
    'lineR': [296, 690, 410],                # under the gear (left frame, mirrored)
    'bar': BAR, 'bar2': BAR2,
    # BMW's M view: black inside, no grey panels (their chevron edges still place the bracket gauges and the map window)
    'panel': PANEL[:3] + [0],
    # the scale art (lines, marks: hud/scales/livecockpit.json), the marks' table on the shader's approximation (glow,
    # trail, rev band) and the needles' axis per 1/240 of the scale (hud.js lcpNeedle)
    'art': 'livecockpit', 'scaleTable': SCALE_TABLE_A, 'needle': NEEDLE_LUT, 'dialNeedle': DIAL_LUT,
    # the map window: the whole middle between the panels' chevron edges, faded at the edges (BMW's own map view)
    'hole': [500, HOLE_T, 920, HOLE_B - HOLE_T], 'holeWhen': 'mapUp', 'holeInset': 0, 'holeChevron': 45, 'panelRound': PANEL_ROUND,
}]

# the scale art over the lcp layer (shaders.js LCPART), a layer a side; the static numbers ("inArt": l / r) are drawn
# into its image by hud.js instead of image sheets (Dec 18 2026: the sheets were 4.9 MB of RGBA to send at each build,
# the layout took seconds to come up): BMW's line, marks and soft lines, the corner
# dial, the needles (Dec 14 2026: the KOMBI restarts with any texture lookup in the big lcp layer; small layers with one
# image and a short shader, as the glyph layers, run)
ART_LAYER = [0, 50, 860, 600]
_end = [round(v, 1) for v in EXACT.at(EXACT.total)[0]]
for side, x in (('l', ART_LAYER[0]), ('r', W - ART_LAYER[0] - ART_LAYER[2])):
    widgets.append({'id': 'lcp_art_' + side, 'type': 'lcpart', 'class': 'content', 'z': 2, 'x': x, 'y': ART_LAYER[1],
                    'w': ART_LAYER[2], 'h': ART_LAYER[3], 'art': 'livecockpit', 'side': side, 'lcp': 'lcp',
                    'artBox': ART_LAYER[:2], 'scaleEnd': _end, 'conn': 1})

# the scale numbers along the line, at their marks, set inwards past the long mark (30 px) by their own half size in
# the direction of the line's normal (wide numbers sit further in on the steep sides)


# where BMW sets the numbers from their marks (M5 photo, Dec 15 2026): each M5 number's centre as an offset from its mark
# on the line, along the line (t) and in (n); the km/h numbers take the mph ones' offsets at their place on the scale
_m5l = json.load(open(os.path.join(HERE, 'ref', 'lc_m5_labels.json')))


def _frame(f):
    p, n, t = EXACT.at(scale_s(f))
    return p, n, t


def _offsets(centres, mirror):
    out = []
    for k, c in enumerate(centres):
        f = k / (len(centres) - 1)
        (x, y), (nx, ny), (tx, ty) = _frame(f)
        cx, cy = (W - c[0] if mirror else c[0]), c[1]
        out.append((f, (cx - x) * tx + (cy - y) * ty, (cx - x) * nx + (cy - y) * ny))
    return out


M5_OFF = {'speed': _offsets(_m5l['mph'], False), 'rpm': _offsets(_m5l['rpm'], True)}


def _off_at(table, f):
    fs = [o[0] for o in table]
    return float(np.interp(f, fs, [o[1] for o in table])), float(np.interp(f, fs, [o[2] for o in table]))


def numbers(prefix, labels, toggle=None, right=False):
    out = []
    n = len(labels) - 1
    font = 'l_rpm' if right else 'l_scale'
    m = json.load(open(os.path.join(FONTS, font + '.json'))); m = m.get('metrics', m)
    ch = m['cellHeight']
    for k, t in enumerate(labels):
        f = k / n
        (x, y), (nx, ny), (tx, ty) = _frame(f)
        ot, on = _off_at(M5_OFF['rpm' if right else 'speed'], f)
        cx, cy = x + tx * ot + nx * on, y + ty * ot + ny * on
        if right: cx = W - cx
        w = dict(id='%s%d' % (prefix, k), type='text', z=5, x=int(round(cx - 55)), y=int(round(cy - ch / 2)), w=110, h=ch,
                 text=t, font=font, color='fg', align='center', inArt='r' if right else 'l')
        if toggle: w['toggle'] = toggle
        if right: w['conn'] = 1      # the rev numbers on the second connection: the first keeps under 8 layers with
        out.append(w)                # small sheets (else the planner packs big sheets, past the 16 MiB pixel memory)
    return out


widgets += numbers('spd_km', [str(v) for v in range(0, 331, 30)], '!units=us')
widgets += numbers('spd_us', [str(v) for v in range(0, 201, 20)], 'units=us')
widgets += numbers('rpm', [str(v) for v in range(0, 9)], right=True)

T = lambda id, x, y, w, h, text, font, color='fg', align='left', **k: dict(id=id, type='text', z=5, x=x, y=y, w=w, h=h, text=text, font=font, color=color, align=align, **k)


def cell(font, chars):
    """An atext cell for these characters of a font: (width, height), as hud.js _atlas makes it."""
    m = json.load(open(os.path.join(FONTS, font + '.json')))
    m = m.get('metrics', m)
    return int(math.ceil(max(m['glyphs'][c]['advance'] for c in chars + ' ' if c in m['glyphs']))) + 2, m['cellHeight']


def A(id, right, y, cells, text, font, chars, align='right', z=5, color='fg', **k):
    """GPU atlas text (atext), "cells" wide, its right edge at "right" (left edge for align left)."""
    cw, ch = cell(font, chars)
    w = cells * cw
    x = right - w if align == 'right' else right
    return dict(id=id, type='atext', z=z, x=int(round(x)), y=y, w=w, h=ch, cells=cells, text=text, font=font,
                chars=chars, color=color, align=align, rate=100, **k)


DIG = '0123456789-.'

widgets += [
    # the speed under the line, the unit beside it (BMW's standard view)
    # speed and gear (checked on every 50 ms tick: rate 1) drawn by the GPU from a glyph atlas (atext): a new value is one uniform message like the needles,
    # no pixel upload, so they keep up with the needles (CPU text lagged on the car). Cells: the font's widest advance
    # + 2 (s_speed 82 x 68, s_gear 87 x 65 with just their characters), right edge / centre where the text widgets had them
    dict(A('speed', 626, 404 - cell('l_speed', '0123456789-')[1], 3, '{{speed}}', 'l_speed', '0123456789-'), rate=1),
    T('speed_unit', 634, 374, 100, 29, '{{u:speedLc}}', 'lc_unit', 'dim'),   # beside the figure's foot
    # the gear over the right line, the drive mode under it
    dict(A('gear', 1350 - cell('l_gear', 'PRND0123456789-')[0] / 2, 402 - cell('l_gear', 'PRND0123456789-')[1], 1, '{{gearnum}}', 'l_gear', 'PRND0123456789-', align='left'), align='center', rate=1, hotWhen='now'),
    T('mode', 1230, 424, 300, 29, '{{mode}}', 'lc_label', 'dim', 'center'),
    # under the speed line: cruise control / limiter and its set speed ("CC 120", "LIM 120"); under the drive mode:
    # AUTO H (green while it holds the car). Empty while off.
    T('cruise', 380, 424, 246, 29, '{{cruise}}', 'lc_label', 'fg', 'center', colorFrom='cruise'),
    T('autoh', 1310, 462, 140, 29, '{{autoH}}', 'lc_label', 'fg', 'center', colorFrom='autoH', conn=1),
    T('rpm_unit', 1170, 586, 220, 29, '1/min x 1000', 'lc_unit', 'dim', 'center', conn=1),
    T('scale_unit', 570, 586, 140, 29, '{{u:speedLc}}', 'lc_unit', 'dim', 'center'),
    T('badge', 810, 70, 300, 29, '{{badge}}', 'lc_unit', 'dim', 'center'),
]

# the bracket gauges, left to right: coolant, oil | gearbox (EGS), consumption; the value centred over the top, the name
# under the bottom (the right ones mirrored). The offsets are across the chevron edge, so along x they grow by the slope.
(tx, ty), (mx, my) = PANEL[0], PANEL[1]
def along(y):
    """x per px across the chevron edge at height y (its slope there: the tip is rounded)."""
    return math.hypot(1, (chevron_x(y + 1) - chevron_x(y - 1)) / 2)


def bar_x(y, off, wd):
    return chevron_x(y) - (off + wd / 2) * along(y)


def gauge(id, off, wd, value, label, unit, cells=3, flip=False):
    # the value by the GPU (atext, right-aligned up to the gauge's top), the unit beside it (still text: it never
    # changes), the name under the bottom; mirrored for the right panel
    vx, lx = bar_x(BAR[2], off, wd), bar_x(BAR[3], off, wd)
    if flip: vx, lx = W - vx, W - lx
    cw = cell('k_lab', DIG)[0]
    split = vx + (4 if unit else cells * cw / 2)
    # (conn 2: the panel readouts get a connection of their own, cluster-render draws 8 layers per connection)
    out = [A(id + '_val', split, BAR[2] - 34, cells, value, 'k_lab', DIG, conn=2, prop=True),
           T(id + '_lab', round(lx - 60), BAR[3] + 4, 120, 32, label, 'k_lab', 'dim', 'center')]
    if unit: out.append(T(id + '_unit', round(split + 4), BAR[2] - 34, 40, 32, unit, 'k_lab', 'fg', 'left'))
    return out


widgets += gauge('cool', BAR2[0], BAR2[1], '{{coolant}}', 'Coolant', '{{u:temp}}') + gauge('oil', BAR[0], BAR[1], '{{oil}}', 'Oil', '{{u:temp}}')
widgets += gauge('gear', BAR[0], BAR[1], '{{gearT}}', 'EGS', '{{u:temp}}', flip=True) + gauge('cons', BAR2[0], BAR2[1], '{{cons}}', 'Mileage', None, cells=4, flip=True)
# the drive's average consumption, centred in height beside the consumption gauge (right of it; the user preferred it
# there to under the gauge's name, Dec 3 2026)
mid = (BAR[2] + BAR[3]) / 2
ax = W - bar_x(BAR[3], BAR2[0], BAR2[1]) + BAR2[1] * along(BAR[3]) / 2 + 20    # clear of the gauge's lower end, which leans out
widgets += [T('cons_avg_sym', round(ax), round(mid) - 30, 24, 32, 'Ø', 'k_lab', align='left'),
            A('cons_avg', round(ax) + 26, round(mid) - 30, 4, '{{consAvg}}', 'k_lab', DIG, align='left', conn=2, prop=True),
            T('cons_avg_u', round(ax), round(mid) + 4, 150, 29, '{{u:cons}}', 'lc_unit', 'dim', 'left')]

# the corner dials (BMW's M view, the lines in the scale art): fuel on the left, the hybrid battery mirrored on the right;
# their numbers where BMW's are (centres measured on the M5 photo)
for w in mv['widgets']:
    if w['id'] == 'fuel_icon':
        widgets.append(w)
oil = {w['id']: w for w in mv['widgets']}
for i, (t, tb) in enumerate((('1', '100'), ('1/2', '50'), ('0', '0'))):
    cx, cy = DIAL_LABELS[t]
    widgets.append(dict(id='fuel%d' % i, type='text', z=5, x=int(round(cx - 40)), y=int(round(cy - 13)), w=80, h=27, text=t,
                        font='l_scale', color='fg', align='center', inArt='l'))
    bx, by = SOC_LABELS[tb]
    widgets.append(dict(id='soc%d' % i, type='text', z=5, x=int(round(bx - 45)), y=int(round(by - 13)), w=90, h=27, text=tb,
                        font='l_scale', color='fg', align='center', inArt='r'))
widgets.append(dict(oil['oil_icon'], id='soc_icon', icon='battery', x=1872, y=604, w=36, h=30))
widgets += [A('soc_val', 1882, 408, 3, '{{hvSoc}}', 'k_lab', DIG, conn=2, prop=True), T('soc_unit', 1886, 408, 24, 32, '%', 'k_lab', align='left')]

# the bottom strip: range and clock on the left, outside temperature on the right; BMW's gear letter left uncovered
S = lambda id, x, y, w, h, text, font, color, align, row: dict(T(id, x, y, w, h, text, font, color, align), z=3, stripRow=row)
for w in mv['widgets']:
    if w['id'] in ('strip_cover_l', 'strip_cover_r', 'strip_out_u'):
        widgets.append(w)
# the clock, range and outside temperature by the GPU too (their units stay text)
widgets += [
    A('strip_out', 1756, 680, 4, '{{ambient}}', 'l_val', '+-0123456789.', z=3, stripRow='r', prop=True),
    A('strip_range', 266, 680, 4, '{{range}}', 'l_val', DIG, z=3, stripRow='l', prop=True),
    S('strip_range_u', 272, 676, 36, 29, '{{u:distLc}}', 'lc_unit', 'dim', 'left', 'l'),
    A('strip_time', 504, 680, 5, '{{time}}', 'l_val', '0123456789:-', z=3, stripRow='l', prop=True),
    S('strip_ampm', 510, 676, 35, 29, '{{ampmLc}}', 'lc_unit', 'dim', 'left', 'l'),
]

# the static labels and units into the art layers' images too (their colour's brightness; Dec 18 2026, see above)
STATIC_TEXT = {'speed_unit', 'scale_unit', 'rpm_unit', 'cool_lab', 'cool_unit', 'oil_lab', 'oil_unit', 'gear_lab', 'gear_unit',
               'cons_lab', 'cons_avg_sym', 'cons_avg_u', 'soc_unit'}
for w in widgets:
    if w['id'] in STATIC_TEXT and w['type'] == 'text':
        w['inArt'] = 'l' if w['x'] + w['w'] / 2 < W / 2 else 'r'

# connections (cluster-render draws 8 layers on each): the right half's text and icons on the second one, so that the
# first keeps its sheets small (else the planner packs big sheets, past the 16 MiB pixel memory)
for w in widgets:
    if w['type'] in ('text', 'icon') and 'conn' not in w and not w.get('stripRow') and w['x'] + w['w'] / 2 > W / 2:
        w['conn'] = 1

layout = {
    'schemaVersion': 2,
    'name': 'Live Cockpit',
    'theme': 'mdash',
    'mapLive': True,
    'packWaste': 3,       # far-apart texts in their own small sheets (Dec 18 2026: less to send when the layout comes up)
    '_about': "After the Live Cockpit Professional's standard view, generated by tools/gen_livecockpit.py (edit that and "
              "regenerate). One lcp effect layer draws the black backdrop, both scales (the right one mirrored: speed "
              "0..200 mph / 0..330 km/h, revs 0..8000), the dark panels, the orange-red needles with BMW's red glow and a "
              "warm trail, the red rev band, the fuel dial (left) and the hybrid battery dial (right), the coolant and oil (left) and "
              "gearbox oil and fuel consumption (right) bracket gauges with the drive's average consumption, the lines and BMW's check-control tray. Two lcpart layers over it draw the scale art, the static numbers and labels (inArt) and the needles; the changing texts are text widgets. "
              "The oval map window opens while the Waze map shows, without a rebuild (mapLive). BMW's gear letter in the "
              "bottom strip stays uncovered. Widget reference: shared/hud.js header.",
    'widgets': widgets,
}
out = os.path.join(LAYOUTS, 'livecockpit.json')
with open(out, 'w') as f:
    json.dump(layout, f, indent=2, ensure_ascii=False)
    f.write('\n')
print('wrote', out, len(widgets), 'widgets, scale', scale)
