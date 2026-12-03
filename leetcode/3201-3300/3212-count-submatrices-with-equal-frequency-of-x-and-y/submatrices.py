# LeetCode #3212 -- the column-sums arm in Python, mirrored line for line.


def number_of_submatrices(grid):
    n = len(grid[0])
    col_x = [0] * n
    col_y = [0] * n
    count = 0
    for row in grid:
        xs = 0
        ys = 0
        for j in range(n):
            if row[j] == "X":
                col_x[j] += 1
            elif row[j] == "Y":
                col_y[j] += 1
            xs += col_x[j]
            ys += col_y[j]
            if xs > 0 and xs == ys:
                count += 1
    return count


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(m, n, odds, seed):
    grid = []
    for _ in range(m):
        row = []
        for _ in range(n):
            r = next_random(seed) % odds
            row.append("X" if r == 0 else "Y" if r == 1 else ".")
        grid.append(row)
    return grid


def main():
    cases = [["XY.", "Y.."], ["XX", "XY"], ["..", ".."], ["X"], ["XY"], ["Y", "X"]]
    answers = [number_of_submatrices([list(r) for r in rows]) for rows in cases]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3212]
    board = [["X" if (i + j) % 2 == 0 else "Y" for j in range(1000)] for i in range(1000)]
    edge = [["X" if j == 0 else "Y" for j in range(1000)] for _ in range(1000)]
    drawn = draw(1000, 1000, 3, seed)
    print(f"[{number_of_submatrices(board)}, {number_of_submatrices(edge)}, {number_of_submatrices(drawn)}]")
    total = 0
    check = 0
    for _ in range(3000):
        m = 1 + next_random(seed) % 30
        n = 1 + next_random(seed) % 30
        odds = 2 + next_random(seed) % 5
        grid = draw(m, n, odds, seed)
        count = number_of_submatrices(grid)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"3000 random grids: count sum {total}, checksum {check}")


main()
