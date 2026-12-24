#!/usr/bin/env python3
# LeetCode #2524: Maximum Frequency Score of a Subarray --
# Python mirror of the star arm: a sliding window whose
# score is maintained incrementally. Frequencies live in a
# dict; sliding swaps the leaving and entering values' old
# contributions x^old for their new ones x^new, the powers
# cached by (value, frequency) and built one modular
# multiplication at a time from x^(f-1).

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


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 9
    seed, r = next_random(seed)
    k = 1 + r % n
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        if r % 16 == 0:
            nums.append(1000000)
        elif r % 16 == 8:
            nums.append(498999)
        else:
            nums.append(1 + r % 6)
    return seed, nums, k


def main():
    shown = [
        max_frequency_score([1,1,1,2,1,2], 3),
        max_frequency_score([1,1,1,1,1,1], 4),
        max_frequency_score([498999,498999,1], 2),
        max_frequency_score([2,5,2,2,5], 5),
        max_frequency_score([1], 1),
        max_frequency_score([1000000], 1),
        max_frequency_score([1000000,1000000], 2),
        max_frequency_score([2,2,2], 3),
        max_frequency_score([3,1,3], 3),
        max_frequency_score([5,4,5,7,4,4], 6),
        max_frequency_score([], 1),
        max_frequency_score([1,2], 3),
        max_frequency_score([1,2], 0),
        max_frequency_score([1000000,1,1000000], 2),
        max_frequency_score([999999,999999], 2),
        max_frequency_score([2,3], 1),
        max_frequency_score([2,3], 2),
        max_frequency_score([10,10,10,1], 3),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every array of length 1..6 over {1, 2, 3}
    # (base-3 codes) at every k in 1..=n -- 6015 cases
    check = 0
    total = 0
    for n in range(1, 7):
        for code in range(3 ** n):
            nums = []
            rest = code
            for _ in range(n):
                nums.append(1 + rest % 3)
                rest //= 3
            for k in range(1, n + 1):
                got = max_frequency_score(nums, k)
                total += got
                check = (check * 131 + got) % 1000000007
    print(f"big sweep: 6015 combos, {total} score in all, checksum {check}")
    seed = 2524
    check = 0
    total = 0
    for _ in range(2000):
        seed, nums, k = random_case(seed)
        got = max_frequency_score(nums, k)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} score in all, checksum {check}")


if __name__ == "__main__":
    main()
