#!/usr/bin/env python3
# LeetCode #2533 bench -- Python: the star arm (rolling
# ring of counts) on 30 random cases from the LCG:
# max_length 50000..82767, min_length half of that plus
# up to 1023, both group sizes 1..64.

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


def main():
    seed = 2533
    check = 0
    for _ in range(30):
        seed, r = next_random(seed)
        max_length = 50000 + r % 32768
        seed, r = next_random(seed)
        min_length = max_length // 2 + r % 1024
        seed, r = next_random(seed)
        one_group = 1 + r % 64
        seed, r = next_random(seed)
        zero_group = 1 + r % 64
        got = good_binary_strings(min_length, max_length, one_group, zero_group)
        check = (check * 131 + got) % MOD
    print(f"30 random cases: checksum {check}")


if __name__ == "__main__":
    main()
