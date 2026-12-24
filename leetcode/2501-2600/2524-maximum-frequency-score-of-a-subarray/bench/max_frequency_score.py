#!/usr/bin/env python3
# LeetCode #2524 bench -- Python: the star arm (sliding
# window, frequency dict, cached incremental powers) on 20
# random cases from the LCG: 1..32768 elements each, k
# 1..1024 (capped at n), values 1..64 so frequencies run
# high and the power cache is exercised.

MOD = 1000000007


def pow_cached(cache, x, f):
    if f == 0:
        return 1
    if (x, f) not in cache:
        cache[(x, f)] = pow_cached(cache, x, f - 1) * (x % MOD) % MOD
    return cache[(x, f)]


def contribution(cache, x, f):
    return 0 if f == 0 else pow_cached(cache, x, f)


def bump(freq, cache, score, x, delta):
    old = freq.get(x, 0)
    new = old + delta
    freq[x] = new
    s = score - contribution(cache, x, old) + contribution(cache, x, new)
    if s < 0:
        s += MOD
    if s >= MOD:
        s -= MOD
    return s


def max_frequency_score(nums, k):
    n = len(nums)
    if k <= 0 or k > n:
        return 0
    freq = {}
    cache = {}
    score = 0
    for i in range(k):
        score = bump(freq, cache, score, nums[i], 1)
    ans = score
    for i in range(k, n):
        leaving = nums[i - k]
        entering = nums[i]
        if leaving != entering:
            score = bump(freq, cache, score, leaving, -1)
            score = bump(freq, cache, score, entering, 1)
        if score > ans:
            ans = score
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2524
    check = 0
    for _ in range(20):
        seed, r = next_random(seed)
        n = 1 + r % 32768
        seed, r = next_random(seed)
        k = 1 + r % 1024
        if k > n:
            k = n
        nums = []
        for _ in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 64)
        got = max_frequency_score(nums, k)
        check = (check * 131 + got) % 1000000007
    print(f"20 random cases: checksum {check}")


if __name__ == "__main__":
    main()
