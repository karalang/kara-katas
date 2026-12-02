# LeetCode #3070 -- the bench twin of corner.kara.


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
    count, size, rounds = 3, 1000, 10
    grids = [[[nr() % 1001 for _ in range(size)] for _ in range(size)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for grid in grids:
            found = count_submatrices(grid, 50000000 * (rnd + 1))
            check = (check * 31 + found) % 1000000007
    print(f"{count} grids of {size} x {size}, {rounds} rounds: checksum {check}")


main()
