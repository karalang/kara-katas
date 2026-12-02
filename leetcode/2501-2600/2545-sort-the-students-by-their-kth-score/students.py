# LeetCode #2545: Sort the Students by Their Kth Score -- Python mirror
# of the ★ arm (students.kara): the rows sorted by their kth score,
# highest first.


def sort_the_students(score, k):
    return sorted(score, key=lambda row: -row[k])


seed = 2545


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def matrix(m, n):
    # 1 to m * n shuffled, each times the largest step that stays within 10^5
    values = list(range(1, m * n + 1))
    for i in range(m * n - 1, 0, -1):
        j = next_random() % (i + 1)
        values[i], values[j] = values[j], values[i]
    step = 100000 // (m * n)
    return [[values[r * n + c] * step for c in range(n)] for r in range(m)]


def show(rows):
    return "[" + ", ".join("[" + ", ".join(map(str, r)) + "]" for r in rows) + "]"


fixed = [
    ([[10, 6, 9, 1], [7, 5, 11, 2], [4, 8, 3, 15]], 2),
    ([[3, 4], [5, 6]], 0),
    ([[1]], 0),
    ([[1, 9], [2, 8], [3, 7]], 1),
    ([[100000, 1], [99999, 2]], 0),
]
for score, k in fixed:
    print(f"{show(score)}, k = {k} -> {show(sort_the_students(score, k))}")
for count, most_m, most_n in [(2000, 6, 4), (20, 250, 20)]:
    check = 0
    for _ in range(count):
        m = next_random() % most_m + 1
        n = next_random() % most_n + 1
        k = next_random() % n
        rows = sort_the_students(matrix(m, n), k)
        for row in rows:
            for v in row:
                check = (check * 31 + v) % 1000000007
    print(f"{count} matrices of up to {most_m} by {most_n}: checksum {check}")
