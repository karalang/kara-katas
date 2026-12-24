#!/usr/bin/env python3
# LeetCode #2539: Count the Number of Good Subsequences --
# Python mirror of the star arm: count by letter frequency,
# with factorials. For each common frequency k >= 1, a
# letter occurring cnt >= k times may be skipped or
# contribute exactly k copies, prod over letters of
# (1 + C(cnt, k)) choices minus the empty one, summed
# over k; binomials from factorials and inverse factorials
# modulo 1e9+7.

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


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 9
    seed, r = next_random(seed)
    letters = 1 + r % 4
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append(chr(97 + r % letters))
    return seed, "".join(chars)


def main():
    shown = [
        count_good_subsequences("aabb"),
        count_good_subsequences("leet"),
        count_good_subsequences("abcd"),
        count_good_subsequences("a"),
        count_good_subsequences(""),
        count_good_subsequences("aa"),
        count_good_subsequences("aaa"),
        count_good_subsequences("ab"),
        count_good_subsequences("aab"),
        count_good_subsequences("abc"),
        count_good_subsequences("aabbcc"),
        count_good_subsequences("aaabbb"),
        count_good_subsequences("z"),
        count_good_subsequences("abcdefghij"),
        count_good_subsequences("aaaaaaaaaa"),
        count_good_subsequences("abca"),
        count_good_subsequences("mississippi"),
        count_good_subsequences("banana"),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every string of length 1..7 over
    # {a, b, c} (base-3 codes) -- 3279 cases
    check = 0
    total = 0
    for n in range(1, 8):
        for code in range(3 ** n):
            chars = []
            rest = code
            for _ in range(n):
                chars.append(chr(97 + rest % 3))
                rest //= 3
            got = count_good_subsequences("".join(chars))
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 3279 combos, {total} good in all, checksum {check}")
    seed = 2539
    check = 0
    total = 0
    for _ in range(2000):
        seed, s = random_case(seed)
        got = count_good_subsequences(s)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} good in all, checksum {check}")


if __name__ == "__main__":
    main()
