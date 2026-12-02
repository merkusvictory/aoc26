def p2(file):
    with open(file, "r", encoding="utf-8") as file:
        for line in file:
            input_str = line.strip()
    curr = 0
    # roygbv
    mapping = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }
    total = 0
    for c in input_str:
        num = mapping[c]
        if num > curr:
            total += num - curr
        else:
            total += 6 - curr + num
        curr = num

    return total

print(p2("inputs/2.txt"))