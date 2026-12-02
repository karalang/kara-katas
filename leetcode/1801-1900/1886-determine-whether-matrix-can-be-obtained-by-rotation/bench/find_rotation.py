# LeetCode #1886: Determine Whether Matrix Can Be Obtained By Rotation -- the
# bench in Python: the same ★ algorithm and workload as find_rotation.kara.


def find_rotation(mat, target):
    n = len(mat)
    turns = [True, True, True, True]
    for i in range(n):
        for j in range(n):
            v = mat[i][j]
            if target[i][j] != v:
                turns[0] = False
            if target[j][n - 1 - i] != v:
                turns[1] = False
            if target[n - 1 - i][n - 1 - j] != v:
                turns[2] = False
            if target[n - 1 - j][i] != v:
                turns[3] = False
    return any(turns)


seed = 1886


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    n = 10
    cases = []
    for _ in range(1000):
        mat = [[next_random() % 2 for _ in range(n)] for _ in range(n)]
        target = [row[:] for row in mat]
        for _ in range(next_random() % 4):
            r = [[0] * n for _ in range(n)]
            for i in range(n):
                for j in range(n):
                    r[j][n - 1 - i] = target[i][j]
            target = r
        if next_random() % 2 == 0:
            cell = next_random() % (n * n)
            target[cell // n][cell % n] = 1 - target[cell // n][cell % n]
        cases.append((mat, target))
    check = 0
    for call in range(1000000):
        mat, target = cases[(check * 7 + call) % 1000]
        check = (check * 31 + (2 if find_rotation(mat, target) else 1)) % 1000000007
    print(f"1000000 calls: checksum {check}")


main()
