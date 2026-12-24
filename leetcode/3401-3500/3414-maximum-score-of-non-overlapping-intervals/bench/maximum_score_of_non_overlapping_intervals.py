#!/usr/bin/env python3
# LeetCode #3414 bench -- Python: the star arm (sort
# by start, suffix DP over exactly-k states with a
# binary-searched jump past each interval's end) on
# 6 queries from the LCG, each 50000 intervals (the
# constraint maximum) whose starts advance 1..1000 at
# a time, with length 1..100000 -- so each interval
# overlaps roughly its next two hundred neighbours --
# and weight 1..1000000, then reversed so the sort
# has work to do. The checksum folds in each answer
# list (its length, then each index, offset by one).
# Generation is inside the timed region.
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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3414
    check = 0
    for _ in range(6):
        intervals = []
        x = 1
        for _i in range(50000):
            seed, r = next_random(seed)
            length = 1 + r % 100000
            seed, r = next_random(seed)
            w = 1 + r % 1000000
            seed, r = next_random(seed)
            gap = 1 + r % 1000
            intervals.append((x, x + length - 1, w))
            x += gap
        intervals.reverse()
        ans = maximum_weight(intervals)
        check = (check * 131 + len(ans) + 1) % 1000000007
        for idx in ans:
            check = (check * 131 + idx + 1) % 1000000007
    print(f"6 queries: checksum {check}")


if __name__ == "__main__":
    main()
