# LeetCode #1947: Maximum Compatibility Score Sum -- the ★ arm in Python


def max_compatibility_sum(students, mentors):
    # every pair's score counted once; then best[mask] is the most the first
    # popcount(mask) students can score with the mentors in mask
    m = len(students)
    n = len(students[0])
    score = [[sum(1 for k in range(n) if students[i][k] == mentors[j][k]) for j in range(m)] for i in range(m)]
    full = 1 << m
    best = [0] * full
    for mask in range(full):
        i = bin(mask).count("1")
        if i == m:
            continue
        for j in range(m):
            if mask & (1 << j) == 0:
                nxt = mask | (1 << j)
                best[nxt] = max(best[nxt], best[mask] + score[i][j])
    return best[full - 1]


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_answers(m, n):
    return [[next_random() % 2 for _ in range(n)] for _ in range(m)]


def main():
    global seed
    a = max_compatibility_sum([[1, 1, 0], [1, 0, 1], [0, 0, 1]], [[1, 0, 0], [0, 0, 1], [1, 1, 0]])
    b = max_compatibility_sum([[0, 0], [0, 0], [0, 0]], [[1, 1], [1, 1], [1, 1]])
    print(a, b)
    seed = 1947
    some = random_answers(8, 8)
    reversed_ = some[::-1]
    eye = [[1 if i == k else 0 for k in range(8)] for i in range(8)]
    anti = [[0 if i == k else 1 for k in range(8)] for i in range(8)]
    one = max_compatibility_sum([[1]], [[1]])
    none = max_compatibility_sum([[1]], [[0]])
    print(one, none, max_compatibility_sum(some, reversed_), max_compatibility_sum(eye, anti))
    most = 0
    for _ in range(20):
        s = random_answers(8, 8)
        t = random_answers(8, 8)
        most = most * 100 + max_compatibility_sum(s, t)
        most %= 1000000007
    print(f"the most: 20 surveys of 8, checksum {most}")
    check = 0
    for _ in range(3000):
        m = 1 + next_random() % 6
        n = 1 + next_random() % 6
        s = random_answers(m, n)
        t = random_answers(m, n)
        check = (check * 31 + max_compatibility_sum(s, t)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
