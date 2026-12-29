#!/usr/bin/env python3
# Bench for LeetCode #3643: the star arm on
# 1000 queries, each a 50x50 grid at the
# constraint ceiling (m = n = 50, the largest
# the constraints allow), generated in the
# loop from the LCG seeded 3643 -- state =
# (state * 1103515245 + 12345) % 2147483648,
# draw = state / 65536 -- continuing across
# queries. Each query draws 2500 values
# uniform in 1..100, inside the constraint
# range, then flips the whole grid as the
# square at x = y = 0 with k = 50, the largest
# square that fits, so the two row pointers
# swap 25 row pairs of 50 cells on every
# query. Generation is inside the timed region
# for every implementation. The sink folds
# every output cell in row-major order as
# check = (check * 131 + ans) % 1000000007
# and prints "1000 cases: checksum N".
#


def reverse_submatrix(grid, x, y, k):
    out = [row[:] for row in grid]
    top = x
    bottom = x + k - 1
    while top < bottom:
        for j in range(y, y + k):
            tmp = out[top][j]
            out[top][j] = out[bottom][j]
            out[bottom][j] = tmp
        top += 1
        bottom -= 1
    return out


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3643)
    check = 0
    for _q in range(1000):
        grid = [[1 + rng.next() % 100
                 for _j in range(50)]
                for _i in range(50)]
        out = reverse_submatrix(grid, 0, 0, 50)
        for row in out:
            for v in row:
                check = (check * 131 + v) % 1000000007
    print(f"1000 cases: checksum {check}")


if __name__ == "__main__":
    main()
