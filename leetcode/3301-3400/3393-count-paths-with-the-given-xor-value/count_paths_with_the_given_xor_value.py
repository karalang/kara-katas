#!/usr/bin/env python3
# LeetCode #3393: Count Paths With the Given XOR Value --
# Python mirror of the star arm: iterative DP over the XOR
# dimension, one rolling row of 16 counts per column, each
# cell shifting its predecessors' counts by XOR-ing in its
# own value.

MOD = 1000000007


def count_paths_with_xor_value(grid, k):
    m = len(grid)
    n = len(grid[0])
    dp = [[0] * 16 for _ in range(n)]
    for i in range(m):
        for j in range(n):
            nxt = [0] * 16
            for x in range(16):
                above = dp[j][x] if i > 0 else 0
                left = dp[j - 1][x] if j > 0 else 0
                base = 1 if i == 0 and j == 0 and x == 0 else 0
                nxt[x ^ grid[i][j]] = (above + left + base) % MOD
            dp[j] = nxt
    return dp[n - 1][k]


def fold_check(check, got):
    return (check * 131 + got) % MOD


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_grid(seed, m, n):
    grid = []
    for _i in range(m):
        row = []
        for _j in range(n):
            seed, r = next_random(seed)
            row.append(r % 16)
        grid.append(row)
    return seed, grid


def main():
    shown = [
        count_paths_with_xor_value([[2, 1, 5], [7, 10, 0], [12, 6, 4]], 11),
        count_paths_with_xor_value([[1, 3, 3, 3], [0, 3, 3, 2], [3, 0, 1, 1]], 2),
        count_paths_with_xor_value([[1, 1, 1, 2], [3, 0, 3, 2], [3, 0, 2, 2]], 10),
        count_paths_with_xor_value([[5]], 5),
        count_paths_with_xor_value([[5]], 0),
        count_paths_with_xor_value([[0]], 0),
        count_paths_with_xor_value([[1, 2], [4, 8]], 11),
        count_paths_with_xor_value([[1, 2], [4, 8]], 13),
        count_paths_with_xor_value([[3, 3], [3, 3]], 3),
        count_paths_with_xor_value([[1, 2, 4]], 7),
        count_paths_with_xor_value([[1], [2], [4]], 7),
        count_paths_with_xor_value([[0, 0], [0, 0]], 0),
        count_paths_with_xor_value([[15, 15]], 0),
        count_paths_with_xor_value([[15, 15]], 15),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: a 300 x 2 grid at the row constraint
    # (narrow enough that the brute arm's path enumeration
    # still finishes) and a patterned 12 x 12 grid, whose
    # 705432 paths are the brute arm's real workout.
    tall = [[(i * 7 + j * 3) % 16 for j in range(2)] for i in range(300)]
    square = [[(i * 5 + j * 11 + i * j) % 16 for j in range(12)] for i in range(12)]
    print(f"big case: {count_paths_with_xor_value(tall, 4)} "
          f"{count_paths_with_xor_value(square, 5)}")
    # 2000 random cases: 1..6 rows and columns (small enough
    # for the brute arm to enumerate every path), values and
    # k in 0..16.
    seed = 3393
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        m = 1 + r % 6
        seed, r = next_random(seed)
        n = 1 + r % 6
        seed, r = next_random(seed)
        k = r % 16
        seed, grid = random_grid(seed, m, n)
        check = fold_check(check, count_paths_with_xor_value(grid, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
