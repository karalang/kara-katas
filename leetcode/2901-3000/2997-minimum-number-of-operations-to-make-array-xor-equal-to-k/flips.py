# LeetCode #2997: Minimum Number of Operations to Make Array XOR Equal to
# K -- the mirror of flips.kara: the XOR of every number folded with k,
# and each bit still set one flip.


def min_operations(nums, k):
    x = k
    for v in nums:
        x ^= v
    return bin(x).count("1")


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def main():
    print(f"{min_operations([2, 1, 3, 4], 1)} {min_operations([2, 0, 2, 0], 0)}")
    big = [1000000] * 100000
    print(f"{min_operations(big, 0)} {min_operations(big, 1000000)} {min_operations(big, 524287)}")
    SEED[0] = 2997
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 100
        nums = []
        for _ in range(n):
            hi = next_random()
            nums.append((hi * 32768 + next_random()) % 1000001)
        hi = next_random()
        k = (hi * 32768 + next_random()) % 1000001
        flips = min_operations(nums, k)
        total += flips
        check = (check * 31 + flips) % 1000000007
    print(f"20000 random lists: flips {total}, checksum {check}")


main()
