# LeetCode #3128 -- the ★ arm's mirror: every 1 is the right-angle corner
# of (ones in its row less itself) x (ones in its column less itself)
# triangles.


def number_of_right_triangles(grid):
    rows = len(grid)
    cols = len(grid[0])
    in_row = [0] * rows
    in_col = [0] * cols
    for i in range(rows):
        for j in range(cols):
            in_row[i] += grid[i][j]
            in_col[j] += grid[i][j]
    total = 0
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 1:
                total += (in_row[i] - 1) * (in_col[j] - 1)
    return total


seed = 3128


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rows, cols = 8, 1000, 1000
    grids = []
    for g in range(count):
        ones = 1 + g
        grids.append([[1 if next_random() % 10 < ones else 0 for _ in range(cols)] for _ in range(rows)])
    check = 0
    for _ in range(3):
        for grid in grids:
            check = (check * 31 + number_of_right_triangles(grid) % 1000000007) % 1000000007
    print(f"{count} grids of {rows} x {cols}, 3 rounds: checksum {check}")


main()
