#!/usr/bin/env python3
# LeetCode #3574: Maximize Subarray GCD
# Score -- Python mirror of the star arm:
# for each left end, expand the right end
# maintaining the running gcd, the minimum
# 2-adic valuation seen and how many
# elements attain it; the subarray's best
# achievable gcd is twice the running gcd
# when that count fits in the budget k,
# and the running gcd otherwise, scored as
# length times gcd. Euclid's algorithm is
# written out by hand, as in the Kara arm.
# The output is byte-identical to the Kara
# arms.


def gcd2(a, b):
    while b != 0:
        t = a % b
        a = b
        b = t
    return a


def valuation(x):
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def max_gcd_score(nums, k):
    n = len(nums)
    vals = [valuation(x) for x in nums]
    best = 0
    for i in range(n):
        g = 0
        minv = 64
        cnt = 0
        for j in range(i, n):
            g = gcd2(g, nums[j])
            if vals[j] < minv:
                minv = vals[j]
                cnt = 1
            elif vals[j] == minv:
                cnt += 1
            gg = g
            if cnt <= k:
                gg = g * 2
            score = (j - i + 1) * gg
            if score > best:
                best = score
    return best


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 8
    k = 1 + rng.next() % n
    nums = [1 + rng.next() % 24 for _ in range(n)]
    return nums, k


def main():
    cases = [
        ([2, 4], 1),
        ([3, 5, 7], 2),
        ([5, 5, 5], 1),
        ([1], 1),
        ([2, 2], 1),
        ([2, 2], 2),
        ([6, 6, 6], 2),
        ([6, 6, 6], 3),
        ([4, 4, 4, 4], 1),
        ([12, 18, 24], 1),
        ([3, 3, 3, 3, 3], 2),
        ([10, 15, 20, 25], 3),
        ([8, 12, 20, 28], 2),
        ([1000000000, 1000000000], 1),
    ]
    shown = [max_gcd_score(nums, k) for nums, k in cases]
    print(" ".join(str(x) for x in shown))
    vals = [1, 2, 3, 4, 6]
    big = 0
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    for e in range(5):
                        nums = [vals[a], vals[b], vals[c],
                                vals[d], vals[e]]
                        k = 1 + (a + b + c + d + e) % 5
                        big = fold_check(big,
                                         max_gcd_score(nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3574)
    check = 0
    for _ in range(1000):
        nums, k = random_case(rng)
        check = fold_check(check, max_gcd_score(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
