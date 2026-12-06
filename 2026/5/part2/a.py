import sys

sys.setrecursionlimit(10001)


def get_input():
    inst = list(map(lambda x: x[1:-1], input().split()))
    return inst


instructions = get_input()
n = len(instructions)

s = set()


def comb(curr):
    if curr in s:
        return

    if curr not in s:
        s.add(curr)

    for ins in instructions:
        vv = calc(curr, ins)
        if good(vv) and vv not in s:
            comb(vv)


def good(curr):
    return curr < 10000


def calc(curr, ins):
    if ins[0] == "*":
        qutr = int(ins[1:])
        return curr * qutr

    if ins[0] == "/":
        qutr = int(ins[1:])
        return curr // qutr
    if ins[0] == "o":
        curr = int(oct(curr)[2:])
        return curr
    if ins[0] == "b":
        curr //= 10
        return curr

    if "-" in ins:
        first, second = ins.split("-")
        second = second[1:]

        s = str(curr)
        curr = s.replace(first, second)
        return int(curr)

    curr *= 10
    curr += int(ins)

    return curr


comb(0)
print(sum(s))
