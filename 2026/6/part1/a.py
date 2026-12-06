from collections import defaultdict, deque


def get_input():
    graph = defaultdict(list)
    counter = defaultdict(int)
    while True:
        try:
            line = input().strip()
            f, s = line.split("-")
            s = s.split(",")
            for val in s:
                graph[f].append(val)
                graph[val].append(f)
                counter[f] += 1
                counter[val] += 1
        except EOFError:
            break

    return graph, counter


graph, counter = get_input()
q = deque()
for val in counter:
    if counter[val] == 2:
        q.append(val)

last = ""
while q:
    node = q.popleft()
    last = node

    for child in graph[node]:
        counter[child] -= 1
        if counter[child] == 2:
            q.append(child)
print(last)
