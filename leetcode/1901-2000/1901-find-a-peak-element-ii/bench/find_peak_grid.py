# LeetCode #1901: Find a Peak Element II --
# the bench in Python: the ★ arm over 100000 calls on 20 grids of 500 by
# 500, each row 200 above the one before it or, in every second grid, below
# it, built once, each call's grid drawn from the checksum so far.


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


seed = 1901


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    grids = []
    for g in range(20):
        mat = []
        for i in range(500):
            row = []
            base = (i if g % 2 == 0 else 499 - i) * 200
            for j in range(500):
                v = base + 1 + next_random() % 199
                while (i > 0 and mat[i - 1][j] == v) or (j > 0 and row[j - 1] == v):
                    v = base + 1 + next_random() % 199
                row.append(v)
            mat.append(row)
        grids.append(mat)
    check = 0
    for call in range(100000):
        p = find_peak_grid(grids[(check * 7 + call) % 20])
        check = (check * 31 + p[0] * 500 + p[1]) % 1000000007
    print(f"100000 calls: checksum {check}")


main()
