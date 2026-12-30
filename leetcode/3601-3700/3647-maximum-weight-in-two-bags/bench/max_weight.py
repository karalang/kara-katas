#!/usr/bin/env python3
# Bench for LeetCode #3647: the star arm
# (reachable load-pair grid, both loads
# scanned downward per item) on 24 cases
# generated in the loop. Each case has 10
# items with weights 70 + draw % 31 and
# capacities w1 = w2 = 300, the capacity
# ceiling, drawn from the LCG seeded 3647
# (state = (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536),
# continuing across cases. Ten heavy items
# rather than 100 light ones: at 100 items
# the subset sums are so dense that every
# answer saturates at 600 and the sink
# stops discriminating, while 10 items of
# weight 70..100 keep the grid at the full
# 301 x 301 ceiling and the answers spread
# over 520..593, none of them full.
# Generation is inside the timed region for
# every implementation. The sink folds every
# answer as check = (check * 131 + ans) %
# 1000000007 and prints "24 cases: checksum
# N".
#


def max_weight(weights, w1, w2):
    stride = w2 + 1
    dp = [False] * ((w1 + 1) * stride)
    dp[0] = True
    for x in weights:
        for a in range(w1, -1, -1):
            for b in range(w2, -1, -1):
                if dp[a * stride + b]:
                    if a + x <= w1:
                        dp[(a + x) * stride + b] = True
                    if b + x <= w2:
                        dp[a * stride + b + x] = True
    best = 0
    for a in range(w1 + 1):
        for b in range(w2 + 1):
            if dp[a * stride + b] and a + b > best:
                best = a + b
    return best


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3647)
    check = 0
    for _case in range(24):
        weights = [70 + rng.next() % 31
                   for _ in range(10)]
        ans = max_weight(weights, 300, 300)
        check = (check * 131 + ans) % 1000000007
    print(f"24 cases: checksum {check}")


if __name__ == "__main__":
    main()
