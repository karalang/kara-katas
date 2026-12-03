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
    cases = [
        [[1, 0, 0], [0, 0, 0], [0, 0, 1]],
        [[0, 1], [0, 1], [0, 0]],
        [[1], [0]],
        [[1]],
        [[1, 0, 1, 1, 0, 1]],
        [[(r + c) % 2 for c in range(4)] for r in range(4)],
    ]
    print("[" + ", ".join(str(min_flips(g)) for g in cases) + "]")
    seed = [3239]
    wide = random_grid(1, 200000, 2, seed)
    tall = random_grid(200000, 1, 3, seed)
    square = random_grid(400, 500, 2, seed)
    print(f"[{min_flips(wide)}, {min_flips(tall)}, {min_flips(square)}]")
    total = 0
    check = 0
    for _ in range(3000):
        m = 1 + next_random(seed) % 9
        n = 1 + next_random(seed) % 9
        one_in = 1 + next_random(seed) % 4
        grid = random_grid(m, n, one_in, seed)
        flips = min_flips(grid)
        total += flips
        check = (check * 31 + flips * 100 + m * 10 + n) % 1000000007
    print(f"3000 random grids: flip sum {total}, checksum {check}")


main()
