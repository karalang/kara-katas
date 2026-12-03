# Mirror of sum.kara (the ★ arm) and its bench.


def box_area(grid, top, bottom, left, right):
    r1, r2, c1, c2 = bottom + 1, top - 1, right + 1, left - 1
    for r in range(top, bottom + 1):
        for c in range(left, right + 1):
            if grid[r][c] == 1:
                r1 = min(r1, r)
                r2 = max(r2, r)
                c1 = min(c1, c)
                c2 = max(c2, c)
    return 0 if r2 < r1 else (r2 - r1 + 1) * (c2 - c1 + 1)


def minimum_sum(grid):
    rows = len(grid)
    cols = len(grid[0])
    last_row = rows - 1
    last_col = cols - 1
    best = 2 ** 63 - 1
    for i in range(last_row):
        top = box_area(grid, 0, i, 0, last_col)
        bottom = box_area(grid, i + 1, last_row, 0, last_col)
        for j in range(i + 1, last_row):
            best = min(best, top + box_area(grid, i + 1, j, 0, last_col) + box_area(grid, j + 1, last_row, 0, last_col))
        for j in range(last_col):
            best = min(best, top + box_area(grid, i + 1, last_row, 0, j) + box_area(grid, i + 1, last_row, j + 1, last_col))
            best = min(best, box_area(grid, 0, i, 0, j) + box_area(grid, 0, i, j + 1, last_col) + bottom)
    for i in range(last_col):
        left = box_area(grid, 0, last_row, 0, i)
        right = box_area(grid, 0, last_row, i + 1, last_col)
        for j in range(i + 1, last_col):
            best = min(best, left + box_area(grid, 0, last_row, i + 1, j) + box_area(grid, 0, last_row, j + 1, last_col))
        for j in range(last_row):
            best = min(best, left + box_area(grid, 0, j, i + 1, last_col) + box_area(grid, j + 1, last_row, i + 1, last_col))
            best = min(best, box_area(grid, 0, j, 0, i) + box_area(grid, j + 1, last_row, 0, i) + right)
    return best


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3197]
    grids = []
    for odds in [2, 5, 20, 100]:
        grid = [[1 if next_random(seed) % odds == 0 else 0 for _ in range(30)] for _ in range(30)]
        while sum(sum(row) for row in grid) < 3:
            r = next_random(seed) % 30
            c = next_random(seed) % 30
            grid[r][c] = 1
        grids.append(grid)
    total = 0
    check = 0
    for _ in range(10):
        for grid in grids:
            area = minimum_sum(grid)
            total += area
            check = (check * 31 + area) % 1000000007
    print(f"4 grids of 30 by 30, 10 rounds: area sum {total}, checksum {check}")


main()
