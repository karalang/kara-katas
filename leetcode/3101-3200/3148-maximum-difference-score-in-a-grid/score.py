# LeetCode #3148 -- the ★ arm's mirror: a path's score is its last cell
# less its first, so each cell's best is itself less the least cell of
# the rectangle up and to its left, not counting itself.


def max_score(grid):
    m = len(grid)
    n = len(grid[0])
    none = None
    least = [[none] * n for _ in range(m)]
    best = None
    for i in range(m):
        for j in range(n):
            candidates = []
            if i > 0:
                candidates.append(least[i - 1][j])
            if j > 0:
                candidates.append(least[i][j - 1])
            if candidates:
                before = min(candidates)
                score = grid[i][j] - before
                best = score if best is None else max(best, score)
                least[i][j] = min(before, grid[i][j])
            else:
                least[i][j] = grid[i][j]
    return best


seed = 3148


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw_grid(m, n, top):
    grid = []
    for _ in range(m):
        row = []
        for _ in range(n):
            a = next_random()
            b = next_random()
            row.append(1 + (a * 32768 + b) % top)
        grid.append(row)
    return grid


def main():
    first = max_score([[9, 5, 7, 3], [8, 9, 6, 1], [6, 7, 14, 3], [2, 5, 3, 1]])
    second = max_score([[4, 3, 2], [3, 2, 1]])
    print(f"{first} {second}")
    square = draw_grid(316, 316, 100000)
    wide = draw_grid(2, 50000, 100000)
    tall = draw_grid(50000, 2, 100000)
    print(f"large grids: {max_score(square)} {max_score(wide)} {max_score(tall)}")
    check = 0
    total = 0
    for _ in range(3000):
        m = 2 + next_random() % 5
        n = 2 + next_random() % 5
        got = max_score(draw_grid(m, n, 20))
        total += got
        check = (check * 31 + got + 100) % 1000000007
    print(f"3000 random grids: score sum {total}, checksum {check}")


main()
