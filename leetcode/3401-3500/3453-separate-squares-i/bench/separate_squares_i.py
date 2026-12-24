#!/usr/bin/env python3
# LeetCode #3453 bench -- Python: the star arm (binary search
# on the line height, 60 literal area-below passes per case)
# on 100 random cases from the LCG: 1000..2000 squares each,
# x and y in 0..999999, side in 1..1000. The checksum folds
# in each answer scaled to 5 decimals.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3453
    check = 0
    for _ in range(100):
        seed, r = next_random(seed)
        n = 1000 + r % 1001
        squares = []
        for _v in range(n):
            seed, r = next_random(seed)
            x = r % 1000000
            seed, r = next_random(seed)
            y = r % 1000000
            seed, r = next_random(seed)
            side = 1 + r % 1000
            squares.append([x, y, side])
        scaled = int(separate_squares_i(squares) * 100000.0 + 0.500001)
        check = (check * 131 + scaled) % 1000000007
    print(f"100 random cases: checksum {check}")


if __name__ == "__main__":
    main()
