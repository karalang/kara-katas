#!/usr/bin/env python3
# LeetCode #3609: Minimum Moves
# to Reach Target in Grid -- the
# star arm mirrored in Python.
# From (sx, sy) a move takes
# m = max(x, y) and goes to
# (x + m, y) or (x, y + m);
# return the minimum number of
# moves to reach (tx, ty), or -1
# when it cannot be reached.
#
# The predecessor of a state is
# forced off the diagonal: for
# x > y it is (x - y, y) when
# x < 2y and (x / 2, y) when
# x >= 2y and x is even, and
# symmetrically for y > x; an
# odd larger coordinate at least
# twice the smaller has no
# predecessor. On the diagonal
# (t, t), t > 0, the predecessors
# are exactly (t, 0) and (0, t),
# so both branches are tried and
# the cheaper taken. On an axis
# the chain only halves, settled
# by one division: (x, 0) reaches
# (sx, 0) exactly when x is sx
# times a power of two.
# Consecutive halvings are
# batched by the smallest of the
# exponent of 2 in the larger
# coordinate, the halving-phase
# length, and -- when the smaller
# coordinate already equals the
# start's -- the count that would
# jump over the start coordinate.
# The start (0, 0) never moves.
# Output is byte-identical to
# min_moves.kara.


def star_batch(v, other, sv, capped):
    k = (v & -v).bit_length() - 1
    phase = 0
    t = v
    while t >= 2 * other:
        t //= 2
        phase += 1
    if phase < k:
        k = phase
    if capped and sv > 0:
        cap = 0
        u = v
        while u // 2 >= sv:
            u //= 2
            cap += 1
        if cap < k:
            k = cap
    return k


def star_reverse(sx, sy, x, y):
    moves = 0
    while True:
        if x == sx and y == sy:
            return moves
        if x < sx or y < sy:
            return -1
        if x == y:
            best = -1
            for bx, by in ((x, 0), (0, x)):
                r = star_reverse(sx, sy,
                                 bx, by)
                if r >= 0 and (best < 0
                               or moves + 1 + r
                               < best):
                    best = moves + 1 + r
            return best
        if x > y:
            if y == 0:
                if sx == 0 or x % sx != 0:
                    return -1
                q = x // sx
                k = 0
                while q % 2 == 0:
                    q //= 2
                    k += 1
                if q != 1:
                    return -1
                return moves + k
            if x < 2 * y:
                x -= y
                moves += 1
                continue
            k = star_batch(x, y, sx,
                           y == sy)
            if k == 0:
                return -1
            x >>= k
            moves += k
        else:
            if x == 0:
                if sy == 0 or y % sy != 0:
                    return -1
                q = y // sy
                k = 0
                while q % 2 == 0:
                    q //= 2
                    k += 1
                if q != 1:
                    return -1
                return moves + k
            if y < 2 * x:
                y -= x
                moves += 1
                continue
            k = star_batch(y, x, sy,
                           x == sx)
            if k == 0:
                return -1
            y >>= k
            moves += k


def min_moves(sx, sy, tx, ty):
    if sx == tx and sy == ty:
        return 0
    if sx == 0 and sy == 0:
        return -1
    return star_reverse(sx, sy, tx, ty)


# ---- test harness
# ------------------------
# The same cases as the Kara
# harness: the three examples,
# the extras (stuck start, axis
# doubling and its failures,
# diagonal targets through an
# axis branch and from a
# both-positive start, halving
# batches landing on the start
# and dying on an odd coordinate,
# axis doubling to 536870912),
# then the 200 constructed big
# cases and the 1000 random cases
# from the LCG (seed 3609), every
# checksum folding an answer as
# check = (check * 131 + ans + 1)
# % 1000000007.


def fold(check, ans):
    return (check * 131 + ans + 1) \
        % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def constructed(rng, smod, kbase, kmod):
    sx = rng.next() % smod
    sy = rng.next() % smod
    if sx == 0 and sy == 0:
        sy = 1
    x, y = sx, sy
    k = kbase + rng.next() % kmod
    for _ in range(k):
        m = max(x, y)
        if rng.next() % 2 == 0:
            x += m
        else:
            y += m
    return sx, sy, x, y


def big_case(rng):
    return constructed(rng, 21, 4, 5)


def random_case(rng):
    if rng.next() % 2 == 0:
        return constructed(rng, 7, 0, 7)
    sx = rng.next() % 13
    sy = rng.next() % 13
    tx = sx + rng.next() % 13
    ty = sy + rng.next() % 13
    return sx, sy, tx, ty


def main():
    cases = [
        (1, 2, 5, 4),
        (0, 1, 2, 3),
        (1, 1, 2, 2),
        (0, 0, 0, 0),
        (0, 0, 1, 1),
        (0, 0, 3, 0),
        (1, 1, 1, 1),
        (0, 1, 1, 1),
        (1, 0, 1, 1),
        (0, 2, 2, 2),
        (2, 0, 2, 2),
        (1, 0, 8, 0),
        (0, 1, 0, 8),
        (1, 0, 7, 0),
        (3, 0, 12, 0),
        (3, 0, 24, 24),
        (0, 3, 24, 24),
        (5, 0, 40, 40),
        (0, 5, 40, 40),
        (2, 2, 8, 8),
        (1, 1, 4, 4),
        (0, 1, 0, 7),
        (6, 1, 24, 1),
        (6, 1, 36, 1),
        (3, 1, 12, 1),
        (1, 2, 3, 4),
        (2, 3, 5, 5),
        (4, 6, 10, 6),
        (4, 6, 4, 12),
        (4, 6, 16, 6),
        (10, 15, 25, 15),
        (1, 0, 536870912, 0),
        (0, 1, 0, 536870912),
    ]
    print(" ".join(str(min_moves(*c))
                   for c in cases))
    rng = Lcg(3609)
    big = 0
    for _ in range(200):
        big = fold(big,
                   min_moves(*big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3609)
    check = 0
    for _ in range(1000):
        check = fold(
            check,
            min_moves(*random_case(rng)))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()
