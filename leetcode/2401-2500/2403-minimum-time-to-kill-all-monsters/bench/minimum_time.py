#!/usr/bin/env python3
# LeetCode #2403 bench -- Python: the star arm (bottom-up DP over
# the killed set, gain = 1 + popcount(mask)) on 200 random cases from the LCG, 12 monsters each, powers 1..1000000.


def minimum_time(power):
    n = len(power)
    dp = [1 << 62] * (1 << n)
    dp[0] = 0
    for mask in range(1 << n):
        gain = bin(mask).count("1") + 1
        for i in range(n):
            if mask & (1 << i) == 0:
                wait = (power[i] + gain - 1) // gain
                nxt = mask | (1 << i)
                if dp[mask] + wait < dp[nxt]:
                    dp[nxt] = dp[mask] + wait
    return dp[(1 << n) - 1]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2403
    check = 0
    for _ in range(200):
        power = []
        for _ in range(12):
            seed, r = next_random(seed)
            power.append(1 + r % 1000000)
        got = minimum_time(power)
        check = (check * 131 + got) % 1000000007
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()
