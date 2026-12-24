#!/usr/bin/env python3
# LeetCode #3533 bench -- Python: the
# star arm (subset remainder bitsets
# with greedy lexicographic
# construction) on 40 cases of n = 13
# with values in 1..=100000 and k in
# 90..=100, drawn from the LCG (seed
# 3533: the 13 values, then k, per
# case). Generation is inside the
# timed region. The checksum folds in
# each case's answer (its length, then
# each element).


def digit_count(v):
    d = 1
    while v >= 10:
        v //= 10
        d += 1
    return d


def concatenated_divisibility(nums, k):
    n = len(nums)
    if n == 0:
        return []
    vals = sorted(nums)
    dig = [digit_count(v) for v in vals]
    masks = 1 << n
    total_dig = [0] * masks
    for mask in range(1, masks):
        i = (mask & -mask).bit_length() - 1
        total_dig[mask] = (total_dig[mask - (1 << i)]
                           + dig[i])
    pow10 = [1 % k]
    for _ in range(total_dig[masks - 1]):
        pow10.append(pow10[-1] * 10 % k)
    kmask = (1 << k) - 1
    dp = [0] * masks
    dp[0] = 1
    for mask in range(1, masks):
        bits = 0
        for i in range(n):
            if mask >> i & 1:
                sub = mask - (1 << i)
                s = (vals[i] % k) * pow10[total_dig[sub]] % k
                b = dp[sub]
                bits |= ((b << s) | (b >> (k - s))) & kmask
        dp[mask] = bits
    mask = masks - 1
    if not dp[mask] & 1:
        return []
    out = []
    r = 0
    while mask:
        prev = -1
        for i in range(n):
            if mask >> i & 1 and vals[i] != prev:
                prev = vals[i]
                nr = (r * pow10[dig[i]] + vals[i]) % k
                sub = mask - (1 << i)
                need = (-nr * pow10[total_dig[sub]]) % k
                if dp[sub] >> need & 1:
                    out.append(vals[i])
                    mask = sub
                    r = nr
                    break
    return out


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold_answer(check, answer):
    c = (check * 131 + len(answer) + 1) % 1000000007
    for v in answer:
        c = (c * 131 + v) % 1000000007
    return c


def main():
    seed = 3533
    check = 0
    for _case in range(40):
        nums = []
        for _i in range(13):
            seed, r = next_random(seed)
            nums.append(1 + r % 100000)
        seed, r = next_random(seed)
        k = 90 + r % 11
        check = fold_answer(
            check, concatenated_divisibility(nums, k))
    print(f"40 cases: checksum {check}")


if __name__ == "__main__":
    main()
