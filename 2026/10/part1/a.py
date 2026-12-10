from collections import deque


def get_input():
    grids = []
    grid = []
    while True:
        try:
            line = input()
            if line:
                grid.append(line)
            else:
                grids.append(grid)
                grid = []
        except EOFError:
            break
    grids.append(grid)

    return grids


grids = get_input()


def count_inst(grid):
    n, m = len(grid), len(grid[0])

    def inbound(r, c):
        return 0 <= r < n and 0 <= c < m

    directions = [[0, 1], [1, 0], [-1, 0], [0, -1]]

    robots = []
    for i in range(n):
        for j in range(m):
            if grid[i][j] == "@":
                robots.append((i, j))

    ans = 0
    for robot in robots:
        visited = set()
        q = deque([[0, robot]])
        visited.add(robot)

        while q:
            d, (row, col) = q.popleft()

            if grid[row][col] == "S":
                ans += d
                break

            for r, c in directions:
                nr, nc = row + r, col + c
                if inbound(nr, nc) and grid[nr][nc] != "#" and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    q.append([d + 1, (nr, nc)])
    return ans


ans = 1
for grid in grids:
    ans *= count_inst(grid)
print(ans)
