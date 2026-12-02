# LeetCode #1947 bench: ten surveys of 8 students, 8 mentors and 8
# questions built once, then 50000 calls of the ★ arm, each on the survey
# the checksum so far picks.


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


seed = 1947


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_answers():
    return [[next_random() % 2 for _ in range(8)] for _ in range(8)]


def main():
    students, mentors = [], []
    for _ in range(10):
        students.append(random_answers())
        mentors.append(random_answers())
    check = 0
    for _ in range(50000):
        k = check % 10
        check = (check * 31 + max_compatibility_sum(students[k], mentors[k]) + 1) % 1000000007
    print(f"50000 calls: checksum {check}")


main()
