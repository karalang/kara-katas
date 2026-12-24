#!/usr/bin/env python3
# LeetCode #3391: Design a 3D Binary Matrix with
# Efficient Layer Tracking -- Python mirror of the star
# arm: the cells in one flat list indexed
# (x * n + y) * n + z, a per-layer count of ones, and
# the layers ranked as (count, x) pairs in a sorted
# list maintained with bisect (Kara's SortedSet). The
# pair order is the tie rule: among layers with the
# most ones the largest x sorts last, so
# largest_matrix reads the last pair. An update that
# actually flips a cell moves its layer in the ranking;
# a repeated set or unset flips nothing.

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


def run_ops(n, ops):
    matrix = Matrix3D(n)
    check = 0
    total = 0
    for kind, x, y, z in ops:
        check = fold(check, kind)
        if kind == 0:
            matrix.set_cell(x, y, z)
        elif kind == 1:
            matrix.unset_cell(x, y, z)
        else:
            got = matrix.largest_matrix()
            check = fold(check, got)
            total += got
    return check, total


def shown():
    out = []
    m = Matrix3D(3)
    m.set_cell(0, 0, 0)
    out.append(m.largest_matrix())
    m.set_cell(1, 1, 2)
    out.append(m.largest_matrix())
    m.set_cell(0, 0, 1)
    out.append(m.largest_matrix())
    m2 = Matrix3D(4)
    m2.set_cell(2, 1, 1)
    out.append(m2.largest_matrix())
    m2.unset_cell(2, 1, 1)
    out.append(m2.largest_matrix())
    m3 = Matrix3D(1)
    out.append(m3.largest_matrix())
    m3.set_cell(0, 0, 0)
    m3.set_cell(0, 0, 0)
    out.append(m3.largest_matrix())
    m3.unset_cell(0, 0, 0)
    m3.unset_cell(0, 0, 0)
    out.append(m3.largest_matrix())
    m4 = Matrix3D(2)
    out.append(m4.largest_matrix())
    m4.set_cell(1, 0, 0)
    out.append(m4.largest_matrix())
    m4.set_cell(0, 0, 0)
    m4.set_cell(0, 1, 1)
    out.append(m4.largest_matrix())
    m4.unset_cell(0, 1, 1)
    out.append(m4.largest_matrix())
    return out


def main():
    print(" ".join(str(x) for x in shown()))
    alphabet = [
        (0, 0, 0, 0), (0, 0, 1, 1), (0, 1, 0, 1), (0, 1, 1, 0),
        (1, 0, 0, 0), (1, 1, 0, 1), (2, 0, 0, 0), (0, 1, 1, 1),
    ]
    sweep_check = 0
    sweep_total = 0
    for code in range(32768):
        ops = []
        rest = code
        for _ in range(5):
            ops.append(alphabet[rest % 8])
            rest //= 8
        check, total = run_ops(2, ops)
        sweep_check = fold(sweep_check, check)
        sweep_total += total
    print(f"big sweep: 32768 sequences, {sweep_total} in all, "
          f"checksum {sweep_check}")
    seed = 3391
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 6
        seed, r = next_random(seed)
        calls = 1 + r % 60
        ops = []
        for _c in range(calls):
            seed, r = next_random(seed)
            kind = r % 3
            seed, r = next_random(seed)
            x = r % n
            seed, r = next_random(seed)
            y = r % n
            seed, r = next_random(seed)
            z = r % n
            ops.append((kind, x, y, z))
        got, summed = run_ops(n, ops)
        check = fold(check, got)
        total += summed
    print(f"2000 random sequences: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()
