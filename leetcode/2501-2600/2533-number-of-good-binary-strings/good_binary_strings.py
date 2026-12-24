#!/usr/bin/env python3
# LeetCode #2533: Number of Good Binary Strings --
# Python mirror of the star arm: a rolling ring of counts,
# ways[i] = ways[i - one_group] + ways[i - zero_group]
# (mod 1e9+7) from ways[0] = 1, summed over the requested
# length range as each count is produced.

MOD = 1000000007


def good_binary_strings(min_length, max_length, one_group, zero_group):
    if min_length < 1 or max_length < min_length or one_group < 1 or zero_group < 1:
        return 0
    w = max(one_group, zero_group) + 1
    dp = [0] * w
    ans = 0
    for i in range(max_length + 1):
        if i == 0:
            ways = 1
        else:
            ways = 0
            if i >= one_group:
                ways += dp[(i - one_group) % w]
            if i >= zero_group:
                ways += dp[(i - zero_group) % w]
            ways %= MOD
        dp[i % w] = ways
        if i >= min_length:
            ans = (ans + ways) % MOD
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    min_length = 1 + r % 6
    seed, r = next_random(seed)
    max_length = min_length + r % 5
    seed, r_one = next_random(seed)
    one_group = 7 if r_one % 16 == 0 else 1 + r_one % 4
    seed, r_zero = next_random(seed)
    zero_group = 6 if r_zero % 16 == 8 else 1 + r_zero % 4
    return seed, min_length, max_length, one_group, zero_group


def main():
    shown = [
        good_binary_strings(2, 3, 1, 2),
        good_binary_strings(2, 3, 2, 2),
        good_binary_strings(1, 1, 1, 1),
        good_binary_strings(1, 2, 1, 1),
        good_binary_strings(3, 3, 1, 1),
        good_binary_strings(2, 4, 2, 1),
        good_binary_strings(1, 3, 2, 2),
        good_binary_strings(4, 4, 2, 2),
        good_binary_strings(5, 5, 2, 3),
        good_binary_strings(6, 6, 2, 3),
        good_binary_strings(1, 10, 1, 2),
        good_binary_strings(10, 10, 3, 3),
        good_binary_strings(9, 9, 3, 3),
        good_binary_strings(1, 1, 2, 1),
        good_binary_strings(1, 1, 2, 2),
        good_binary_strings(0, 3, 1, 1),
        good_binary_strings(3, 2, 1, 1),
        good_binary_strings(1, 3, 0, 1),
        good_binary_strings(1, 3, 1, 0),
        good_binary_strings(7, 12, 3, 5),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every min_length 1..6, max_length to
    # 10, both group sizes 1..4 -- 720 combos
    check = 0
    total = 0
    for min_length in range(1, 7):
        for max_length in range(min_length, 11):
            for one_group in range(1, 5):
                for zero_group in range(1, 5):
                    got = good_binary_strings(min_length, max_length, one_group, zero_group)
                    total += got
                    check = (check * 131 + got) % MOD
    print(f"big sweep: 720 combos, {total} good in all, checksum {check}")
    seed = 2533
    check = 0
    total = 0
    for _ in range(2000):
        seed, min_length, max_length, one_group, zero_group = random_case(seed)
        got = good_binary_strings(min_length, max_length, one_group, zero_group)
        total += got
        check = (check * 131 + got) % MOD
    print(f"2000 random cases: {total} good in all, checksum {check}")


if __name__ == "__main__":
    main()
