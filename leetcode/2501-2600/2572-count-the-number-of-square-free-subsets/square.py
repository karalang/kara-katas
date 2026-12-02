# LeetCode #2572: Count the Number of Square-Free Subsets -- mirrors the
# ★ arm, square.kara: subsets counted by the mask of their primes.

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


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [[3, 4, 4, 5], [1], [4], [1, 1, 1], [2, 3, 5, 7, 11, 13, 17, 19, 23, 29],
             [30, 30], [6, 10, 15], [2, 2, 2, 3, 3], list(range(1, 31))]
    for nums in fixed:
        print(f"{show(nums)} -> {square_free_subsets(nums)}")
    for count, most in [(2000, 12), (20, 1000)]:
        total = check = 0
        for _ in range(count):
            n = next_random() % most + 1
            nums = [next_random() % 30 + 1 for _ in range(n)]
            a = square_free_subsets(nums)
            total += a
            check = (check * 31 + a) % 1000000007
        print(f"{count} arrays of up to {most} numbers: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
