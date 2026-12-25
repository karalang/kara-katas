#!/usr/bin/env python3
# LeetCode #3572 bench -- Python: the
# star arm (best y per x in a dict,
# then the three largest per-x bests
# summed, -1 below three distinct x)
# on 200 cases of length 100000
# generated in the loop from the LCG
# (seed 3572): each index draws x in
# 1..1000 first, then y in
# 1..1000000, so about 1000 distinct
# x values per case and the dict does
# the work. Generation is inside the
# timed region. The checksum folds in
# every answer as check = (check *
# 131 + got + 1) % 1000000007 (the +1
# keeps a -1 answer's contribution
# nonnegative).


def max_y_sum(x, y):
    best = {}
    for xv, yv in zip(x, y):
        if yv > best.get(xv, 0):
            best[xv] = yv
    vals = sorted(best.values())
    if len(vals) < 3:
        return -1
    return vals[-1] + vals[-2] + vals[-3]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3572
    check = 0
    for _case in range(200):
        xs, ys = [], []
        for _i in range(100000):
            seed, draw = next_random(seed)
            xs.append(1 + draw % 1000)
            seed, draw = next_random(seed)
            ys.append(1 + draw % 1000000)
        got = max_y_sum(xs, ys)
        check = (check * 131 + got + 1) % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
