#!/usr/bin/env python3
# Bench for LeetCode #3669: the star arm on
# 5000 cases generated in the loop. The LCG
# seeded 3669 -- state = (state * 1103515245
# + 12345) % 2147483648 -- continues across
# cases, and each case is n = 60000 + state
# % 40001 (so n spans 60000..100000, the top
# of the constraint range) with k = 5, after
# one LCG step. Each case is split into 5
# positive factors minimizing max - min by
# the star arm's non-decreasing divisor
# search, and every output element x folds
# into the sink as check = (check * 131 + x)
# % 1000000007. Generation is inside the
# timed region for every implementation.
# Prints "5000 cases: checksum N".
#


def min_difference(n, k):
    if n <= 0 or k <= 0:
        return []
    if k == 1:
        return [n]
    best = [None, n]

    def search(rem, slots, start, cur):
        if slots == 1:
            if rem >= start:
                cand = cur + [rem]
                r = cand[-1] - cand[0]
                if r < best[1]:
                    best[0] = cand
                    best[1] = r
            return
        d = start
        while d ** slots <= rem:
            if rem % d == 0:
                search(rem // d, slots - 1, d,
                       cur + [d])
            d += 1

    search(n, k, 1, [])
    return best[0]


def main():
    state = 3669
    check = 0
    for _case in range(5000):
        state = (state * 1103515245
                 + 12345) % 2147483648
        n = 60000 + state % 40001
        for x in min_difference(n, 5):
            check = (check * 131 + x) \
                % 1000000007
    print(f"5000 cases: checksum {check}")


if __name__ == "__main__":
    main()
