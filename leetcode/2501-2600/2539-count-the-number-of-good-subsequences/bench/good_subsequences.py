#!/usr/bin/env python3
# LeetCode #2539 bench -- Python: the star arm (count by
# letter frequency, factorials and inverse factorials) on
# 200 random cases from the LCG: 1..10000 letters each
# (the constraint maximum), drawn from the first 1..4
# letters so frequencies run into the thousands and the
# factorial tables and k sweep are exercised.

MOD = 1000000007


def powmod(base, exp):
    b = base % MOD
    e = exp
    result = 1
    while e > 0:
        if e % 2 == 1:
            result = result * b % MOD
        b = b * b % MOD
        e //= 2
    return result


def count_good_subsequences(s):
    counts = [0] * 26
    for ch in s:
        counts[ord(ch) - 97] += 1
    max_freq = max(counts)
    if max_freq == 0:
        return 0
    fact = [1]
    for i in range(1, max_freq + 1):
        fact.append(fact[i - 1] * i % MOD)
    inv_fact = [0] * (max_freq + 1)
    inv_fact[max_freq] = powmod(fact[max_freq], MOD - 2)
    i = max_freq
    while i > 0:
        inv_fact[i - 1] = inv_fact[i] * i % MOD
        i -= 1
    ans = 0
    for k in range(1, max_freq + 1):
        prod = 1
        for cnt in counts:
            if cnt >= k:
                comb = fact[cnt] * inv_fact[k] % MOD * inv_fact[cnt - k] % MOD
                prod = prod * (1 + comb) % MOD
        ans = (ans + prod - 1 + MOD) % MOD
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2539
    check = 0
    for _ in range(200):
        seed, r = next_random(seed)
        n = 1 + r % 10000
        seed, r = next_random(seed)
        letters = 1 + r % 4
        chars = []
        for _ in range(n):
            seed, r = next_random(seed)
            chars.append(chr(97 + r % letters))
        got = count_good_subsequences("".join(chars))
        check = (check * 131 + got) % 1000000007
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()
