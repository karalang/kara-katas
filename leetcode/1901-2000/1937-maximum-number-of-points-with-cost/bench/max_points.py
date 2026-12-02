# LeetCode #1937: Maximum Number of Points with Cost -- the bench in Python


def max_points(points):
    n = len(points[0])
    dp = list(points[0])
    nxt = [0] * n
    for r in range(1, len(points)):
        row = points[r]
        run = dp[0]
        for c in range(n):
            run = max(run - 1, dp[c])
            nxt[c] = run
        run = dp[n - 1]
        for c in range(n - 1, -1, -1):
            run = max(run - 1, dp[c])
            nxt[c] = max(nxt[c], run)
        for c in range(n):
            dp[c] = nxt[c] + row[c]
    return max(dp)


seed = 1937


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


grids = []
for _ in range(10):
    g = []
    for _ in range(400):
        row = []
        for _ in range(250):
            a = next_random()
            b = next_random()
            row.append((a * 32768 + b) % 100001)
        g.append(row)
    grids.append(g)
check = 0
for _ in range(500):
    check = (check * 31 + max_points(grids[check % 10]) + 1) % 1000000007
print(f"500 calls: checksum {check}")
