# LeetCode #2997: Minimum Number of Operations to Make Array XOR Equal to
# K -- the bench: 100 lists of 10^5 numbers up to 10^6, LeetCode's most,
# each with a k, answered 10 times by ★.


def min_operations(nums, k):
    x = k
    for v in nums:
        x ^= v
    return bin(x).count("1")


SEED = [2997]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def main():
    count, rounds = 100, 10
    cases = []
    for _ in range(count):
        nums = []
        for _ in range(100000):
            hi = next_random()
            nums.append((hi * 32768 + next_random()) % 1000001)
        hi = next_random()
        k = (hi * 32768 + next_random()) % 1000001
        cases.append((nums, k))
    check = 0
    for rnd in range(rounds):
        for nums, k in cases:
            check = (check * 31 + min_operations(nums, k) + rnd) % 1000000007
    print(f"{count} lists of 100000 numbers, {rounds} rounds: checksum {check}")


main()
