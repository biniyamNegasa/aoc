def get_input():
    lst = input()
    return lst


dic = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
sz = 6

instructions = get_input()

current_pos = 0

distance = 0

for ch in instructions:
    val = dic[ch]

    if val > current_pos:
        distance += val - current_pos
    else:
        distance += sz - current_pos + val

    current_pos = val

print(distance)
