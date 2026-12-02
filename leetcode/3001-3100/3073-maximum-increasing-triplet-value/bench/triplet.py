# LeetCode #3073 -- the bench twin of triplet.kara: the values before
# kept in a sorted list with bisect, as Python has no ordered set.
from bisect import bisect_left, insort


def maximum_triplet_value(nums):
    n = len(nums)
    largest_after = [0] * n
    largest_after[n - 1] = -(2 ** 63)
    for j in range(n - 2, -1, -1):
        largest_after[j] = max(largest_after[j + 1], nums[j + 1])
    seen = [nums[0]]
    best = -(2 ** 63)
    for j in range(1, n - 1):
        v = nums[j]
        if largest_after[j] > v:
            k = bisect_left(seen, v)
            if k > 0:
                best = max(best, seen[k - 1] - v + largest_after[j])
        insort(seen, v)
    return best


seed = 3073


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size, rounds = 100, 10000, 2
    cases = []
    for _ in range(count):
        nums = []
        for _ in range(size):
            hi = nr()
            nums.append(1 + (hi * 32768 + nr()) % 1000000000)
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + maximum_triplet_value(nums) % 1000000007 + rnd) % 1000000007
    print(f"{count} arrays of {size} values, {rounds} rounds: checksum {check}")


main()
