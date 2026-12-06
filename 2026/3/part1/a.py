def get_input():
    grid = []
    n, m = 0, 0
    while True:
        try:
            lst = input()
            grid.append(lst)
            m = len(lst)
        except EOFError:
            break

    n = len(grid)
    return grid, n, m


mat, n, m = get_input()


def inbound(r, c):
    return 0 <= r < n and 0 <= c < m


ans = 0

for i in range(n):
    for j in range(m):
        if mat[i][j] == "#":
            mn = min(i, j)

            for k in range(mn):
                a = i - k - 1
                b = j - k - 1

                if (
                    inbound(a, b)
                    and inbound(a, j)
                    and inbound(i, b)
                    and mat[a][b] == mat[a][j] == mat[i][b] == "#"
                ):
                    ans += 1
print(ans)
