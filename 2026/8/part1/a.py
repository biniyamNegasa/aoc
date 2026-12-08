from collections import deque


def get_input():
    seed = input().split()[-1]
    p_start = input().split()[-1]
    p_start = int(p_start)
    p_length = input().split()[-1]
    p_length = int(p_length)

    return seed, p_start, p_length


seed, p_start, p_length = get_input()
sz = p_start + p_length - 1

curr = len(seed)
q = deque([*seed])
n = 1
while curr < sz:
    stack = []
    for _ in range(n):
        left = q.popleft()
        stack.append(left)
    while stack:
        node = stack.pop()
        q.appendleft(node)
        q.append(node)
    q.popleft()

    curr += n
    n += 1

while curr > sz:
    q.pop()
    curr -= 1

ans = []
for _ in range(p_length):
    ans.append(q.pop())
ans.reverse()
print("".join(ans))
