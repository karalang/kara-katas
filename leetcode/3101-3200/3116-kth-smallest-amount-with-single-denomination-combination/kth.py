# LeetCode #3116 -- the ★ arm's mirror: binary search on the amount,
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


def denominations(m):
    coins = []
    while len(coins) < m:
        c = 1 + next_random() % 25
        if c not in coins:
            coins.append(c)
    return coins


def main():
    print(f"{find_kth_smallest([3, 6, 9], 3)} {find_kth_smallest([5, 2], 7)}")
    high = list(range(11, 26))
    print(f"{find_kth_smallest(high, 200000)} {find_kth_smallest([19, 21, 23, 25], 150000)}")
    total = 0
    check = 0
    for _ in range(5000):
        m = 1 + next_random() % 6
        coins = denominations(m)
        k = 1 + next_random() % 300
        amount = find_kth_smallest(coins, k)
        total += amount
        check = (check * 31 + amount) % 1000000007
    print(f"5000 random sets: amount sum {total}, checksum {check}")


main()
