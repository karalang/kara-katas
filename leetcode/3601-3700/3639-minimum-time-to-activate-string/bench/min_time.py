#!/usr/bin/env python3
# Bench for LeetCode #3639: the star
# arm on 10 queries, each at the
# constraint ceiling of n = 100000,
# generated in the loop from the LCG
# seeded 3639 -- state = (state *
# 1103515245 + 12345) % 2147483648,
# draw = state / 65536 -- continuing
# across queries. Each query draws k
# first, from two draws as 900000000
# + (hi * 32768 + lo) % 100000000, so
# k lies in 900000000..999999999,
# near the top of its constraint
# range, then builds order by taking
# positions from the two ends inward:
# at each step a draw chooses the
# leftmost or rightmost remaining
# position. Starring from the ends
# keeps the valid substrings growing
# slowly -- the unstarred middle is
# one interval -- so the answer lands
# near t = 10000 rather than at the
# first star, while the backward walk
# still un-stars about 90000
# positions per query. The string s
# is "a" repeated 100000 times, built
# once, since only its length
# matters. Generation is inside the
# timed region for every
# implementation. The sink folds
# every answer as check = (check *
# 131 + answer + 1) % 1000000007 and
# prints "10 cases: checksum N".
#


def min_time(s, order, k):
    n = len(s)
    total = n * (n + 1) // 2
    if k > total:
        return -1
    left = [i - 1 for i in range(n)]
    right = [i + 1 for i in range(n)]
    valid = total
    ans = n - 1
    t = n - 1
    while t > 0:
        i = order[t]
        l = left[i]
        r = right[i]
        valid -= (i - l) * (r - i)
        if l >= 0:
            right[l] = r
        if r < n:
            left[r] = l
        if valid >= k:
            ans = t - 1
        else:
            return ans
        t -= 1
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    s = "a" * 100000
    rng = Lcg(3639)
    check = 0
    for _q in range(10):
        hi = rng.next()
        lo = rng.next()
        k = 900000000 + (hi * 32768 + lo) \
            % 100000000
        order = []
        left_end = 0
        right_end = 99999
        for _t in range(100000):
            side = rng.next() % 2
            if side == 0 or left_end == right_end:
                order.append(left_end)
                left_end += 1
            else:
                order.append(right_end)
                right_end -= 1
        got = min_time(s, order, k)
        check = (check * 131 + got + 1) \
            % 1000000007
    print(f"10 cases: checksum {check}")


if __name__ == "__main__":
    main()
