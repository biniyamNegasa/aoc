def get_input():
    lst = []
    while True:
        try:
            line = input().split()[2:]
            lst.append(line)

        except EOFError:
            break
    return lst


def add(base, jumps, tset):
    if tset[1] == "+":
        qtya = int(tset[-1])
        return base, {k + qtya: d for k, d in jumps.items()}

    qtya = int(tset[0])
    return base + sum(jumps.values()), {qtya - k + 1: -d for k, d in jumps.items()}


lst = get_input()
acc = 2026

base, jumps = 1, {}

for line in lst:
    if not line:
        continue

    if len(line) != 7:
        base, jumps = add(base, jumps, line[:3])
        continue

    sym = line[-2]
    cmp = int(line[-1])
    cut = cmp if sym == "<" else cmp + 1

    jumps_l = {}
    jumps_r = {}
    v_left = base
    for k, d in jumps.items():
        if k < cut:
            jumps_l[k] = d
            v_left += d
        elif k > cut:
            jumps_r[k] = d

    v_cut = v_left + jumps.get(cut, 0)
    if v_left:
        jumps_l[cut] = -v_left
    if v_cut:
        jumps_r[cut] = v_cut

    if sym == "<":
        b1, j1 = add(base, jumps_l, line[:3])
        b2, j2 = 0, jumps_r
    else:
        b1, j1 = add(0, jumps_r, line[:3])
        b2, j2 = base, jumps_l

    for k, d in j2.items():
        nv = j1.get(k, 0) + d
        if nv:
            j1[k] = nv
        else:
            j1.pop(k, None)

    base, jumps = b1 + b2, j1

ans = base + sum(d for k, d in jumps.items() if k <= acc)
print(ans)
