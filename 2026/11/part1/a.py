def get_input():
    lst = []
    while True:
        try:
            line = input().split()[2:]
            lst.append(line)

        except EOFError:
            break
    return lst


def check(acc, sym, cmp):
    if sym == "<":
        return acc < cmp
    return acc > cmp


def add(acc, tset):
    if tset[1] == "+":
        qtya = int(tset[-1])
        return acc + qtya

    qtya = int(tset[0])
    return qtya - acc


lst = get_input()
acc = 2026
for line in lst:
    if len(line) == 7:
        cmp = int(line[-1])
        if check(acc, line[-2], cmp):
            acc = add(acc, line[:3])
    else:
        acc = add(acc, line[:3])
print(acc)
