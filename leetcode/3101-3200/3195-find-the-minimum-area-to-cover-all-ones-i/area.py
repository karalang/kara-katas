# Mirror of area.kara (the ★ arm) and its harness.


def minimum_area(grid):
    top, bottom = len(grid), -1
    left, right = len(grid[0]), -1
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == 1:
                top = min(top, r)
                bottom = max(bottom, r)
                left = min(left, c)
                right = max(right, c)
    return (bottom - top + 1) * (right - left + 1)


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


# a rows by cols grid whose cells are 1 with a chance of 1 in `odds`,
# with one more 1 set at a random cell so the grid always has one
def draw_grid(rows, cols, odds, seed):
    grid = [[1 if next_random(seed) % odds == 0 else 0 for _ in range(cols)] for _ in range(rows)]
    r = next_random(seed) % rows
    c = next_random(seed) % cols
    grid[r][c] = 1
    return grid


def main():
    examples = [
        [[0, 1, 0], [1, 0, 1]],
        [[1, 0], [0, 0]],
        [[1]],
        [[1, 0, 0, 0, 1]],
        [[0], [0], [1], [0]],
    ]
    print("[" + ", ".join(str(minimum_area(grid)) for grid in examples) + "]")
    seed = [3195]
    sparse = draw_grid(1000, 1000, 100000, seed)
    lone = draw_grid(1000, 1000, 2000000000, seed)
    corners = [[0] * 1000 for _ in range(1000)]
    corners[3][996] = 1
    corners[997][2] = 1
    print(f"[{minimum_area(sparse)}, {minimum_area(lone)}, {minimum_area(corners)}]")
    total = 0
    check = 0
    for _ in range(3000):
        rows = 1 + next_random(seed) % 8
        cols = 1 + next_random(seed) % 8
        odds = 2 + next_random(seed) % 8
        area = minimum_area(draw_grid(rows, cols, odds, seed))
        total += area
        check = (check * 31 + area) % 1000000007
    print(f"3000 random grids: area sum {total}, checksum {check}")


main()
