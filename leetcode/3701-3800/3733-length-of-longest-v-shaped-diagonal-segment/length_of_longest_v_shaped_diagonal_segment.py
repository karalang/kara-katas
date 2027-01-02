# LeetCode #3733: Length of Longest
# V-Shaped Diagonal Segment -- the
# star arm mirrored in Python.
# Directional DP tables over
# (direction, turned, length parity):
# directions numbered clockwise
# SE, SW, NW, NE, so a leg arriving
# along d after turning came from
# (d + 3) % 4 before its turn cell.
# The output is byte-identical to
# the Kara arms.


def len_of_v_diagonal(grid):
    n = len(grid)
    if n == 0:
        return 0
    m = len(grid[0])
    if m == 0:
        return 0
    drs = [1, 1, -1, -1]
    dcs = [1, -1, -1, 1]
    nm = n * m
    tab = [0] * (16 * nm)
    ans = 0
    for turned in range(2):
        for d in range(4):
            dr, dc = drs[d], dcs[d]
            rows = range(n) if dr > 0 \
                else range(n - 1, -1, -1)
            cols = range(m) if dc > 0 \
                else range(m - 1, -1, -1)
            for i in rows:
                for j in cols:
                    v = grid[i][j]
                    if turned == 0 and v == 1:
                        base = ((d * 2) * 2 + 1) * nm
                        tab[base + i * m + j] = 1
                        ans = max(ans, 1)
                    elif v != 1:
                        qi, qj = i - dr, j - dc
                        if 0 <= qi < n \
                                and 0 <= qj < m:
                            p = 1 if v == 2 else 0
                            if turned == 0:
                                base = ((d * 2) * 2
                                        + p) * nm
                                cand = tab[base
                                           + qi * m
                                           + qj]
                            else:
                                base = (((d * 2 + 1)
                                         * 2 + p)
                                        * nm)
                                cand = tab[base
                                           + qi * m
                                           + qj]
                                prev_d = (d + 3) % 4
                                base2 = ((prev_d * 2)
                                         * 2 + p) * nm
                                cand = max(
                                    cand,
                                    tab[base2 + qi * m
                                        + qj])
                            if cand > 0:
                                base = (((d * 2
                                          + turned)
                                         * 2 + (1 - p))
                                        * nm)
                                tab[base + i * m + j] \
                                    = cand + 1
                                ans = max(ans,
                                          cand + 1)
    return ans


def fold(check, val):
    return ((check * 131 + val) % 1000000007
            + 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_grid(rows, cols, rng):
    return [[rng.next() % 3
             for _ in range(cols)]
            for _ in range(rows)]


def main():
    cases = [
        [[2, 2, 1, 2, 2], [2, 0, 2, 2, 0],
         [2, 0, 1, 1, 0], [1, 0, 2, 2, 2],
         [2, 0, 0, 2, 2]],
        [[2, 2, 2, 2, 2], [2, 0, 2, 2, 0],
         [2, 0, 1, 1, 0], [1, 0, 2, 2, 2],
         [2, 0, 0, 2, 2]],
        [[1, 2, 2, 2, 2], [2, 2, 2, 2, 0],
         [2, 0, 0, 0, 0], [0, 0, 2, 2, 2],
         [2, 0, 0, 2, 0]],
        [[1]],
        [[0]],
        [[2]],
        [[0, 2, 0], [2, 0, 2]],
        [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
        [[1, 2, 0, 2, 0]],
        [[1], [2], [0], [2]],
        [[1, 0], [0, 2]],
        [[1, 0], [0, 0]],
        [[1, 0, 0], [0, 2, 0], [0, 0, 2]],
        [[1, 0, 0], [0, 2, 0], [0, 0, 0]],
        [[0, 0, 0, 0, 0], [0, 0, 0, 0, 0],
         [1, 0, 0, 0, 0], [0, 2, 0, 2, 0],
         [0, 0, 0, 0, 0]],
        [[1, 1, 1, 1, 1, 1],
         [2, 2, 2, 2, 2, 2],
         [0, 0, 0, 0, 0, 0],
         [2, 2, 2, 2, 2, 2],
         [0, 0, 0, 0, 0, 0],
         [2, 2, 2, 2, 2, 2]],
        [],
        [[]],
        [[0, 0, 0], [0, 2, 0], [0, 0, 1]],
        [[0, 0, 0], [0, 2, 0], [1, 0, 0]],
        [[1, 0, 0], [0, 0, 0], [0, 0, 2]],
    ]
    print(" ".join(
        str(len_of_v_diagonal(g))
        for g in cases))
    rng = Lcg(3733)
    big = 0
    for _ in range(200):
        big = fold(big, len_of_v_diagonal(
            gen_grid(24, 24, rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3733)
    check = 0
    for _ in range(1000):
        rows = 1 + rng.next() % 8
        cols = 1 + rng.next() % 8
        check = fold(check, len_of_v_diagonal(
            gen_grid(rows, cols, rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
