# LeetCode #3142 -- the ★ arm's mirror: every cell checked against the
# one below it, which must be equal, and the one to its right, which
# must differ.


def satisfies_conditions(grid):
    m = len(grid)
    n = len(grid[0])
    for i in range(m):
        for j in range(n):
            if i + 1 < m and grid[i][j] != grid[i + 1][j]:
                return False
            if j + 1 < n and grid[i][j] == grid[i][j + 1]:
                return False
    return True



seed = 3142


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    grids = []
    for _ in range(2000):
        first = []
        for j in range(10):
            digit = next_random() % 10
            if j > 0 and digit == first[j - 1]:
                digit = (digit + 1) % 10
            first.append(digit)
        grid = [list(first) for _ in range(10)]
        if next_random() % 4 == 0:
            grid[9][9] = (grid[9][9] + 1) % 10
        grids.append(grid)
    held = 0
    check = 0
    for _ in range(200):
        for case, grid in enumerate(grids):
            if satisfies_conditions(grid):
                held += 1
                check = (check * 31 + case) % 1000000007
    print(f"2000 grids of 10 by 10, 200 rounds: {held} satisfy, checksum {check}")


main()
