# LeetCode #3070 -- the ★ arm's mirror: the 2D prefix sums, each from the
# one above, the one to the left, the one diagonally before and the
# cell, and a count of those at most k.


def count_submatrices(grid, k):
    rows, cols = len(grid), len(grid[0])
    prefix = [[0] * (cols + 1) for _ in range(rows + 1)]
    count = 0
    for i in range(rows):
        for j in range(cols):
            prefix[i + 1][j + 1] = prefix[i][j + 1] + prefix[i + 1][j] - prefix[i][j] + grid[i][j]
            if prefix[i + 1][j + 1] <= k:
                count += 1
    return count


seed = 3070


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    ex1 = count_submatrices([[7, 6, 3], [6, 6, 1]], 18)
    ex2 = count_submatrices([[7, 2, 9], [1, 5, 0], [2, 6, 6]], 20)
    print(f"{ex1} {ex2}")
    ones = [[1] * 1000 for _ in range(1000)]
    heavy = [[nr() % 1001 for _ in range(1000)] for _ in range(1000)]
    print(f"{count_submatrices(ones, 250000)} {count_submatrices(heavy, 100000000)}")
    total = 0
    check = 0
    for _ in range(3000):
        rows = 1 + nr() % 20
        cols = 1 + nr() % 20
        top = [2, 11, 1001][nr() % 3]
        grid = [[nr() % top for _ in range(cols)] for _ in range(rows)]
        s = sum(sum(row) for row in grid)
        hi = nr()
        k = 1 + (hi * 32768 + nr()) % (s + 1)
        count = count_submatrices(grid, k)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"3000 random grids: {total} submatrices, checksum {check}")


main()
