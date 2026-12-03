# LeetCode #3239 -- rows and columns are made palindromic apart: each
# pair of cells mirrored in a row costs one flip when they differ, and
# likewise down a column. Two pointers walk in from both ends of every
# row and every column, and the cheaper total is the answer. O(m n)


def min_flips(grid):
    m, n = len(grid), len(grid[0])
    rows = 0
    for r in range(m):
        i, j = 0, n - 1
        while i < j:
            if grid[r][i] != grid[r][j]:
                rows += 1
            i += 1
            j -= 1
    columns = 0
    for c in range(n):
        i, j = 0, m - 1
        while i < j:
            if grid[i][c] != grid[j][c]:
                columns += 1
            i += 1
            j -= 1
    return min(rows, columns)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_grid(m, n, one_in, seed):
    return [[1 if next_random(seed) % one_in == 0 else 0 for _ in range(n)] for _ in range(m)]


def main():
    # 30 grids of up to 200000 cells, the constraints' most, 100 to 999
    # rows, a 1 one time in 2 to 5; all drawn before any is answered,
    # each answered 4 rounds over
    seed = [3239]
    grids = []
    for _ in range(30):
        m = 100 + next_random(seed) % 900
        one_in = 2 + next_random(seed) % 4
        grids.append(random_grid(m, 200000 // m, one_in, seed))
    total = 0
    check = 0
    for _ in range(4):
        for grid in grids:
            flips = min_flips(grid)
            total += flips
            check = (check * 31 + flips) % 1000000007
    print(f"30 grids of up to 200000 cells, 4 rounds: flip sum {total}, checksum {check}")


main()
