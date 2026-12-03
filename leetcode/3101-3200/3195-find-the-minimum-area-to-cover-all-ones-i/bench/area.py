# Mirror of area.kara (the ★ arm) and its bench.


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


def main():
    seed = [3195]
    grids = []
    for t in range(4):
        grid = [[0] * 1000 for _ in range(1000)]
        for _ in range(50 * (t + 1)):
            r = next_random(seed) % 1000
            c = next_random(seed) % 1000
            grid[r][c] = 1
        grids.append(grid)
    total = 0
    check = 0
    for _ in range(50):
        for grid in grids:
            area = minimum_area(grid)
            total += area
            check = (check * 31 + area) % 1000000007
    print(f"4 grids of 1000 by 1000, 50 rounds: area sum {total}, checksum {check}")


main()
