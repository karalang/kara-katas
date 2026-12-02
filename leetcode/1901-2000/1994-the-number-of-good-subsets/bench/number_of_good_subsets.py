# LeetCode #1994: The Number of Good Subsets -- bench, the ★ arm in Python

MOD = 1_000_000_007
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def prime_mask(v):
    mask = 0
    x = v
    for i in range(10):
        p = PRIMES[i]
        if x % p == 0:
            x //= p
            if x % p == 0:
                return -1
            mask |= 1 << i
    return mask


def number_of_good_subsets(nums):
    count = [0] * 31
    for x in nums:
        count[x] += 1
    ways = [0] * 1024
    ways[0] = 1
    for v in range(2, 31):
        m = prime_mask(v)
        if count[v] == 0 or m < 0:
            continue
        for mask in range(1023, -1, -1):
            if mask & m == 0:
                ways[mask | m] = (ways[mask | m] + ways[mask] * count[v]) % MOD
    total = 0
    for mask in range(1, 1024):
        total = (total + ways[mask]) % MOD
    for _ in range(count[1]):
        total = total * 2 % MOD
    return total


seed = 1994


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    lists = []
    for _ in range(10):
        lists.append([1 + next_random() % 30 for _ in range(20000)])
    check = 0
    for _ in range(2000):
        check = (check * 31 + number_of_good_subsets(lists[check % 10])) % 1000000007
    print(f"2000 calls: checksum {check}")


main()
