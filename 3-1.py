def p3(filename):
    matrix = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            curr_str = line.strip()
            matrix.append(list(curr_str))
    rows = len(matrix)
    cols = len(matrix[0])
    count = 0
    for i in range(rows):
        for j in range(cols):
            curr = matrix[i][j]
            if curr == "#":
                for c in range(j+1,cols):
                    if matrix[i][c] == "#" and i+(c-j) in range(rows) and matrix[i+(c-j)][j] == "#" and matrix[i+(c-j)][c] == "#":
                        count += 1
    return count



print(p3("inputs/3.txt"))