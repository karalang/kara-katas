#!/usr/bin/env python3
# LeetCode #3413 bench -- Python: the star arm
# (candidate starts l and r - k + 1 scored by prefix
# sums and binary search over the sorted segments) on
# 10 queries from the LCG, each 100000 non-overlapping
# segments built left to right (length 1..1000,
# c 1..1000, gap 0..999) and then reversed so the
# sort has work to do, with k = 1000000. The checksum
# folds in each answer. Generation is inside the
# timed region.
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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3413
    check = 0
    for _ in range(10):
        segs = []
        x = 1
        for _i in range(100000):
            seed, r = next_random(seed)
            length = 1 + r % 1000
            seed, r = next_random(seed)
            c = 1 + r % 1000
            seed, r = next_random(seed)
            gap = r % 1000
            segs.append((x, x + length - 1, c))
            x += length + gap
        segs.reverse()
        check = (check * 131 + maximum_coins(segs, 1000000)) % 1000000007
    print(f"10 queries: checksum {check}")


if __name__ == "__main__":
    main()
