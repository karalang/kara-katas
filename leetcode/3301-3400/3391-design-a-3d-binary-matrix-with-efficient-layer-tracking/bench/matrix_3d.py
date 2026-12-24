#!/usr/bin/env python3
# LeetCode #3391 bench -- Python: the star arm (flat
# list cells, per-layer counts, layers ranked as
# (count, x) pairs in a sorted list maintained with
# bisect, so largest_matrix reads the last pair) on 150
# random cases from the LCG: n = 32, 20000 set/unset
# calls each, largest_matrix folded into the checksum
# after every 64 calls and at the end. Generation is
# inside the timed region.

import bisect


class Matrix3D:
    __slots__ = ("n", "cells", "counts", "ranked")

    def __init__(self, n):
        self.n = n
        self.cells = [False] * (n * n * n)
        self.counts = [0] * n
        self.ranked = [(0, x) for x in range(n)]

    def _move(self, x, delta):
        at = bisect.bisect_left(self.ranked, (self.counts[x], x))
        del self.ranked[at]
        self.counts[x] += delta
        bisect.insort(self.ranked, (self.counts[x], x))

    def set_cell(self, x, y, z):
        at = (x * self.n + y) * self.n + z
        if not self.cells[at]:
            self.cells[at] = True
            self._move(x, 1)

    def unset_cell(self, x, y, z):
        at = (x * self.n + y) * self.n + z
        if self.cells[at]:
            self.cells[at] = False
            self._move(x, -1)

    def largest_matrix(self):
        return self.ranked[-1][1]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold(check, value):
    return (check * 131 + value + 1) % 1000000007


def main():
    seed = 3391
    check = 0
    for _case in range(150):
        matrix = Matrix3D(32)
        for op in range(20000):
            seed, r1 = next_random(seed)
            seed, r2 = next_random(seed)
            x = (r1 // 2) % 32
            y = r2 % 32
            z = (r2 // 32) % 32
            if r1 % 2 == 0:
                matrix.set_cell(x, y, z)
            else:
                matrix.unset_cell(x, y, z)
            if op % 64 == 63:
                check = fold(check, matrix.largest_matrix())
        check = fold(check, matrix.largest_matrix())
    print(f"150 random cases: checksum {check}")


if __name__ == "__main__":
    main()
