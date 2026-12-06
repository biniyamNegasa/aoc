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
# print(n, m)

ss = set()

for i in range(n):
    for j in range(m):
        if mat[i][j] == "#":
            for r in range(i + 1):
                for c in range(j + 1):
                    if r + c == 0:
                        continue
                    left = (i - r, j - c)
                    up = (left[0] - c, left[1] + r)
                    right = (i - c, j + r)
                    # print(left, up, right, (i, j))
                    #
                    tt = tuple(sorted((left, right, up, (i, j))))

                    if (
                        inbound(*left)
                        and inbound(*up)
                        and inbound(*right)
                        and mat[left[0]][left[1]]
                        == mat[up[0]][up[1]]
                        == mat[right[0]][right[1]]
                        == "#"
                        and tt not in ss
                    ):
                        # print((i, j), left, up, right)
                        ans += 1
                        ss.add(tt)
print(ans)
