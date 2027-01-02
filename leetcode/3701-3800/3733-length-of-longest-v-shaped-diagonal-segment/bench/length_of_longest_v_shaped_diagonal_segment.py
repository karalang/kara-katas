# Bench for LeetCode #3733: the star
# arm on 200 cases generated in the
# loop, each a 40x40 grid with values
# in 0..2, from the LCG seeded 3733
# (state = (state * 1103515245 +
# 12345) % 2147483648, draw = state //
# 65536, cell = draw % 3, row-major),
# continuing across cases. Each case
# runs the directional DP tables over
# (direction, turned, length parity);
# generation is inside the timed
# region for every implementation. The
# sink folds each answer with
# fold(check, ans) = ((check * 131 +
# ans) % 1000000007 + 1000000007) %
# 1000000007 and prints "200 cases:
# checksum N".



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


def main():
    seed = 3733
    check = 0
    for _case in range(200):
        grid = []
        for _i in range(40):
            row = []
            for _j in range(40):
                seed = (seed * 1103515245
                        + 12345) % 2147483648
                row.append(seed // 65536 % 3)
            grid.append(row)
        check = ((check * 131
                  + len_of_v_diagonal(grid))
                 % 1000000007
                 + 1000000007) % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
