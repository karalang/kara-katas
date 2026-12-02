# LeetCode #1914: Cyclically Rotating a Grid --
# the bench in Python: the ★ arm over 20000 calls, as rotate_grid.kara.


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


def main():
    seed = [1914]
    grids = [[[1 + next_random(seed) % 5000 for _ in range(50)] for _ in range(50)] for _ in range(20)]
    check = 0
    for i in range(20000):
        k = 1 + (check * 7919 + i) % 1000000000
        turned = rotate_grid(grids[(check + i) % 20], k)
        check = (check * 31 + turned[i % 50][(i // 50) % 50] + turned[49 - i % 50][0]) % 1000000007
    print(f"20000 calls: checksum {check}")


main()
