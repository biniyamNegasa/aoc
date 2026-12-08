from math import isqrt


def get_input():
    seed = input().split()[-1]
    p_start = input().split()[-1]
    p_start = int(p_start)
    p_length = input().split()[-1]
    p_length = int(p_length)

    return seed, p_start, p_length


add = 100000000000000

seed, p_start, p_length = get_input()

p_start += add


seed_sz = len(seed)
store = [seed]
n = 1
i = 0
while i < seed_sz:
    temp = []
    j = i
    while len(temp) < n and j < seed_sz:
        temp.append(seed[j])
        j += 1
    if len(temp) == n:
        store.append("".join(temp))
    else:
        break
    n += 1
    i += 1

dflt_c = seed_sz - (n - 1)
store_sz = len(store)


def nn(n):
    return (n * (n + 1)) >> 1


def find_lvl(index):
    level = (isqrt(8 * index - 7) + 1) >> 1
    return level


def find_chr(index):
    if index <= seed_sz:
        return seed[index - 1]
    index -= seed_sz
    level = find_lvl(index)

    local_i = index - nn(level - 1)

    def rec(local_i, level):
        # print("level", level, "local_i", local_i)
        if level == 0:
            return store[0][local_i - 1]

        sizor = level - local_i + 1

        if level < store_sz:
            return store[level][sizor - 1]

        # the levels this level is composed of
        curr = dflt_c
        start_l = 0
        level_gedeb = level - (store_sz - 1)
        while curr < level_gedeb:
            start_l += 1
            curr += start_l
        snt_chemere = curr - level_gedeb + 1

        # print(start_l, sizor, snt_chemere)
        if sizor > snt_chemere:
            while sizor > snt_chemere:
                start_l += 1
                snt_chemere += start_l

            snt_chemere -= start_l
            sizor -= snt_chemere
        else:
            if start_l == 0:
                sizor += seed_sz - snt_chemere
            else:
                sizor += start_l - snt_chemere

        # print(start_l, sizor, snt_chemere)

        return rec(sizor, start_l)

    return rec(local_i, level)


arr = []
for i in range(p_length):
    arr.append(find_chr(p_start + i))
print("".join(arr))
