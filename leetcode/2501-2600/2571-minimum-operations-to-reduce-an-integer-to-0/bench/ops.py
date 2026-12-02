# LeetCode #2571: Minimum Operations to Reduce an Integer to 0 -- the ★
# arm's greedy from the lowest bit, benched; mirrors ops.kara.

MOD = 1000000007


def min_operations(n):
    ops = 0
    while n > 0:
        if n & 1 == 0:
            n >>= 1
        elif n & 3 == 3:
            n += 1
            ops += 1
        else:
            n -= 1
            ops += 1
    return ops


seed = 2571


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = next_random()
    return hi * 32768 + next_random()


def main():
    nums = [wide() % 100000 + 1 for _ in range(300000)]
    count = len(nums)
    check = 0
    for p in range(20):
        for _ in range(1000):
            at = wide() % count
            nums[at] = wide() % 100000 + 1
        start = check % count
        for i in range(count):
            check = (check * 31 + min_operations(nums[(start + i) % count]) + p) % MOD
    print(f"20 passes over 300000 numbers to 10^5: checksum {check}")


main()
