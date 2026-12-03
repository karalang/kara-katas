# LeetCode #3240 -- with every row and every column a palindrome, the
# cells fall into groups of four mirrored across both middles, each
# made all 0s or all 1s for the fewer flips. An odd middle row or
# column pairs its cells two by two; a pair that differs costs a flip,
# and the pairs of 1s must hold a multiple of four 1s, which costs 2
# more only when no differing pair can be turned to fix the count. The
# centre cell of an odd by odd grid must be 0. O(m n)


def min_flips(grid):
    m, n = len(grid), len(grid[0])
    flips = 0
    for i in range(m // 2):
        for j in range(n // 2):
            ones = grid[i][j] + grid[i][n - 1 - j] + grid[m - 1 - i][j] + grid[m - 1 - i][n - 1 - j]
            flips += min(ones, 4 - ones)
    differing = 0
    paired_ones = 0
    if m % 2 == 1:
        row = m // 2
        for j in range(n // 2):
            if grid[row][j] != grid[row][n - 1 - j]:
                differing += 1
            elif grid[row][j] == 1:
                paired_ones += 2
    if n % 2 == 1:
        column = n // 2
        for i in range(m // 2):
            if grid[i][column] != grid[m - 1 - i][column]:
                differing += 1
            elif grid[i][column] == 1:
                paired_ones += 2
    flips += differing if differing > 0 else paired_ones % 4
    if m % 2 == 1 and n % 2 == 1:
        flips += grid[m // 2][n // 2]
    return flips


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_grid(m, n, one_in, seed):
    return [[1 if next_random(seed) % one_in == 0 else 0 for _ in range(n)] for _ in range(m)]


def main():
    cases = [
        [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
        [[0, 1], [0, 1], [0, 0]],
        [[1], [1]],
        [[1]],
        [[1, 1, 1, 1, 1, 1]],
        [[0, 1, 0], [1, 0, 1], [0, 1, 0], [1, 0, 1], [0, 1, 0]],
        [[(r + c) % 2 for c in range(5)] for r in range(5)],
    ]
    print("[" + ", ".join(str(min_flips(g)) for g in cases) + "]")
    seed = [3240]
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
