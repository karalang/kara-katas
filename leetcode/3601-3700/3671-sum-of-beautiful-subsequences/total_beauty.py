# LeetCode #3671: Sum of Beautiful Subsequences --
# the star arm mirrored in Python. The answer is
# the sum over g of phi(g) * F[g], where F[g]
# counts the strictly increasing subsequences
# using only multiples of g: each element is filed
# under its divisors scaled by x // g, and a
# Fenwick tree over the scaled values counts
# increasing subsequences per bucket, querying
# strictly smaller values so equal values never
# extend each other. The output is byte-identical
# to the Kara arms.
#


MOD = 1000000007


def total_beauty(nums):
    if not nums:
        return 0
    m = max(nums)
    phi = list(range(m + 1))
    for p in range(2, m + 1):
        if phi[p] == p:
            for multiple in range(p, m + 1, p):
                phi[multiple] -= phi[multiple] // p
    buckets = [[] for _ in range(m + 1)]
    for v in nums:
        d = 1
        while d * d <= v:
            if v % d == 0:
                buckets[d].append(v // d)
                if d * d != v:
                    buckets[v // d].append(d)
            d += 1
    ans = 0
    for g in range(1, m + 1):
        if not buckets[g]:
            continue
        limit = m // g
        bit = [0] * (limit + 2)
        total = 0
        for v in buckets[g]:
            prefix = 0
            i = v - 1
            while i > 0:
                prefix = (prefix + bit[i]) % MOD
                i -= i & -i
            dp = (1 + prefix) % MOD
            total = (total + dp) % MOD
            j = v
            while j <= limit:
                bit[j] = (bit[j] + dp) % MOD
                j += j & -j
        ans = (ans + phi[g] * total) % MOD
    return ans


def fold(check, ans):
    return (check * 131 + ans) % MOD


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 1 + t % 12
    return [1 + (37 * t + 53 * i + 17 * t * i) % 700
            for i in range(n)]


def random_case(rng):
    n = 1 + rng.next() % 12
    return [1 + rng.next() % 30 for _ in range(n)]


def main():
    cases = [
        [1, 2, 3],
        [4, 6],
        [],
        [1],
        [70000],
        [2, 2, 2],
        [3, 2, 1],
        [1, 1, 1],
        [6, 10, 15],
        [4, 6, 8, 12],
        [5, 5, 6, 6, 7],
        [2, 4, 8, 16, 32],
        [1, 2, 3, 4, 5, 6, 7, 8],
        [8, 7, 6, 5, 4, 3, 2, 1],
        [6, 6, 10, 15, 30],
        [69999, 70000],
        [70000, 69999],
        [12, 18, 20, 27, 30, 36],
    ]
    print(" ".join(str(total_beauty(nums))
                   for nums in cases))
    big = 0
    for t in range(200):
        big = fold(big, total_beauty(big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3671)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     total_beauty(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
