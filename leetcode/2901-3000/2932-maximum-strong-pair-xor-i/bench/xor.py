# LeetCode #2932: Maximum Strong Pair XOR I -- the bench's Python mirror
# (xor.kara here): the ★ arm, every pair tried, over the same 4000
# arrays.

seed = 2932


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def maximum_strong_pair_xor(nums):
    best = 0
    for x in nums:
        for y in nums:
            if abs(x - y) <= min(x, y):
                best = max(best, x ^ y)
    return best


def main():
    count, rounds = 4000, 12
    arrays = [[1 + next_random() % 100 for _ in range(50)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for nums in arrays:
            check = (check * 31 + maximum_strong_pair_xor(nums) + rnd) % 1000000007
    print(f"{count} arrays of 50, {rounds} rounds: checksum {check}")


main()
