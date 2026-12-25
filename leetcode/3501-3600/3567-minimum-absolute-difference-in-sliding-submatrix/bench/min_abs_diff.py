# LeetCode #3567 bench -- Python: the
# star arm (a sorted set per window,
# then an adjacent-gap scan stopping
# at a gap of 1) on 4 grids of 64x64
# at k = 12 generated in the loop from
# the LCG (seed 3567), entries
# -100000..=100000. The grids are
# deliberately beyond the constraint
# size (30x30) so the compiled mirrors
# run for a few hundred milliseconds;
# at 30x30 the whole workload would be
# over in single-digit milliseconds.
# Each of the 53x53 windows per grid
# inserts 144 values into its set.
# Generation is inside the timed
# region. The checksum folds every
# answer cell in row-major order:
# check = (check * 131 + got) %
# 1000000007. The sorted set is
# sorted({...}) per window; the LCG is
# inlined in the generation loop,
# since a per-cell Python function
# call would measure interpreter call
# overhead rather than the algorithm.

def min_abs_diff(grid, k):
    m = len(grid)
    n = len(grid[0])
    ans = []
    for i in range(m - k + 1):
        row = []
        for j in range(n - k + 1):
            vals = sorted({grid[i + di][j + dj]
                           for di in range(k)
                           for dj in range(k)})
            best = 0
            for t in range(1, len(vals)):
                gap = vals[t] - vals[t - 1]
                if best == 0 or gap < best:
                    best = gap
                if best == 1:
                    break
            row.append(best)
        ans.append(row)
    return ans


def main():
    seed = 3567
    check = 0
    for _case in range(4):
        grid = []
        for _i in range(64):
            row = []
            append = row.append
            for _j in range(64):
                seed = (seed * 1103515245 + 12345) \
                    % 2147483648
                append((seed // 65536) % 200001
                       - 100000)
            grid.append(row)
        for row in min_abs_diff(grid, 12):
            for got in row:
                check = (check * 131 + got) \
                    % 1000000007
    print(f"4 cases: checksum {check}")


if __name__ == "__main__":
    main()
