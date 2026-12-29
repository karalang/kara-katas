#!/usr/bin/env python3
# Bench for LeetCode #3621: the star
# arm on 10000 queries, each with n
# near the 10^15 constraint ceiling
# and k in 1..4, generated in the loop
# from the LCG seeded 3621 -- state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536 --
# continuing across queries. Each
# query draws four times: the first
# three draws combine base 32768 into
# a 45-bit value v = (r1 * 32768 + r2)
# * 32768 + r3, n = 500000000000000 +
# 14 * v (so n lies in [5 * 10^14,
# 9.92 * 10^14], always 49 or 50
# bits), and k = 1 + r4 % 4, covering
# every attainable positive depth.
# Generation is inside the timed
# region for every implementation. The
# sink folds every answer as check =
# (check * 131 + ans) % 1000000007 and
# prints "10000 cases: checksum N".
#


def star_depth_small(c):
    d = 0
    while c != 1:
        c = c.bit_count()
        d += 1
    return d


def popcount_depth(n, k):
    if n < 1 or k < 0:
        return 0
    if k == 0:
        return 1
    bits = n.bit_length()
    w = bits + 1
    comb = [0] * (w * w)
    for i in range(w):
        comb[i * w] = 1
        comb[i * w + i] = 1
        for j in range(1, i):
            comb[i * w + j] = (comb[(i - 1) * w + j - 1]
                               + comb[(i - 1) * w + j])
    ans = 0
    for c in range(1, w):
        if star_depth_small(c) != k - 1:
            continue
        ones = 0
        pos = bits
        while pos > 0:
            pos -= 1
            if (n >> pos) & 1 == 1:
                need = c - ones
                if 0 <= need <= pos:
                    ans += comb[pos * w + need]
                ones += 1
                if ones > c:
                    break
        if ones == c:
            ans += 1
    if k == 1:
        ans -= 1
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3621)
    check = 0
    for _q in range(10000):
        r1 = rng.next()
        r2 = rng.next()
        r3 = rng.next()
        v = (r1 * 32768 + r2) * 32768 + r3
        n = 500000000000000 + v * 14
        k = 1 + rng.next() % 4
        check = (check * 131
                 + popcount_depth(n, k)) \
            % 1000000007
    print(f"10000 cases: checksum {check}")


if __name__ == "__main__":
    main()
