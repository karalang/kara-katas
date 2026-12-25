#!/usr/bin/env python3
# LeetCode #3605: Minimum Stability
# Factor of Array -- Python mirror
# of the star arm. A changed
# element is best spent as a
# breaker set to 1, and the answer
# is at most K exactly when at
# most max_c breakers hit every
# stable window of length K + 1
# (gcd at least 2). Binary search
# K, decide each test by greedy
# interval hitting (breaker at the
# right end of the first unhit
# stable window), and read window
# gcds from a sparse table. An
# empty array answers 0 and a
# negative max_c is treated as 0.
# The output is byte-identical to
# the Kara arms.

from math import gcd


def min_stable(nums, max_c):
    n = len(nums)
    if n == 0:
        return 0
    budget = max(max_c, 0)
    logs = [0] * (n + 1)
    for i in range(2, n + 1):
        logs[i] = logs[i // 2] + 1
    st = [list(nums)]
    j = 1
    while (1 << j) <= n:
        span = 1 << j
        half = span // 2
        prev = st[-1]
        st.append([gcd(prev[i],
                       prev[i + half])
                   for i in range(n - span + 1)])
        j += 1

    def feasible(k):
        if k >= n:
            return True
        length = k + 1
        j = logs[length]
        span = 1 << j
        used = 0
        last = -1
        for l in range(n - k):
            if last >= l:
                continue
            g = gcd(st[j][l],
                    st[j][l + length - span])
            if g >= 2:
                used += 1
                if used > budget:
                    return False
                last = l + k
        return True

    lo, hi, ans = 0, n, n
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if feasible(mid):
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ans


def fold(check, ans):
    return (check * 131 + ans) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    nums = [1 + (i * i * 3 + i * 7 + t * 5) % 12
            for i in range(9)]
    return nums, t % 4


def random_case(rng):
    n = 1 + rng.next() % 9
    nums = [1 + rng.next() % 12
            for _ in range(n)]
    max_c = rng.next() % (n + 1)
    return nums, max_c


def main():
    cases = [
        ([3, 5, 10], 1),
        ([2, 6, 8], 2),
        ([2, 4, 9, 6], 1),
        ([1], 0),
        ([2], 0),
        ([2], 1),
        ([1, 1, 1], 0),
        ([6, 10, 15], 0),
        ([6, 10, 15], 1),
        ([2, 4, 6, 8], 0),
        ([2, 4, 6, 8], 1),
        ([2, 4, 6, 8], 2),
        ([2, 4, 6, 8], 3),
        ([2, 4, 6, 8], 4),
        ([7, 11, 13], 0),
        ([7, 11, 13], 1),
        ([30, 42, 70, 105], 0),
        ([30, 42, 70, 105], 1),
        ([1000000000, 999999998], 0),
        ([1000000000, 999999998], 1),
        ([1, 2, 4, 1, 8, 16, 1], 0),
        ([1, 2, 4, 1, 8, 16, 1], 1),
        ([1, 2, 4, 1, 8, 16, 1], 2),
        ([9, 6, 4], 0),
        ([9, 6, 4], 1),
        ([], 0),
        ([2, 3, 5, 7, 11], 2),
        ([4, 6, 9, 12], 1),
        ([999999999, 333333333], 0),
        ([6, 35, 10, 15], 0),
        ([6, 35, 10, 15], 1),
    ]
    print(" ".join(str(min_stable(nums, c))
                   for nums, c in cases))
    big = 0
    for t in range(200):
        nums, c = big_case(t)
        big = fold(big, min_stable(nums, c))
    print(f"big case: checksum {big}")
    rng = Lcg(3605)
    check = 0
    for _ in range(1000):
        nums, c = random_case(rng)
        check = fold(check,
                     min_stable(nums, c))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
