# LeetCode #2572: Count the Number of Square-Free Subsets -- the ★ arm's
# subsets counted by prime mask, benched; mirrors square.kara.

MOD = 1000000007
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def prime_mask(x):
    mask = 0
    for i, p in enumerate(PRIMES):
        if x % (p * p) == 0:
            return None
        if x % p == 0:
            mask |= 1 << i
    return mask


def square_free_subsets(nums):
    ways = [0] * (1 << 10)
    ways[0] = 1
    for x in nums:
        m = prime_mask(x)
        if m is not None:
            for mask in range((1 << 10) - 1, -1, -1):
                if mask & m == 0:
                    ways[mask | m] = (ways[mask | m] + ways[mask]) % MOD
    return (sum(ways) - 1) % MOD


seed = 2572


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    arrays = [[next_random() % 30 + 1 for _ in range(1000)] for _ in range(100)]
    count = len(arrays)
    check = 0
    for p in range(10):
        for a in range(count):
            at = next_random() % 1000
            arrays[a][at] = next_random() % 30 + 1
        start = check % count
        for i in range(count):
            check = (check * 31 + square_free_subsets(arrays[(start + i) % count]) + p) % MOD
    print(f"10 passes over 100 arrays of 1000 numbers: checksum {check}")


main()
