#!/usr/bin/env python3
# LeetCode #3413: Maximum Coins From K Consecutive
# Bags -- Python mirror of the star arm: candidate
# window starts with prefix sums and binary search.
# An optimal window can be slid until its left edge
# sits on some segment's start l, or its right edge
# sits on some segment's end r, so the only starts
# worth scoring are l and r - k + 1 for each segment.
# With the segments sorted by l and pref[i] the total
# coins in the first i of them, scoring a start s is
# two binary searches bounding the overlap, a prefix
# difference for their full total, and trimming the
# parts of the two end segments outside the window.
import bisect


def window_sum(seg, pref, starts, ends, s, k):
    e = s + k - 1
    i = bisect.bisect_left(ends, s)
    j_plus = bisect.bisect_right(starts, e)
    if i >= j_plus:
        return 0
    tot = pref[j_plus] - pref[i]
    if seg[i][0] < s:
        tot -= (s - seg[i][0]) * seg[i][2]
    j = j_plus - 1
    if seg[j][1] > e:
        tot -= (seg[j][1] - e) * seg[j][2]
    return tot


def maximum_coins(coins, k):
    if not coins or k <= 0:
        return 0
    seg = sorted(coins)
    n = len(seg)
    pref = [0] * (n + 1)
    for i in range(n):
        l, r, c = seg[i]
        pref[i + 1] = pref[i] + (r - l + 1) * c
    starts = [s[0] for s in seg]
    ends = [s[1] for s in seg]
    ans = 0
    for i in range(n):
        ans = max(ans, window_sum(seg, pref, starts, ends, seg[i][0], k))
        ans = max(ans, window_sum(seg, pref, starts, ends, seg[i][1] - k + 1, k))
    return ans


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        maximum_coins([(8, 10, 1), (1, 3, 2), (5, 6, 4)], 4),
        maximum_coins([(1, 10, 3)], 2),
        maximum_coins([], 5),
        maximum_coins([(5, 5, 7)], 1),
        maximum_coins([(5, 5, 7)], 10),
        maximum_coins([(1, 3, 2), (5, 6, 4)], 3),
        maximum_coins([(1, 2, 5), (4, 5, 5)], 4),
        maximum_coins([(1, 2, 5), (4, 5, 5)], 3),
        maximum_coins([(10, 12, 3), (1, 2, 9)], 2),
        maximum_coins([(1, 5, 1), (7, 11, 2)], 6),
        maximum_coins([(1, 5, 1), (7, 11, 2)], 5),
        maximum_coins([(3, 3, 9), (7, 8, 1)], 6),
        maximum_coins([(1, 1, 1), (3, 3, 100), (5, 5, 1)], 3),
        maximum_coins([(1, 10, 1), (12, 13, 50)], 3),
        maximum_coins([(2, 4, 3), (7, 7, 5), (10, 12, 1)], 3),
        maximum_coins([(1, 4, 2), (6, 6, 5), (7, 7, 7), (9, 10, 1)], 5),
        maximum_coins([(50, 60, 2)], 100),
        maximum_coins([(1, 3, 4), (4, 6, 4)], 6),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 5000 segments [4j + 1, 4j + 2] with
    # c = j % 9 + 1 for j in 0..5000, handed over in
    # reverse order so the sort has work to do, with
    # k = 40 spanning ten segments.
    big = []
    for i in range(5000):
        j = 4999 - i
        big.append((4 * j + 1, 4 * j + 2, j % 9 + 1))
    print(f"big case: {maximum_coins(big, 40)}")
    # 2000 random cases: 1..8 non-overlapping segments
    # built left to right (length 1..6, c 1..9, gap
    # 0..4 after each), then reversed so the input is
    # unsorted, with k in 1..14.
    seed = 3413
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 8
        seed, r = next_random(seed)
        x = 1 + r % 3
        segs = []
        for _j in range(n):
            seed, r = next_random(seed)
            length = 1 + r % 6
            seed, r = next_random(seed)
            c = 1 + r % 9
            seed, r = next_random(seed)
            gap = r % 5
            segs.append((x, x + length - 1, c))
            x += length + gap
        seed, r = next_random(seed)
        k = 1 + r % 14
        segs.reverse()
        check = fold_check(check, maximum_coins(segs, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
