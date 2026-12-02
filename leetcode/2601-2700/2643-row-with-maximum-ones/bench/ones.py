# LeetCode #2643: Row With Maximum Ones -- the ★ arm in Python, benched:
# each row's ones counted by summing it, a row kept only when its count is
# strictly larger, and the same workload as ones.kara.

seed = 2643


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def row_and_maximum_ones(mat):
    best_row, best = 0, -1
    for i, row in enumerate(mat):
        ones = 0
        for x in row:
            ones += x
        if ones > best:
            best_row, best = i, ones
    return [best_row, best]


def main():
    n = 300
    mat = [[next_random() % 2 for _ in range(n)] for _ in range(n)]
    check = 0
    for p in range(15000):
        for _ in range(100):
            i = next_random() % n
            j = next_random() % n
            mat[i][j] = 1 - mat[i][j]
        a = row_and_maximum_ones(mat)
        check = (check * 1009 + a[0] * 401 + a[1] + p) % 1000000007
    print(f"15000 passes over a 300 by 300 grid: checksum {check}")


main()
