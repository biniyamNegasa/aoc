def get_input():
    inst = list(map(lambda x: x[1:-1], input().split()))
    return inst


instructions = get_input()
n = len(instructions)

s = set()


def comb(tera, curr):
    if tera == 3:
        if curr not in s:
            s.add(curr)
            return curr
        return 0

    ans = 0
    for ins in instructions:
        ans += comb(tera + 1, calc(curr, ins))

    return ans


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


ans = comb(0, 0)
print(ans)
