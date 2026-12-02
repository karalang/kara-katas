# LeetCode #2545: Sort the Students by Their Kth Score -- the ★ arm's
# sort by the negated kth score, benched; mirrors students.kara.

MOD = 1000000007


def sort_the_students(score, k):
    score.sort(key=lambda row: -row[k])
    return score


seed = 2545


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    matrices = []
    for _ in range(100):
        values = list(range(1, 5001))
        for i in range(4999, 0, -1):
            hi = next_random()
            j = (hi * 32768 + next_random()) % (i + 1)
            values[i], values[j] = values[j], values[i]
        matrices.append([[values[r * 20 + c] * 20 for c in range(20)] for r in range(250)])
    count = len(matrices)
    check = 0
    for p in range(200):
        for a in range(count):
            x = next_random() % 250
            y = next_random() % 250
            matrices[a][x], matrices[a][y] = matrices[a][y], matrices[a][x]
        start = check % count
        for i in range(count):
            k = next_random() % 20
            rows = sort_the_students([list(r) for r in matrices[(start + i) % count]], k)
            for row in rows:
                check = (check * 31 + row[0] * 7 + row[k] + p) % MOD
    print(f"200 passes over 100 matrices of 250 by 20: checksum {check}")


main()
