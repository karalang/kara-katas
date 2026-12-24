#!/usr/bin/env python3
# LeetCode #2345: Finding the Number of Visible Mountains --
# Python mirror of the star arm. Each peak (x, y) becomes its
# base interval [x - y, x + y]; sorting by left edge ascending
# and right edge descending -- stored as (left, -right) so a
# plain tuple sort gives that order -- puts every interval that
# could contain the current one before it. A stack of the right
# edges that reached furthest so far decides: visible exactly
# when the right edge beats the stack top and the interval is
# not one of a duplicate pair (identical mountains hide each
# other, but still hide what is inside them).


def visible_mountains(peaks):
    intervals = sorted((x - y, -(x + y)) for x, y in peaks)
    stack = []
    count = 0
    for i, (_, neg_right) in enumerate(intervals):
        right = -neg_right
        duplicate = (i + 1 < len(intervals) and intervals[i + 1] == intervals[i]) or (
            i > 0 and intervals[i - 1] == intervals[i]
        )
        if not stack or right > stack[-1]:
            stack.append(right)
            if not duplicate:
                count += 1
    return count


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        visible_mountains([[2, 2], [6, 3], [5, 4]]),
        visible_mountains([[1, 3], [1, 3]]),
        visible_mountains([[2, 1], [5, 1], [8, 1]]),
        visible_mountains([[5, 5]]),
        visible_mountains([[5, 5], [5, 1]]),
        visible_mountains([[1, 1], [2, 2], [3, 3]]),
        visible_mountains([[3, 3], [4, 2], [5, 1]]),
        visible_mountains([[1, 2], [3, 2]]),
        visible_mountains([[2, 2], [6, 3], [5, 4], [5, 4]]),
        visible_mountains([[100000, 100000], [1, 1]]),
        visible_mountains([[1, 100000], [100000, 1]]),
        visible_mountains([[5, 4], [2, 1]]),
        visible_mountains([[1, 3], [1, 3], [10, 1]]),
        visible_mountains([[1, 1], [3, 1], [5, 1], [7, 1]]),
        visible_mountains([]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every sequence of 1..4 peaks with x and y
    # in 1..3, enumerated in base 9 -- 7380 combos
    check = 0
    total = 0
    for n in range(1, 5):
        for code in range(9 ** n):
            peaks = []
            rest = code
            for _ in range(n):
                d = rest % 9
                peaks.append([d % 3 + 1, d // 3 + 1])
                rest //= 9
            got = visible_mountains(peaks)
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 7380 combos, {total} visible in all, checksum {check}")
    seed = 2345
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        peaks = []
        for _ in range(n):
            seed, r = next_random(seed)
            x = 1 + r % 10
            seed, r = next_random(seed)
            y = 1 + r % 10
            peaks.append([x, y])
        got = visible_mountains(peaks)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} visible in all, checksum {check}")


if __name__ == "__main__":
    main()
