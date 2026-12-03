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
    # 30 grids of up to 200000 cells, the constraints' most, 100 to 999
    # rows, a 1 one time in 2 to 5; all drawn before any is answered,
    # each answered 8 rounds over
    seed = [3240]
    grids = []
    for _ in range(30):
        m = 100 + next_random(seed) % 900
        one_in = 2 + next_random(seed) % 4
        grids.append(random_grid(m, 200000 // m, one_in, seed))
    total = 0
    check = 0
    for _ in range(8):
        for grid in grids:
            flips = min_flips(grid)
            total += flips
            check = (check * 31 + flips) % 1000000007
    print(f"30 grids of up to 200000 cells, 8 rounds: flip sum {total}, checksum {check}")


main()
