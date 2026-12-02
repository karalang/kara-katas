# LeetCode #2536 bench, Python: the ★ arm (a difference matrix, then its
# prefix sums) over 20 cases of n = 500 and 10000 queries, 30 passes.


def range_add_queries(n, queries):
    diff = [[0] * (n + 1) for _ in range(n + 1)]
    for row1, col1, row2, col2 in queries:
        diff[row1][col1] += 1
        diff[row1][col2 + 1] -= 1
        diff[row2 + 1][col1] -= 1
        diff[row2 + 1][col2 + 1] += 1
    mat = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            above = mat[i - 1][j] if i > 0 else 0
            left = mat[i][j - 1] if j > 0 else 0
            corner = mat[i - 1][j - 1] if i > 0 and j > 0 else 0
            mat[i][j] = diff[i][j] + above + left - corner
    return mat


seed = 2536


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


cases = []
for _ in range(20):
    queries = []
    for _ in range(10000):
        a = next_random() % 500
        b = next_random() % 500
        c = next_random() % 500
        d = next_random() % 500
        queries.append((min(a, b), min(c, d), max(a, b), max(c, d)))
    cases.append(queries)
check = 0
for p in range(30):
    start = check % 20
    for k in range(20):
        mat = range_add_queries(500, cases[(start + k) % 20])
        s = 0
        for row in mat:
            for v in row:
                s = (s * 31 + v) % 1000000007
        check = (check * 131 + s + p) % 1000000007
print(f"30 passes over 20 cases of n = 500 and 10000 queries: checksum {check}")
