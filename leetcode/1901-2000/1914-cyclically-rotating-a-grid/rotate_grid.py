# LeetCode #1914: Cyclically Rotating a Grid --
# the ★ arm in Python


def rotate_grid(grid, k):
    m, n = len(grid), len(grid[0])
    out = [row[:] for row in grid]
    for layer in range(min(m, n) // 2):
        top, left, bottom, right = layer, layer, m - 1 - layer, n - 1 - layer
        cells = [(top, j) for j in range(left, right)]
        cells += [(i, right) for i in range(top, bottom)]
        cells += [(bottom, j) for j in range(right, left, -1)]
        cells += [(i, left) for i in range(bottom, top, -1)]
        length = len(cells)
        shift = k % length
        for p in range(length):
            i, j = cells[p]
            si, sj = cells[(p + shift) % length]
            out[i][j] = grid[si][sj]
    return out


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def grid_of(m, n, seed, top):
    return [[1 + next_random(seed) % top for _ in range(n)] for _ in range(m)]


def fold(check, grid):
    c = check
    for row in grid:
        for x in row:
            c = (c * 31 + x) % 1000000007
    return c


def main():
    one = [[40, 10], [30, 20]]
    two = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    print(f"{rotate_grid(one, 1)} {rotate_grid(two, 2)}")
    seed = [1914]
    square = [[1, 2], [3, 4]]
    wide = [[1, 2, 3, 4, 5, 6], [7, 8, 9, 10, 11, 12]]
    tall = [[2 * i + 1, 2 * i + 2] for i in range(6)]
    print(f"{rotate_grid(square, 4)} {rotate_grid(square, 1000000000)} {rotate_grid(wide, 3)} {rotate_grid(tall, 3)}")
    sixteen = [[4 * i + j + 1 for j in range(4)] for i in range(4)]
    rect = [[6 * i + j + 1 for j in range(6)] for i in range(4)]
    print(f"{rotate_grid(sixteen, 12)} {rotate_grid(rect, 5)}")
    big = grid_of(50, 50, seed, 5000)
    print(f"the most: {fold(0, rotate_grid(big, 1000000000))} {fold(0, rotate_grid(big, 1))}")
    same = 0
    check = 0
    for _ in range(3000):
        m = 2 + 2 * (next_random(seed) % 4)
        n = 2 + 2 * (next_random(seed) % 4)
        grid = grid_of(m, n, seed, 9)
        k = 1 + next_random(seed) % 40
        turned = rotate_grid(grid, k)
        if turned == grid:
            same += 1
        check = fold(check, turned)
    print(f"3000 random cases: {same} left as they were, checksum {check}")


main()
