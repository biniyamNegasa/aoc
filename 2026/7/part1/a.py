from collections import defaultdict


def get_input():
    graph = defaultdict(list)
    add_c = defaultdict(lambda: (0, 0))
    while True:
        try:
            line = input().strip().split()
            if "at" in line:
                x, y = map(int, line[-1].split(","))
                add_c[line[0]] = (x, y)
            elif "from" in line:
                graph[line[0]].append(line[-1])
                x, y = map(int, line[2].split(","))
                add_c[line[0]] = (x, y)
            else:
                graph[line[0]].append(line[-1])
                graph[line[0]].append(line[-3])

        except EOFError:
            break

    return graph, add_c


graph, add_c = get_input()


def dfs(node):
    sz = len(graph[node])

    if sz == 0:
        return add_c[node]

    if sz == 1:
        x, y = add_c[node]
        nx, ny = dfs(graph[node][0])
        add_c[node] = (x + nx, y + ny)

        return add_c[node]

    x, y = add_c[node]
    nx, ny = dfs(graph[node][0])
    nnx, nny = dfs(graph[node][1])
    add_c[node] = (x + (nx + nnx) >> 1, y + (ny + nny) >> 1)

    return add_c[node]


x, y = dfs("SHOVEL")
print(f"{x},{y}")
