from collections import defaultdict

def p1(file):

    freq = defaultdict(int)

    with open("inputs/1.txt", "r", encoding="utf-8") as file:
        for line in file:
            num = int(line.strip())
            freq[num] += 1

    sorted_keys = sorted(freq, key=freq.get, reverse=True)
    total = 1

    print(sorted_keys[:3])

    for key in sorted_keys[:3]:
        total *= key

    return total

print(p1("inputs/1.txt"))