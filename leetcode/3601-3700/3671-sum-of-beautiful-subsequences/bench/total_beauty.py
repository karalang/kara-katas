#!/usr/bin/env python3
# Bench for LeetCode #3671: the star arm on 3
# cases generated in the loop. Each case is 10000
# elements -- the length ceiling -- drawn from the
# LCG seeded 3671, state = (state * 1103515245 +
# 12345) % 2147483648, each element state % 70000
# + 1 after one LCG step, so values span the whole
# 1..70000 range, continuing across cases. Each
# case runs the full star arm: phi sieve to the
# largest element, divisor buckets, and a Fenwick
# count per bucket. Generation is inside the timed
# region for every implementation. The sink folds
# every answer as check = (check * 131 + ans) %
# 1000000007 and prints "3 cases: checksum N".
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


def main():
    state = 3671
    check = 0
    for _case in range(3):
        nums = []
        for _i in range(10000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(state % 70000 + 1)
        ans = total_beauty(nums)
        check = (check * 131 + ans) % MOD
    print(f"3 cases: checksum {check}")


if __name__ == "__main__":
    main()
