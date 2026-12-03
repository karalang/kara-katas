# Mirror of submatrices.kara (the ★ arm) and its bench.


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
    seed = [3212]
    grids = [draw(1000, 1000, odds, seed) for odds in [2, 3, 5]]
    total = 0
    check = 0
    for _ in range(8):
        for grid in grids:
            count = number_of_submatrices(grid)
            total += count
            check = (check * 31 + count) % 1000000007
    print(f"3 grids of 1000 x 1000, 8 rounds: count sum {total}, checksum {check}")


main()
