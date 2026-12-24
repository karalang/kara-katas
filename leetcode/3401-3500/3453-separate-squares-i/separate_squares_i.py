#!/usr/bin/env python3
# LeetCode #3453: Separate Squares I --
# Python mirror of the star arm: binary search on the height
# of the line. The area below a line at height h is a
# continuous non-decreasing function of h -- each square
# contributes its side times the part of its vertical span
# under the line, clamped to [0, side] -- so the smallest h
# whose area below reaches half the total area is found by
# bisection between the lowest bottom edge and the highest
# top edge, returning the bracket end known to have reached
# the half. The x coordinates never enter: overlapping
# squares count with multiplicity.


def area_below(squares, line):
    below = 0.0
    for s in squares:
        side = float(s[2])
        height = min(max(line - float(s[1]), 0.0), side)
        below += side * height
    return below


def separate_squares_i(squares):
    total = 0.0
    lo = float(squares[0][1])
    hi = float(squares[0][1] + squares[0][2])
    for s in squares:
        side = float(s[2])
        total += side * side
        lo = min(lo, float(s[1]))
        hi = max(hi, float(s[1] + s[2]))
    half = total / 2.0
    for _ in range(60):
        mid = (lo + hi) / 2.0
        if area_below(squares, mid) < half:
            lo = mid
        else:
            hi = mid
    return hi


def scaled(ans):
    # round to 5 decimals as an integer; the extra 0.000001
    # makes an exact tie round up in every arm (see the Kara
    # harness comment)
    return int(ans * 100000.0 + 0.500001)


def show(ans):
    v = scaled(ans)
    return f"{v // 100000}.{v % 100000:05d}"


def fold_check(check, ans):
    return (check * 131 + scaled(ans)) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        separate_squares_i([[0, 0, 1], [2, 2, 1]]),
        separate_squares_i([[0, 0, 2], [1, 1, 1]]),
        separate_squares_i([[0, 0, 2]]),
        separate_squares_i([[0, 0, 1]]),
        separate_squares_i([[0, 0, 2], [0, 0, 2]]),
        separate_squares_i([[0, 0, 1], [0, 3, 1]]),
        separate_squares_i([[0, 0, 3], [0, 1, 1]]),
        separate_squares_i([[0, 5, 2], [0, 0, 1]]),
    ]
    print(" ".join(show(x) for x in shown))
    # the big line: 2000 squares, x = i % 1000,
    # y = (i * 7919) % 100000, side = 1 + i % 97.
    big = [[i % 1000, (i * 7919) % 100000, 1 + i % 97] for i in range(2000)]
    print(f"big case: {show(separate_squares_i(big))}")
    # 2000 random cases: 1..30 squares, x and y in 0..19,
    # side in 1..10.
    seed = 3453
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 30
        squares = []
        for _v in range(n):
            seed, r = next_random(seed)
            x = r % 20
            seed, r = next_random(seed)
            y = r % 20
            seed, r = next_random(seed)
            side = 1 + r % 10
            squares.append([x, y, side])
        check = fold_check(check, separate_squares_i(squares))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
