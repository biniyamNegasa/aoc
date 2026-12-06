def get_input():
    grid = []
    while True:
        try:
            lst = input().strip()
            grid.append(lst)
        except EOFError:
            break

    return "".join(grid)


def calc(s):
    n = len(s)
    for i in range(n):
        sz = i + 1
        check = [""] * sz

        f = 0

        for j in range(n):
            v = j % sz
            if not check[v]:
                if s[j] != "?":
                    check[v] = s[j]

            else:
                if s[j] != "?" and check[v] != s[j]:
                    f = 1
                    break

        if not f:
            return sz

    return n


lst = get_input()
ans = calc(lst)

print(ans)
