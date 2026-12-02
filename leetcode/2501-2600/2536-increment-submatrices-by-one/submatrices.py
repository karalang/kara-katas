# LeetCode #2536: Increment Submatrices by One -- Python mirror of the ★
# arm (submatrices.kara): a difference matrix, then its prefix sums.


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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_queries(n, count):
    queries = []
    for _ in range(count):
        a = next_random() % n
        b = next_random() % n
        c = next_random() % n
        d = next_random() % n
        queries.append([min(a, b), min(c, d), max(a, b), max(c, d)])
    return queries


def checksum(mat):
    check = 0
    for row in mat:
        for v in row:
            check = (check * 31 + v + 1) % 1000000007
    return check


def show(mat):
    return "[" + ",".join("[" + ",".join(str(v) for v in row) + "]" for row in mat) + "]"


def main():
    global seed
    fixed = [
        (3, [[1, 1, 2, 2], [0, 0, 1, 1]]),
        (2, [[0, 0, 1, 1]]),
        (1, [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]),
        (3, [[0, 0, 0, 2], [2, 0, 2, 2], [0, 0, 2, 0], [0, 2, 2, 2]]),
        (4, [[1, 1, 1, 1], [0, 0, 3, 3], [3, 3, 3, 3]]),
        (3, [[0, 1, 2, 1], [1, 0, 1, 2]]),
    ]
    for n, queries in fixed:
        print(f"n = {n} -> {show(range_add_queries(n, queries))}")
    seed = 2536
    for count, most_n, most_q in [(2000, 6, 8), (40, 100, 1000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = next_random() % most_n + 1
            q = next_random() % most_q + 1
            queries = random_queries(n, q)
            mat = range_add_queries(n, queries)
            for row in mat:
                total += sum(row)
            check = (check * 131 + checksum(mat)) % 1000000007
        print(f"{count} random cases of n to {most_n} and up to {most_q} queries: total {total}, checksum {check}")


main()
