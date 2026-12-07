class UF:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.rank = [1] * n
        self.off = [(0, 0)] * n  # coord[x] = coord[par[x]] + off[x]

    def find(self, x):
        path = []
        while x != self.par[x]:
            path.append(x)
            x = self.par[x]
        root = x

        ox, oy = 0, 0
        for node in reversed(path):
            dx, dy = self.off[node]
            ox += dx
            oy += dy
            self.par[node] = root
            self.off[node] = (ox, oy)

        return root, ox, oy

    def union(self, x, y, dx, dy):
        """Merge with constraint: coord[x] = coord[y] + (dx, dy)."""
        par_x, ox, oy = self.find(x)
        par_y, px, py = self.find(y)

        if par_x == par_y:
            return False

        # coord[par_x] - coord[par_y] = (px + dx - ox, py + dy - oy)
        rx, ry = px + dx - ox, py + dy - oy

        if self.rank[par_x] >= self.rank[par_y]:
            self.par[par_y] = par_x
            self.off[par_y] = (-rx, -ry)
            self.rank[par_x] += self.rank[par_y]
        else:
            self.par[par_x] = par_y
            self.off[par_x] = (rx, ry)
            self.rank[par_y] += self.rank[par_x]

        return True


def get_input():
    at_clues = []
    from_clues = []
    mid_clues = []
    terms = set()

    while True:
        try:
            line = input().strip().split()

            term = line[0]
            terms.add(term)

            if line[2] == "at":
                x, y = map(int, line[-1].split(","))
                at_clues.append((term, x, y))
            elif len(line) >= 4 and line[3] == "from":
                x, y = map(int, line[2].split(","))
                b = line[-1]
                terms.add(b)
                from_clues.append((term, b, x, y))
            else:
                b, e = line[-3], line[-1]
                terms.add(b)
                terms.add(e)
                mid_clues.append((term, b, e))
        except EOFError:
            break

    return at_clues, from_clues, mid_clues, terms


at_clues, from_clues, mid_clues, terms = get_input()

# Index 0 is the virtual origin (0, 0); 1..n are the landmark names
ORIGIN = 0
idx = {term: i + 1 for i, term in enumerate(terms)}
uf = UF(len(terms) + 1)

# 1. Add all `at` and `from` clues into UF
for term, x, y in at_clues:
    uf.union(idx[term], ORIGIN, x, y)

for term, b, x, y in from_clues:
    uf.union(idx[term], idx[b], x, y)

# 2. Propagate `between` clues until no more components merge
changed = True
while changed:
    changed = False
    by_end_roots = {}  # (min(ra, rb), max(ra, rb)) -> (m_id, sx, sy)
    by_mid_root = {}  # (rm, r_end) -> (other_id, dx, dy)

    for m, a, b in mid_clues:
        mi, ai, bi = idx[m], idx[a], idx[b]
        rm, mx, my = uf.find(mi)
        ra, ax, ay = uf.find(ai)
        rb, bx, by = uf.find(bi)

        # Case 1: Two of {m, a, b} share a component (includes both known via ORIGIN)
        if ra == rb and rm != ra:
            changed |= uf.union(mi, ra, (ax + bx) / 2, (ay + by) / 2)
        elif rm == ra and rb != rm:
            changed |= uf.union(bi, rm, 2 * mx - ax, 2 * my - ay)
        elif rm == rb and ra != rm:
            changed |= uf.union(ai, rm, 2 * mx - bx, 2 * my - by)

        # Case 2: Two midpoints share the same endpoint roots {ra, rb}
        sx, sy = ax + bx, ay + by
        key = (ra, rb) if ra <= rb else (rb, ra)
        if key in by_end_roots:
            m2, sx2, sy2 = by_end_roots[key]
            changed |= uf.union(mi, m2, (sx - sx2) / 2, (sy - sy2) / 2)
        else:
            by_end_roots[key] = (mi, sx, sy)

        # Case 3: Two midpoints share (rm, one endpoint root)
        for r_end, ex, ey, other in ((ra, ax, ay, bi), (rb, bx, by, ai)):
            mkey = (rm, r_end)
            dx, dy = 2 * mx - ex, 2 * my - ey
            if mkey in by_mid_root:
                other2, dx2, dy2 = by_mid_root[mkey]
                changed |= uf.union(other, other2, dx - dx2, dy - dy2)
            else:
                by_mid_root[mkey] = (other, dx, dy)


def get_coord(term):
    if term not in idx:
        return None
    r, x, y = uf.find(idx[term])
    ro, ox, oy = uf.find(ORIGIN)
    if r != ro:
        return None
    return int(x - ox), int(y - oy)


print("X:", get_coord("X"))
print("SHOVEL:", get_coord("SHOVEL"))

