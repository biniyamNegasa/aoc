from dill.tests.test_classdef import o
from math import isqrt
from collections import defaultdict, deque


def get_input():
    graph = defaultdict(list)
    counter = defaultdict(int)
    first = [list(map(int, input().split())) for _ in range(3)]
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

    return graph, counter, first


def bfs(graph, start, end):
    q = deque([[start, 0]])
    visited = set()
    visited.add(start)
    while q:
        node, d = q.popleft()
        if node == end:
            return d
        for child in graph[node]:
            if child not in visited:
                q.append([child, d + 1])
                visited.add(child)


def bfs_wp(graph, start, end):
    q = deque([[start, 0]])
    visited = set()
    visited.add(start)
    par = {start: -1}
    while q:
        node, d = q.popleft()
        if node == end:
            break
        for child in graph[node]:
            if child not in visited:
                par[child] = node
                q.append([child, d + 1])
                visited.add(child)
    lst = []
    curr = end
    while curr != -1:
        lst.append(curr)
        curr = par[curr]
    lst.reverse()
    return lst


graph, counter, coordinates = get_input()
arr = []
for val in counter:
    if counter[val] == 2:
        arr.append(val)

sz = len(graph)
n = isqrt(sz)
expected = n - 1

valid_pairs = []
for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        dis = bfs(graph, arr[i], arr[j])
        if dis == expected:
            valid_pairs.append([arr[i], arr[j]])

first = valid_pairs[0]
second = list(filter(lambda x: x[0] not in first and x[1] not in first, valid_pairs))[0]
if bfs(graph, first[0], second[0]) != expected:
    second = [second[1], second[0]]


row_s = bfs_wp(graph, first[0], second[0])
row_e = bfs_wp(graph, first[1], second[1])


matrix = []
ns = len(row_s)
for i in range(ns):
    matrix.append(bfs_wp(graph, row_s[i], row_e[i]))


def cmp_cord(a, c, b, d):
    x1 = a[0] - b[0]
    y1 = a[1] - b[1]
    x2 = c[0] - d[0]
    y2 = c[1] - d[1]

    return (x1, x2), (y1, y2)


def reverse_clmn(matrix):
    for lst in matrix:
        lst.reverse()


def reverse_rw(matrix):
    matrix.reverse()


def rotate(matrix):
    rm = []
    for j in range(n):
        lst = []
        for i in range(n):
            lst.append(matrix[i][j])
        lst.reverse()
        rm.append(lst)
    for i in range(n):
        for j in range(n):
            matrix[i][j] = rm[i][j]


def transpose(matrix):
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]


def check(first, second, f):
    mp_index = defaultdict(list)
    for i in range(n):
        for j in range(n):
            mp_index[matrix[i][j]] = [j, n - 1 - i]

    one = [mp_index[f"{first}"], coordinates[first - 1]]
    two = [mp_index[f"{second}"], coordinates[second - 1]]

    one_two = cmp_cord(*one, *two)
    x, y = one_two
    if not f:
        if x[0] * -1 == x[1]:
            reverse_clmn(matrix)
        elif x[0] != x[1]:
            transpose(matrix)
    else:
        if y[0] * -1 == y[1]:
            reverse_rw(matrix)
        elif y[0] != y[1]:
            transpose(matrix)


check(1, 2, 0)
check(1, 2, 1)
check(1, 3, 0)
check(1, 3, 1)
check(2, 3, 0)
check(2, 3, 1)


mp_index = defaultdict(list)
for i in range(n):
    for j in range(n):
        mp_index[matrix[i][j]] = [j, n - 1 - i]

one = mp_index["1"]
add_x = coordinates[0][0] - one[0]
add_y = coordinates[0][1] - one[1]


def find_ans(num):
    lst = mp_index[f"{num}"]
    return f"{lst[0] + add_x},{lst[1] + add_y}"


ans = find_ans(2026)
print(ans)
