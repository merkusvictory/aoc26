def p3(filename):
    matrix = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            curr_str = line.strip()
            matrix.append(list(curr_str))
    rows = len(matrix)
    cols = len(matrix[0])
    count = 0
    seen = set()
    for i in range(rows):
        for j in range(cols):
            curr = matrix[i][j]
            if curr == "#":
                seen.add((i,j))
                for r in range(i, cols):
                    for c in range(j,cols):
                        if r == i and c == j:
                            continue
                        if matrix[r][c] == "#":
                            row_diff = r-i
                            col_diff = c-j
                            # check i + col_diff, j - row_diff and r + col_diff, c - row_diff
                            if i+col_diff in range(rows) and j-row_diff in range(cols) and r+col_diff in range(rows) and c-row_diff in range(cols) and matrix[i+col_diff][j-row_diff] == "#" and matrix[r+col_diff][c-row_diff] == "#" and (i+col_diff,j-row_diff) not in seen:
                                count += 1
    return count



print(p3("inputs/3.txt"))