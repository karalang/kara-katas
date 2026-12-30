#!/usr/bin/env python3
# Bench for LeetCode #3679: the star arm on 20
# cases generated in the loop. Each case is
# 100000 arrivals -- the length ceiling --
# drawn from about 100 types by the LCG seeded
# 3679, state = (state * 1103515245 + 12345) %
# 2147483648, continuing across cases, one
# step per arrival giving type 1 + (state /
# 65536) % 100, with w = 1000 and m = 5: a
# type expects about 10 arrivals per window
# against a cap of 5 kept, so over half of all
# arrivals are discarded and both the keep and
# discard paths run hot. Each case runs the
# full star arm, the sliding-window Map counts
# with kept flags. Generation is inside the
# timed region for every implementation. The
# sink folds every answer as check = (check *
# 131 + ans) % 1000000007 and prints "20
# cases: checksum N".


MOD = 1000000007


def min_arrivals_to_discard(arrivals, w, m):
    counts = {}
    kept = [False] * len(arrivals)
    discards = 0
    for i, x in enumerate(arrivals):
        if i >= w and kept[i - w]:
            old = arrivals[i - w]
            counts[old] = counts.get(old, 0) - 1
        c = counts.get(x, 0)
        if c < m:
            kept[i] = True
            counts[x] = c + 1
        else:
            discards += 1
    return discards


def main():
    state = 3679
    check = 0
    for _case in range(20):
        arrivals = []
        for _i in range(100000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            arrivals.append(
                1 + (state // 65536) % 100)
        ans = min_arrivals_to_discard(
            arrivals, 1000, 5)
        check = (check * 131 + ans) % MOD
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
