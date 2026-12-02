# LeetCode #3116 bench -- the ★ arm's mirror: binary search on the amount,
# the reachable amounts up to x counted by inclusion-exclusion over the
# subsets of denominations, each subset's lcm built from the subset
# without its lowest bit.

from math import gcd


def find_kth_smallest(coins, k):
    m = len(coins)
    lcm = [1] * (1 << m)
    sign = [-1] * (1 << m)
    for mask in range(1, 1 << m):
        low = mask & -mask
        rest = mask ^ low
        c = coins[low.bit_length() - 1]
        lcm[mask] = lcm[rest] // gcd(lcm[rest], c) * c
        sign[mask] = -sign[rest]

    def reach(x):
        return sum(sign[mask] * (x // lcm[mask]) for mask in range(1, 1 << m))

    low = 1
    high = min(coins) * k
    while low < high:
        middle = low + (high - low) // 2
        if reach(middle) >= k:
            high = middle
        else:
            low = middle + 1
    return low


seed = 3116


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, m = 6000, 8
    # 8 different denominations from 1 to 25, k up to 2 * 10^9
    cases = []
    for _ in range(count):
        coins = []
        while len(coins) < m:
            c = 1 + next_random() % 25
            if c not in coins:
                coins.append(c)
        k = 1 + (next_random() * 65536 + next_random()) % 2000000000
        cases.append((coins, k))
    check = 0
    for coins, k in cases:
        check = (check * 31 + find_kth_smallest(coins, k)) % 1000000007
    print(f"{count} sets of {m} denominations: checksum {check}")


main()
