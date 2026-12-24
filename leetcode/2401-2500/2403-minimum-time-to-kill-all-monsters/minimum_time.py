#!/usr/bin/env python3
# LeetCode #2403: Minimum Time to Kill All Monsters --
# Python mirror of the star arm: bottom-up DP over the set of
# monsters already killed. The gain is 1 + popcount(mask), and
# killing monster i next waits ceil(power[i] / gain) days.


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


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 7
    power = []
    for _ in range(n):
        seed, r = next_random(seed)
        power.append(1 + r % 20)
    return seed, power


def main():
    shown = [
        minimum_time([3, 1, 4]),
        minimum_time([1, 1, 4]),
        minimum_time([1, 2, 4, 9]),
        minimum_time([1]),
        minimum_time([5]),
        minimum_time([2, 2]),
        minimum_time([1, 1, 1, 1]),
        minimum_time([9, 1, 2, 4]),
        minimum_time([4, 3, 2, 1]),
        minimum_time([10, 1]),
        minimum_time([100, 1, 1]),
        minimum_time([7, 7, 7]),
        minimum_time([6, 10, 15]),
        minimum_time([1, 2, 3, 4, 5]),
        minimum_time([8, 8, 1, 1]),
        minimum_time([1000000, 1]),
        minimum_time([]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every array of 1..5 monsters with powers from
    # {1, 2, 4, 9, 16} -- 3905 combos
    check = 0
    total = 0
    values = [1, 2, 4, 9, 16]
    for n in range(1, 6):
        for code in range(5 ** n):
            power = []
            rest = code
            for _ in range(n):
                power.append(values[rest % 5])
                rest //= 5
            got = minimum_time(power)
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 3905 combos, {total} days in all, checksum {check}")
    seed = 2403
    check = 0
    total = 0
    for _ in range(2000):
        seed, power = random_case(seed)
        got = minimum_time(power)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} days in all, checksum {check}")


if __name__ == "__main__":
    main()
