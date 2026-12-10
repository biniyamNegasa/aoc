from collections import deque
from heapq import heappop, heappush
import sys


def get_input():
    grids = []
    grid = []
    for raw in sys.stdin:
        line = raw.strip()
        if line:
            grid.append(line)
        elif grid:
            grids.append(grid)
            grid = []
    if grid:
        grids.append(grid)
    return grids


def count_inst(grid):
    n, m = len(grid), len(grid[0])
    dirs = ((0, 1), (1, 0), (-1, 0), (0, -1))

    # 1. Assign compact integer IDs to all walkable cells
    cell_id = [[-1] * m for _ in range(n)]
    coords = []
    start_mask = 0
    targets = []

    for r in range(n):
        row = grid[r]
        for c in range(m):
            ch = row[c]
            if ch != "#":
                idx = len(coords)
                cell_id[r][c] = idx
                coords.append((r, c))
                if ch == "@":
                    start_mask |= 1 << idx
                elif ch == "S":
                    targets.append(idx)

    if start_mask == 0:
        return 0

    num_cells = len(coords)

    # 2. Precompute transition table: moves[d][u] = next cell ID from u in dir d
    moves = [[0] * num_cells for _ in range(4)]
    for u, (r, c) in enumerate(coords):
        for d, (dr, dc) in enumerate(dirs):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m and cell_id[nr][nc] != -1:
                moves[d][u] = cell_id[nr][nc]
            else:
                moves[d][u] = u

    # 3. Reverse multi-source BFS from all 'S' cells
    dist = [-1] * num_cells
    q = deque(targets)
    for t in targets:
        dist[t] = 0

    while q:
        u = q.popleft()
        du = dist[u] + 1
        r, c = coords[u]
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m:
                v = cell_id[nr][nc]
                if v != -1 and dist[v] == -1:
                    dist[v] = du
                    q.append(v)

    # Compute initial heuristic & fail fast if any robot can never reach 'S'
    start_h = 0
    tmp = start_mask
    while tmp:
        lsb = tmp & -tmp
        tmp ^= lsb
        du = dist[lsb.bit_length() - 1]
        if du == -1:
            return 0
        if du > start_h:
            start_h = du

    if start_h == 0:
        return 0

    heap = [(start_h, 0, start_mask)]
    best_g = {start_mask: 0}

    while heap:
        f, g, mask = heappop(heap)
        if g > best_g[mask]:
            continue

        ng = g + 1
        for move_d in moves:
            nxt_mask = 0
            nh = 0
            tmp = mask
            while tmp:
                lsb = tmp & -tmp
                tmp ^= lsb
                ni = move_d[lsb.bit_length() - 1]
                nxt_mask |= 1 << ni
                di = dist[ni]
                if di > nh:
                    nh = di

            if nxt_mask == mask:
                continue
            if nh == 0:
                return ng

            prev_g = best_g.get(nxt_mask)
            if prev_g is None or ng < prev_g:
                best_g[nxt_mask] = ng
                heappush(heap, (ng + nh, ng, nxt_mask))

    return 0


def main():
    ans = 1
    for grid in get_input():
        v = count_inst(grid)
        print(v)
        ans *= v
    print(ans)


if __name__ == "__main__":
    main()
