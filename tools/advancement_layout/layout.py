"""Layout of the advancement tabs for Reliable Advancements: compact and wider than tall, with short links, so a
tab fits the screen without zooming. Each tab gets one of three layouts, by the shape of its tree:
- chain-shaped tabs (the root has few children and most advancements hang from one node further down, like
  Story's "Acquire Hardware"): a mind map centred on that node, the tree's centroid (the node whose largest
  branch is smallest). Its branches grow left and right as horizontal tidy trees, the one leading back to the
  root on the left; the distance between two levels grows where links climb steeply, so they pass clear of the
  frames next to them.
- fan-shaped tabs with many children of the root (Adventure, Husbandry): the root in the middle, its children
  on three close elliptical rings (leaves on the inner two, branches on the outer one, in the smallest rings where
  no link from the root crosses a frame), each branch growing outward as a radial tree inside its own sector,
  proportional to its leaves, the biggest on the right and left where the screen has more room.
- the other fan-shaped tabs: radial stress around the root (a radial tree refined by stress majorization, with
  extra weight on the distance from the root).
Overlapping frames are then pushed apart.
Writes config/reliable_advancements_edits/tabs.json (positions in GUI pixels: 32 per vanilla column, 27 per row)
and a preview PNG per tab.
Usage: python -I layout.py <scan.json from scan.py> <tabs.json> [preview_dir]"""
import json, math, os, sys
import numpy as np

scan, out = sys.argv[1], sys.argv[2]
preview = sys.argv[3] if len(sys.argv) > 3 else None
d = json.load(open(scan, encoding="utf-8"))
A = d["advancements"]

EDGE = 44           # target length of a parent-child link
XSTEP, ROW = 44, 30  # mind map: distance between levels, between siblings
ROOT_WEIGHT = 40    # radial stress: extra weight on the distance from the root
MIN_ARC = 34        # room for each child around its parent
ASPECT = 1.35       # radial stress: horizontal stretch
RINGS_OVER = 12     # a fan-shaped tab whose root has more children than this uses rings
RING_ASPECT = 1.6   # rings: horizontal stretch
RING_EDGE = 36      # rings: radial step between the levels of a branch
RING_GAP = 30       # rings: distance between the rings around the root
BOX = 32            # two frames (26 px) overlap if both |dx| and |dy| are below this


def adjacency(ids):
    adj = {a: [] for a in ids}
    for a in sorted(ids):
        p = A[a]["parent"]
        if p in adj:
            adj[p].append(a)
            adj[a].append(p)
    return adj


def rooted(adj, center):
    """Children of each node with the tree hung from center (links followed in both directions)."""
    kids, parent, todo = {}, {center: None}, [center]
    while todo:
        x = todo.pop(0)
        for y in adj[x]:
            if y not in parent:
                parent[y] = x
                kids.setdefault(x, []).append(y)
                todo.append(y)
    return kids


def size(kids, n):
    return 1 + sum(size(kids, c) for c in kids.get(n, []))


def subtree(kids, n):
    out, todo = set(), [n]
    while todo:
        x = todo.pop()
        out.add(x)
        todo += kids.get(x, [])
    return out


def count_leaves(kids, root):
    leaves = {}
    def count(n):
        leaves[n] = sum(count(c) for c in kids.get(n, [])) or 1
        return leaves[n]
    count(root)
    return leaves


def centroid(adj, ids):
    best, bestv = None, 1e9
    for c in sorted(ids):
        kids = rooted(adj, c)
        v = max((size(kids, k) for k in kids.get(c, [])), default=0)
        if v < bestv:
            best, bestv = c, v
    return best


# ---------- mind map: a horizontal tidy tree on each side of the centre ----------
def tidy(kids, n):
    """Lay out n's subtree growing to the right: returns {node: (depth, y)} and its contour {depth: (min, max)}."""
    cs = kids.get(n, [])
    if not cs:
        return {n: (0, 0.0)}, {0: (0.0, 0.0)}
    pos, contour, placed = {}, {}, []
    for c in cs:
        p, cont = tidy(kids, c)
        p = {k: (dd + 1, y) for k, (dd, y) in p.items()}
        cont = {dd + 1: v for dd, v in cont.items()}
        # Move the subtree down until it clears the ones already placed, level by level.
        off = 0.0
        if contour:
            off = max((contour[dd][1] - cont[dd][0] + ROW for dd in cont if dd in contour), default=0.0)
        for k, (dd, y) in p.items():
            pos[k] = (dd, y + off)
        for dd, (lo, hi) in cont.items():
            lo, hi = lo + off, hi + off
            contour[dd] = (min(lo, contour[dd][0]), max(hi, contour[dd][1])) if dd in contour else (lo, hi)
        placed.append(pos[c][1])
    mid = (placed[0] + placed[-1]) / 2
    pos = {k: (dd, y - mid) for k, (dd, y) in pos.items()}
    contour = {dd: (lo - mid, hi - mid) for dd, (lo, hi) in contour.items()}
    pos[n] = (0, 0.0)
    contour[0] = (0.0, 0.0)
    return pos, contour


def mindmap(adj, center, root):
    kids = rooted(adj, center)
    cs = kids.get(center, [])
    # Balance the two sides by subtree size; the branch leading back to the root goes left.
    sides, weight = {"L": [], "R": []}, {"L": 0, "R": 0}
    toward_root = [c for c in cs if root in subtree(kids, c)]
    for c in toward_root:
        sides["L"].append(c)
        weight["L"] += size(kids, c)
    for c in sorted((c for c in cs if c not in toward_root), key=lambda c: -size(kids, c)):
        s = "R" if weight["R"] <= weight["L"] else "L"
        sides[s].append(c)
        weight[s] += size(kids, c)
    pos = {center: (0.0, 0.0)}
    for s, sign in (("L", -1), ("R", 1)):
        if not sides[s]:
            continue
        sub = dict(kids)
        sub[center] = sorted(sides[s], key=lambda c: cs.index(c))
        p, _ = tidy(sub, center)
        # Distance between two levels: at least XSTEP, more where a link climbs steeply, so it passes clear of the
        # frames next to its ends.
        par = {c: x for x, cs2 in sub.items() for c in cs2}
        climb = {}
        for k, (dd, y) in p.items():
            if k != center:
                climb[dd] = max(climb.get(dd, 0), abs(y - p[par[k]][1]))
        xs = {0: 0}
        for dd in range(1, max(climb) + 1):
            xs[dd] = xs[dd - 1] + max(XSTEP, 0.8 * climb[dd] + 4)
        for k, (dd, y) in p.items():
            if k != center:
                pos[k] = (sign * xs[dd], y)
    return pos


# ---------- radial stress around the root ----------
def radial(adj, ids, center):
    kids = rooted(adj, center)
    leaves, ang, depth = count_leaves(kids, center), {center: 0.0}, {center: 0}
    def place(n, a0, a1):
        cs = kids.get(n, [])
        tot = sum(leaves[c] for c in cs)
        a = a0
        for c in cs:
            w = (a1 - a0) * leaves[c] / tot
            ang[c], depth[c] = a + w / 2, depth[n] + 1
            place(c, a, a + w)
            a += w
    place(center, -math.pi / 2, 3 * math.pi / 2)
    order = sorted(ids)
    idx = {k: i for i, k in enumerate(order)}
    start = np.array([(EDGE * depth[a] * math.cos(ang[a]), EDGE * depth[a] * math.sin(ang[a])) for a in order])
    if len(order) <= 2:
        return {a: (ASPECT * start[idx[a]][0], start[idx[a]][1]) for a in order}
    # Link length: long enough for all the siblings to fit side by side around their parent (the root's children
    # get the full circle, the others about half of it).
    length = {}
    for p, cs in kids.items():
        arc = 2 * math.pi if p == center else math.pi
        for c in cs:
            length[(p, c)] = length[(c, p)] = max(EDGE, MIN_ARC * len(cs) / arc)
    n = len(order)
    D = np.zeros((n, n))
    for a in order:
        dist, todo = {a: 0.0}, [a]
        while todo:
            x = todo.pop()
            for y in adj[x]:
                if y not in dist:
                    dist[y] = dist[x] + length[(x, y)]
                    todo.append(y)
        for b, k in dist.items():
            D[idx[a], idx[b]] = k
    W = np.where(D > 0, 1.0 / np.maximum(D, 1) ** 2, 0.0)
    r = idx[center]
    W[r, :] *= ROOT_WEIGHT
    W[:, r] *= ROOT_WEIGHT
    X = start.astype(float)
    Lw = -W.copy()
    np.fill_diagonal(Lw, W.sum(axis=1))
    Lp = np.linalg.pinv(Lw)
    for _ in range(500):
        diff = X[:, None, :] - X[None, :, :]
        dist = np.sqrt((diff ** 2).sum(-1))
        B = np.where(dist > 1e-9, -W * D / np.maximum(dist, 1e-9), 0.0)
        np.fill_diagonal(B, -B.sum(axis=1))
        X = Lp @ (B @ X)
    X -= X[r]
    return {a: (ASPECT * X[idx[a]][0], X[idx[a]][1]) for a in order}


# ---------- packed rings around a crowded root ----------
def crosses(p, q, c, h):
    """Whether the segment p-q passes through the square of half side h centred on c."""
    for k in range(1, 50):
        x, y = p[0] + (q[0] - p[0]) * k / 50, p[1] + (q[1] - p[1]) * k / 50
        if abs(x - c[0]) < h and abs(y - c[1]) < h:
            return True
    return False


def ellipse_slots(n):
    """n parametric angles evenly spaced by arc length on an ellipse RING_ASPECT times wider than tall, from the right."""
    m = 3600
    ts = [2 * math.pi * k / m for k in range(m + 1)]
    arc = [0.0]
    for t0, t1 in zip(ts, ts[1:]):
        arc.append(arc[-1] + math.hypot(RING_ASPECT * (math.cos(t1) - math.cos(t0)), math.sin(t1) - math.sin(t0)))
    out, j = [], 0
    for k in range(n):
        target = arc[-1] * k / n
        while arc[j + 1] < target:
            j += 1
        out.append(ts[j])
    return out


def rings(adj, root):
    """The root's children on three close rings (branches on the outer one), each branch growing outward inside its own
    sector (proportional to its leaves, the biggest towards the sides, where the screen has more room)."""
    kids = rooted(adj, root)
    leaves = count_leaves(kids, root)
    cs = kids.get(root, [])
    leaf = [c for c in cs if c not in kids]
    branch = sorted([c for c in cs if c in kids], key=lambda c: -leaves[c])
    # Order the branches around the circle: alternately right and left, the biggest in the middle of each side.
    half = {0: [], 1: []}
    for k, c in enumerate(branch):
        half[k % 2].append(c)
    def middle_out(xs):
        out = []
        for k, c in enumerate(xs):
            if k % 2:
                out.insert(0, c)
            else:
                out.append(c)
        return out
    ring = middle_out(half[0]) + middle_out(half[1])
    # Sectors proportional to leaves, rotated so the biggest branch is centred on the right.
    tot = sum(leaves[c] for c in ring)
    sector, a = {}, 0.0
    for c in ring:
        w = 2 * math.pi * leaves[c] / tot
        sector[c] = (a, a + w)
        a += w
    s0, s1 = sector[branch[0]]
    rot = -(s0 + s1) / 2
    sector = {c: (x0 + rot, x1 + rot) for c, (x0, x1) in sector.items()}
    # Slots around the root: one per child, evenly spaced along the ellipse. Each branch takes the slot closest to
    # the middle of its sector, on the outer ring, and keeps it empty on the inner rings, so its link crosses no
    # frame; the leaves take the other slots, alternating between the two inner rings (starting again after each empty slot).
    n = len(cs)
    slot = ellipse_slots(n)
    def gap(x, y):
        return abs((x - y + math.pi) % (2 * math.pi) - math.pi)
    free, angle, ringof = set(range(n)), {}, {}
    for c in ring:
        k = min(free, key=lambda k: gap(slot[k], sum(sector[c]) / 2))
        free.remove(k)
        angle[c], ringof[c] = slot[k], 3
    taken = [k for k in range(n) if k not in free]
    i, todo = 0, iter(leaf)
    for k in range(taken[0], taken[0] + n):
        k %= n
        if k in free:
            c = next(todo)
            angle[c], ringof[c], i = slot[k], 1 + i % 2, i + 1
        else:
            i = 0
    # Ring radii: the smallest inner ring where no two leaves of the root overlap (with 2 px between them; the
    # overlap removal at the end gives them the rest of the room, and moves branches that are too close).
    r1 = 40
    while True:
        at = {c: (RING_ASPECT * (r1 + RING_GAP * (ringof[c] - 1)) * math.cos(angle[c]),
                  (r1 + RING_GAP * (ringof[c] - 1)) * math.sin(angle[c])) for c in cs}
        pts = [at[c] for c in leaf]
        if (all(max(abs(x1 - x2), abs(y1 - y2)) >= 28 for i, (x1, y1) in enumerate(pts) for x2, y2 in pts[i + 1:])
                and not any(crosses((0, 0), at[c], q, 14) for c in cs for q in pts if q != at[c])):
            break
        r1 += 2
    radius = {1: r1, 2: r1 + RING_GAP, 3: r1 + 2 * RING_GAP}
    pos = {root: (0.0, 0.0)}
    def put(c, r, t):
        pos[c] = (RING_ASPECT * r * math.cos(t), r * math.sin(t))
    for c in leaf:
        put(c, radius[ringof[c]], angle[c])
    # Each branch: a radial tree inside its sector, one RING_EDGE farther per level, farther still where the siblings
    # need more room.
    for c in ring:
        lo, hi = sector[c]
        depth_nodes, todo = {}, [(c, lo, hi, 0)]
        span = {}
        while todo:
            x, a0, a1, dep = todo.pop(0)
            span[x] = (a0, a1, dep)
            depth_nodes.setdefault(dep, []).append(x)
            ks = kids.get(x, [])
            t = sum(leaves[k] for k in ks)
            a = a0
            for k in ks:
                w = (a1 - a0) * leaves[k] / t
                todo.append((k, a, a + w, dep + 1))
                a += w
        r = {0: radius[3]}
        for dep in sorted(depth_nodes)[1:]:
            mids = sorted((span[x][0] + span[x][1]) / 2 for x in depth_nodes[dep])
            need = min((y - x for x, y in zip(mids, mids[1:])), default=1)
            r[dep] = max(r[dep - 1] + RING_EDGE, MIN_ARC / max(need, 1e-3))
        put(c, radius[3], angle[c])
        for x, (a0, a1, dep) in span.items():
            if dep:
                put(x, r[dep], (a0 + a1) / 2)
    return pos


def separate(pos, center, rounds=400):
    names = list(pos)
    P = np.array([pos[a] for a in names], dtype=float)
    r = names.index(center)
    for _ in range(rounds):
        moved = False
        for i in range(len(names)):
            for j in range(i + 1, len(names)):
                dx, dy = P[j] - P[i]
                ox, oy = BOX - abs(dx), BOX - abs(dy)
                if ox > 0 and oy > 0:
                    moved = True
                    # Push along the axis that needs less movement.
                    if ox < oy:
                        s = (ox / 2 + 0.5) * (1 if dx >= 0 else -1)
                        P[i][0] -= s
                        P[j][0] += s
                    else:
                        s = (oy / 2 + 0.5) * (1 if dy >= 0 else -1)
                        P[i][1] -= s
                        P[j][1] += s
        P -= P[r]
        if not moved:
            break
    return {a: (int(round(P[k][0])), int(round(P[k][1]))) for k, a in enumerate(names)}


def overlaps(pos):
    items = list(pos.items())
    return [(a, b) for i, (a, (x1, y1)) in enumerate(items) for b, (x2, y2) in items[i + 1:]
            if abs(x1 - x2) < BOX - 2 and abs(y1 - y2) < BOX - 2]


def layout(root, ids):
    adj = adjacency(ids)
    nkids = len(rooted(adj, root).get(root, []))
    cen = centroid(adj, ids)
    if cen != root and nkids < 5:
        return separate(mindmap(adj, cen, root), cen), f"mind map on {cen}"
    if nkids > RINGS_OVER:
        return separate(rings(adj, root), root), "rings"
    return separate(radial(adj, ids, root), root), "radial"


def draw(pos, ids, root, path):
    from PIL import Image, ImageDraw
    xs, ys = [p[0] for p in pos.values()], [p[1] for p in pos.values()]
    m = 30
    W, H = max(xs) - min(xs) + 26 + 2 * m, max(ys) - min(ys) + 26 + 2 * m
    ox, oy = m - min(xs) + 13, m - min(ys) + 13
    img = Image.new("RGB", (W, H), (60, 45, 35))
    g = ImageDraw.Draw(img)
    for a in ids:
        p = A[a]["parent"]
        if a != root and p in pos:
            g.line([(pos[a][0] + ox, pos[a][1] + oy), (pos[p][0] + ox, pos[p][1] + oy)], fill=(230, 230, 230), width=2)
    col = {"task": (190, 190, 190), "goal": (120, 180, 230), "challenge": (200, 120, 220)}
    for a in ids:
        x, y = pos[a][0] + ox, pos[a][1] + oy
        fill = (219, 162, 19) if a == root else col.get(A[a]["frame"], (190, 190, 190))
        g.rectangle([x - 13, y - 13, x + 13, y + 13], fill=fill, outline=(20, 20, 20))
    img.save(path)


tabs = {}
for root, ids in d["tabs"].items():
    pos, how = layout(root, ids)
    # Positions relative to the root.
    rx, ry = pos[root]
    pos = {a: (x - rx, y - ry) for a, (x, y) in pos.items()}
    bad = overlaps(pos)
    xs, ys = [p[0] for p in pos.values()], [p[1] for p in pos.values()]
    print(f"{root:45s} {len(ids):3d} adv  {max(xs) - min(xs) + 26:4d} x {max(ys) - min(ys) + 26:4d} px  "
          f"overlaps {len(bad)}  {how}")
    tabs[root] = {"roots": [root], "positions": {a: [pos[a][0], pos[a][1]] for a in sorted(ids)}}
    if preview:
        os.makedirs(preview, exist_ok=True)
        draw(pos, ids, root, os.path.join(preview, root.replace(":", "_").replace("/", "_") + ".png"))

os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
json.dump({"version": 1, "tabs": tabs}, open(out, "w", encoding="utf-8"), indent=2)
