# LeetCode #2946: Matrix Similarity After Cyclic Shifts -- mirror of
# shift.kara (★): every cell compared with the cell `k` along from it,
# cyclically.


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


def b(x):
    return "true" if x else "false"


def main():
    print(f"{b(are_similar([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 4))} {b(are_similar([[1, 2, 1, 2], [5, 5, 5, 5], [6, 3, 6, 3]], 2))} {b(are_similar([[2, 2], [2, 2]], 3))}")
    wide = [[1 + (i + j) % 5 for j in range(25)] for i in range(25)]
    print(f"{b(are_similar(wide, 50))} {b(are_similar(wide, 49))}")
    similar = 0
    check = 0
    for c in range(20000):
        m = 1 + next_random() % 25
        n = 1 + next_random() % 25
        period = 1 + next_random() % n
        while n % period != 0:
            period += 1
        kinds = 1 + next_random() % 25
        mat = []
        for _ in range(m):
            base = [1 + next_random() % kinds for _ in range(period)]
            mat.append([base[j % period] for j in range(n)])
        if next_random() % 4 == 0:
            r = next_random() % m
            j = next_random() % n
            mat[r][j] = 1 + next_random() % 25
        k = 1 + next_random() % 50
        if are_similar(mat, k):
            similar += 1
            check = (check * 31 + c) % 1000000007
    print(f"20000 random matrices: {similar} similar, checksum {check}")


main()
