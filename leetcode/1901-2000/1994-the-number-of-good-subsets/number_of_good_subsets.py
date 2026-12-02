# LeetCode #1994: The Number of Good Subsets -- the ★ arm in Python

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


# ---- test harness ----------------------------------------------------------

seed = 1994


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{number_of_good_subsets([1, 2, 3, 4])} {number_of_good_subsets([4, 2, 3, 15])}")
    edges = [
        number_of_good_subsets([1]),
        number_of_good_subsets([1, 1, 2]),
        number_of_good_subsets([4, 9, 25, 8, 12]),
        number_of_good_subsets([30]),
        number_of_good_subsets([2, 2]),
        number_of_good_subsets([6, 10, 15]),
    ]
    print(" ".join(str(x) for x in edges))
    ones = [1] * 100000
    cycle = [1 + i % 30 for i in range(100000)]
    rnd = [1 + next_random() % 30 for _ in range(100000)]
    print(f"the most: {number_of_good_subsets(ones)} {number_of_good_subsets(cycle)} {number_of_good_subsets(rnd)}")
    good = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        nums = [1 + next_random() % 30 for _ in range(n)]
        got = number_of_good_subsets(nums)
        if got > 0:
            good += 1
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: {good} with a good subset, checksum {check}")


main()
