#!/usr/bin/env python3
# Bench for LeetCode #3618: the star
# arm on 50 queries, each an array of
# 100000 elements generated in the
# loop from the LCG seeded 3618 --
# state = (state * 1103515245 + 12345)
# % 2147483648, draw = state / 65536
# -- continuing across queries. Each
# element is two draws folded as ((r1
# * 32768 + r2) % 2000000001) -
# 1000000000, uniform over [-10^9,
# 10^9]. Generation is inside the
# timed region for every
# implementation. The star arm sieves
# the index range 0..n-1 and folds a
# signed accumulator (+nums[i] at
# prime indices, -nums[i] elsewhere),
# answering its absolute value. The
# sink folds every answer as check =
# (check * 131 + ans % 1000000007) %
# 1000000007 and prints "50 cases:
# checksum N".


def split_array(nums):
    n = len(nums)
    is_prime = [True] * n
    if n > 0:
        is_prime[0] = False
    if n > 1:
        is_prime[1] = False
    p = 2
    while p * p < n:
        if is_prime[p]:
            for j in range(p * p, n, p):
                is_prime[j] = False
        p += 1
    diff = 0
    for i in range(n):
        if is_prime[i]:
            diff += nums[i]
        else:
            diff -= nums[i]
    return abs(diff)


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3618)
    check = 0
    for _q in range(50):
        nums = [((rng.next() * 32768
                  + rng.next())
                 % 2000000001) - 1000000000
                for _ in range(100000)]
        ans = split_array(nums)
        check = (check * 131
                 + ans % 1000000007) \
            % 1000000007
    print(f"50 cases: checksum {check}")


if __name__ == "__main__":
    main()
