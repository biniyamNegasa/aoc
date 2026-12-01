from collections import Counter


def get_input():
    lst = []
    while True:
        try:
            num = input()
            lst.append(int(num))
        except EOFError:
            break

    return lst


nums = get_input()

count = Counter(nums)
mst_cmn = count.most_common(3)
result = mst_cmn[0][0] * mst_cmn[1][0] * mst_cmn[2][0]
print(result)
