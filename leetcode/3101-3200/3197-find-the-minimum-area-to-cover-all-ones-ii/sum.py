# LeetCode #3197 -- the shapes arm in Python, mirrored line for line.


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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw_grid(rows, cols, odds, seed):
    grid = [[1 if next_random(seed) % odds == 0 else 0 for _ in range(cols)] for _ in range(rows)]
    while sum(sum(row) for row in grid) < 3:
        r = next_random(seed) % rows
        c = next_random(seed) % cols
        grid[r][c] = 1
    return grid


def main():
    examples = [
        [[1, 0, 1], [1, 1, 1]],
        [[1, 0, 1, 0], [0, 1, 0, 1]],
        [[1, 1, 1]],
        [[1], [1], [1]],
        [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    ]
    print("[" + ", ".join(str(minimum_sum(g)) for g in examples) + "]")
    seed = [3197]
    full = [[1] * 30 for _ in range(30)]
    half = draw_grid(30, 30, 2, seed)
    sparse = draw_grid(30, 30, 60, seed)
    print(f"[{minimum_sum(full)}, {minimum_sum(half)}, {minimum_sum(sparse)}]")
    total = 0
    check = 0
    for _ in range(1000):
        rows = 1 + next_random(seed) % 10
        cols = 1 + next_random(seed) % 10
        while rows * cols < 3:
            rows = 1 + next_random(seed) % 10
            cols = 1 + next_random(seed) % 10
        odds = 2 + next_random(seed) % 8
        area = minimum_sum(draw_grid(rows, cols, odds, seed))
        total += area
        check = (check * 31 + area) % 1000000007
    print(f"1000 random grids: area sum {total}, checksum {check}")


main()
