# LeetCode #1937: Maximum Number of Points with Cost -- the ★ arm in Python


def max_points(points):
    # dp[c]: the most points with this row's pick at column c, the best from
    # the row above found by a sweep from the left and one from the right
    n = len(points[0])
    dp = list(points[0])
    for r in range(1, len(points)):
        nxt = [0] * n
        run = dp[0]
        for c in range(n):
            run = max(run - 1, dp[c])
            nxt[c] = run
        run = dp[n - 1]
        for c in range(n - 1, -1, -1):
            run = max(run - 1, dp[c])
            nxt[c] = max(nxt[c], run)
        for c in range(n):
            dp[c] = nxt[c] + points[r][c]
    return max(dp)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def grid(rows, cols, top):
    g = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            a = next_random()
            b = next_random()
            row.append((a * 32768 + b) % (top + 1))
        g.append(row)
    return g


def main():
    global seed
    print(max_points([[1, 2, 3], [1, 5, 1], [3, 1, 1]]), max_points([[1, 5], [2, 3], [4, 2]]))
    print(max_points([[7]]), max_points([[1, 9, 3]]), max_points([[1], [2], [3]]), max_points([[10, 0, 0], [0, 0, 10]]), max_points([[5, 0, 0], [0, 0, 1]]))
    seed = 1937
    wide = grid(1, 100000, 100000)
    tall = grid(100000, 1, 100000)
    square = grid(400, 250, 100000)
    print(f"the most: {max_points(wide)} {max_points(tall)} {max_points(square)}")
    check = 0
    for _ in range(3000):
        rows = 1 + next_random() % 5
        cols = 1 + next_random() % 5
        g = grid(rows, cols, 20)
        check = (check * 31 + max_points(g) + 1) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
