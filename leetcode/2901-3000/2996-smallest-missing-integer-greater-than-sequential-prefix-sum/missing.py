# LeetCode #2996: Smallest Missing Integer Greater Than Sequential Prefix
# Sum -- the mirror of missing.kara: the prefix summed while each number
# is one more than the one before, the numbers marked in a table of 51,
# and the first unmarked one from the sum up.


def missing_integer(nums):
    total = nums[0]
    i = 1
    while i < len(nums) and nums[i] == nums[i - 1] + 1:
        total += nums[i]
        i += 1
    seen = [False] * 51
    for x in nums:
        seen[x] = True
    x = total
    while x <= 50 and seen[x]:
        x += 1
    return x


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def main():
    print(f"{missing_integer([1, 2, 3, 2, 5])} {missing_integer([3, 4, 5, 1, 12, 14, 13])}")
    run = list(range(1, 51))
    whole = missing_integer(run)
    run[0], run[49] = run[49], run[0]
    print(f"{whole} {missing_integer(run)}")
    SEED[0] = 2996
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 50
        start = 1 + next_random() % 50
        length = 1 + next_random() % min(51 - start, n)
        nums = list(range(start, start + length))
        while len(nums) < n:
            nums.append(1 + next_random() % 50)
        x = missing_integer(nums)
        total += x
        check = (check * 31 + x) % 1000000007
    print(f"20000 random lists: answers {total}, checksum {check}")


main()
