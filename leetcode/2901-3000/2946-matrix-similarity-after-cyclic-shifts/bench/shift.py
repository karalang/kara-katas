# LeetCode #2946: Matrix Similarity After Cyclic Shifts -- bench mirror of
# shift.kara (★): every cell compared with the cell `k` along from it.


def are_similar(mat, k):
    for row in mat:
        n = len(row)
        for j in range(n):
            if row[j] != row[(j + k) % n]:
                return False
    return True


seed = 2946


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count = 10000
    rounds = 10
    cases = []
    for _ in range(count):
        mat = []
        for _ in range(25):
            base = [1 + next_random() % 25 for _ in range(5)]
            mat.append([base[j % 5] for j in range(25)])
        k = 1 + next_random() % 50 if next_random() % 4 == 0 else 5 * (1 + next_random() % 10)
        cases.append((mat, k))
    check = 0
    for rnd in range(rounds):
        for mat, k in cases:
            same = 1 if are_similar(mat, k) else 0
            check = (check * 31 + same + rnd) % 1000000007
    print(f"{count} matrices of 25 x 25, {rounds} rounds: checksum {check}")


main()
