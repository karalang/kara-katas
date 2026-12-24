#!/usr/bin/env python3
# LeetCode #3414: Maximum Score of Non-overlapping
# Intervals -- Python mirror of the star arm: sort by
# start, then a suffix DP with a binary-searched jump.
# Intervals are [l, r, weight] with both ends
# inclusive, so two are non-overlapping only when one
# ends strictly before the other starts. dp[i][k] is
# the best (score, index list) using exactly k
# intervals from the suffix starting at i; the
# transition skips interval i or takes it and jumps
# to the first interval starting after r_i. Ties on
# score keep the lexicographically smaller list. The
# answer is the best dp[0][k] over k = 0..4.
import bisect


def insert_sorted(lst, x):
    out = list(lst)
    bisect.insort(out, x)
    return out


def maximum_weight(intervals):
    n = len(intervals)
    seg = sorted((s[0], s[1], i, s[2]) for i, s in enumerate(intervals))
    starts = [s[0] for s in seg]
    # flat states: index i * 5 + k
    score = [-1] * ((n + 1) * 5)
    pick = [[] for _ in range((n + 1) * 5)]
    for i in range(n + 1):
        score[i * 5] = 0
    for i in range(n - 1, -1, -1):
        _l, r, idx, w = seg[i]
        nxt = bisect.bisect_right(starts, r)
        for k in range(1, 5):
            best = score[(i + 1) * 5 + k]
            best_pick = list(pick[(i + 1) * 5 + k])
            sub = score[nxt * 5 + k - 1]
            if sub >= 0:
                cand = sub + w
                cand_pick = insert_sorted(pick[nxt * 5 + k - 1], idx)
                if cand > best or (cand == best and cand_pick < best_pick):
                    best = cand
                    best_pick = cand_pick
            score[i * 5 + k] = best
            pick[i * 5 + k] = best_pick
    ans = []
    ans_score = -1
    for k in range(5):
        s = score[k]
        if s > ans_score or (s == ans_score and pick[k] < ans):
            ans_score = s
            ans = list(pick[k])
    return ans


def fold_check(check, got):
    c = (check * 131 + len(got) + 1) % 1000000007
    for x in got:
        c = (c * 131 + x + 1) % 1000000007
    return c


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        maximum_weight([(1, 3, 2), (4, 5, 2), (1, 5, 5), (6, 9, 3), (6, 7, 1), (8, 9, 1)]),
        maximum_weight([(5, 8, 1), (6, 7, 7), (4, 7, 3), (9, 10, 6), (7, 8, 2), (11, 14, 3), (3, 5, 5)]),
        maximum_weight([]),
        maximum_weight([(5, 5, 7)]),
        maximum_weight([(1, 3, 5), (3, 5, 5), (4, 6, 5)]),
        maximum_weight([(1, 3, 5), (4, 6, 5)]),
        maximum_weight([(1, 10, 5), (2, 3, 5), (4, 5, 5)]),
        maximum_weight([(1, 2, 5), (1, 2, 5), (3, 4, 5)]),
        maximum_weight([(1, 100, 100), (1, 2, 1), (3, 4, 1), (5, 6, 1), (7, 8, 1)]),
        maximum_weight([(1, 1, 1), (2, 2, 2), (3, 3, 3), (4, 4, 4), (5, 5, 5), (6, 6, 6)]),
        maximum_weight([(1, 4, 10), (1, 2, 5), (3, 4, 5)]),
        maximum_weight([(1, 2, 5), (3, 4, 5), (1, 4, 10)]),
        maximum_weight([(1, 10, 3), (2, 9, 7), (3, 8, 7)]),
        maximum_weight([(10, 11, 5), (1, 2, 5), (5, 6, 5)]),
        maximum_weight([(1, 3, 4), (2, 5, 6), (4, 6, 4)]),
        maximum_weight([(1, 2, 1000000000), (3, 4, 1000000000), (5, 6, 1000000000), (7, 8, 1000000000), (9, 10, 1000000000)]),
        maximum_weight([(1, 100, 50), (2, 3, 20), (4, 5, 20), (6, 7, 20)]),
        maximum_weight([(1, 2, 5), (1, 2, 5), (1, 2, 5)]),
        maximum_weight([(1, 4, 3), (3, 6, 3), (5, 8, 3), (7, 10, 3)]),
        maximum_weight([(2, 2, 1), (1, 1, 100), (3, 3, 1), (4, 4, 1), (5, 5, 1)]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: 120 intervals [3j + 1, 3j + 7] with
    # weight (37j mod 89) + 1 for j in 0..120, handed
    # over in reverse order so the sort has work to do.
    big = []
    for i in range(120):
        j = 119 - i
        big.append((3 * j + 1, 3 * j + 7, (j * 37) % 89 + 1))
    print(f"big case: {maximum_weight(big)}")
    # 2000 random cases: 1..12 intervals with l in
    # 1..12, length 0..6 and weight 1..9.
    seed = 3414
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        intervals = []
        for _j in range(n):
            seed, r = next_random(seed)
            l = 1 + r % 12
            seed, r = next_random(seed)
            length = r % 7
            seed, r = next_random(seed)
            w = 1 + r % 9
            intervals.append((l, l + length, w))
        check = fold_check(check, maximum_weight(intervals))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
