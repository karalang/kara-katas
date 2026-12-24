#!/usr/bin/env python3
# LeetCode #3428 bench -- Python: the star arm
# (sort, then a[i] * (F[i] + F[n-1-i]) with F from a
# truncated Pascal row, as in the Kara arm rather
# than math.comb, so the O(n k) counting is the
# same work) on 10 arrays from the LCG, each 20000
# values in 0..32767 with k = 70, the constraint
# maximum for k at a fifth of the maximum n. The
# checksum folds in each answer. Generation is
# inside the timed region.

MOD = 1000000007


def min_max_sums(nums, k):
    n = len(nums)
    if k <= 0 or n == 0:
        return 0
    kk = min(k, n)
    a = sorted(nums)
    cur = [0] * kk
    cur[0] = 1
    f = [0] * n
    f[0] = 1
    for m in range(n - 1):
        f[m + 1] = (2 * f[m] - cur[kk - 1]) % MOD
        cur = [1] + [(cur[t] + cur[t - 1]) % MOD for t in range(1, kk)]
    return sum((x % MOD) * (f[i] + f[n - 1 - i]) for i, x in enumerate(a)) % MOD


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3428
    check = 0
    for _q in range(10):
        nums = []
        for _v in range(20000):
            seed, r = next_random(seed)
            nums.append(r)
        got = min_max_sums(nums, 70)
        check = (check * 131 + got) % 1000000007
    print(f"10 queries: checksum {check}")


if __name__ == "__main__":
    main()
