# LeetCode #3151 -- the ★ arm's mirror: each value against the one
# before it, returning false at the first pair of the same parity.


def is_array_special(nums):
    for i in range(1, len(nums)):
        if nums[i] % 2 == nums[i - 1] % 2:
            return False
    return True



seed = 3151


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    arrays = []
    for _ in range(10000):
        start = next_random() % 2
        nums = [2 * (next_random() % 50) + 1 - (start + i) % 2 for i in range(100)]
        if next_random() % 4 == 0:
            nums[99] = nums[98]
        arrays.append(nums)
    special = 0
    check = 0
    for _ in range(90):
        for case, nums in enumerate(arrays):
            if is_array_special(nums):
                special += 1
                check = (check * 31 + case) % 1000000007
    print(f"10000 arrays of 100 values, 90 rounds: {special} special, checksum {check}")


main()
