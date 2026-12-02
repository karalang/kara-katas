# LeetCode #1901: Find a Peak Element II --
# the ★ arm in Python


def find_peak_grid(mat):
    lo, hi = 0, len(mat) - 1
    while True:
        mid = (lo + hi) // 2
        row = mat[mid]
        j = 0
        for k in range(1, len(row)):
            if row[k] > row[j]:
                j = k
        if mid > lo and mat[mid - 1][j] > row[j]:
            hi = mid - 1
        elif mid < hi and mat[mid + 1][j] > row[j]:
            lo = mid + 1
        else:
            return [mid, j]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_grid(m, n, top, seed):
    mat = []
    for i in range(m):
        row = []
        for j in range(n):
            v = 1 + next_random(seed) % top
            while (i > 0 and mat[i - 1][j] == v) or (j > 0 and row[j - 1] == v):
                v = 1 + next_random(seed) % top
            row.append(v)
        mat.append(row)
    return mat


def one_peak(m, n, ci, cj):
    return [[100000 - abs(i - ci) - abs(j - cj) for j in range(n)] for i in range(m)]


def is_peak(mat, p):
    i, j = p
    v = mat[i][j]
    return (i == 0 or mat[i - 1][j] < v) and (i == len(mat) - 1 or mat[i + 1][j] < v) and (j == 0 or mat[i][j - 1] < v) and (j == len(mat[0]) - 1 or mat[i][j + 1] < v)


def show(b):
    return "true" if b else "false"


def main():
    first = [[1, 4], [3, 2]]
    second = [[10, 20, 15], [21, 30, 14], [7, 16, 32]]
    print(f"{show(is_peak(first, find_peak_grid(first)))} {show(is_peak(second, find_peak_grid(second)))}")
    edges = [[[7]], [[1, 2, 3, 4]], [[4], [3], [2], [1]], [[1, 3, 1]], [[1, 2], [4, 3]], one_peak(3, 3, 1, 1), one_peak(4, 5, 3, 0)]
    print(" ".join(str(find_peak_grid(g)) for g in edges))
    seed = [1901]
    big = one_peak(500, 500, 317, 123)
    wild = random_grid(500, 500, 100000, seed)
    row = one_peak(1, 500, 0, 499)
    column = one_peak(500, 1, 250, 0)
    print(f"the most: {find_peak_grid(big)} {show(is_peak(wild, find_peak_grid(wild)))} {find_peak_grid(row)} {find_peak_grid(column)}")
    good = 0
    check = 0
    for c in range(3000):
        m = 1 + next_random(seed) % 8
        n = 1 + next_random(seed) % 8
        if c % 2 == 0:
            mat = random_grid(m, n, 4, seed)
            v = 1 if is_peak(mat, find_peak_grid(mat)) else 0
        else:
            ci = next_random(seed) % m
            cj = next_random(seed) % n
            p = find_peak_grid(one_peak(m, n, ci, cj))
            v = 2 + p[0] * 8 + p[1] if p == [ci, cj] else 0
        if v > 0:
            good += 1
        check = (check * 31 + v) % 1000000007
    print(f"3000 random cases: {good} answered with a peak, checksum {check}")


main()
