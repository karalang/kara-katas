# LeetCode #3011: Find if Array Can Be Sorted -- the bench twin of
# sortable.kara: one pass over the runs of neighbours sharing a set-bit
# count, each run's smallest checked against the previous run's largest.


def can_sort_array(nums):
    before = 0
    low = high = nums[0]
    for i in range(1, len(nums)):
        if bin(nums[i]).count("1") == bin(nums[i - 1]).count("1"):
            low = min(low, nums[i])
            high = max(high, nums[i])
        else:
            if low < before:
                return False
            before = high
            low = high = nums[i]
    return low >= before


seed = 3011


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 100000, 2
    cases = []
    for c in range(count):
        kind = c % 4
        if kind == 0:
            nums = [1 << (next_random() % 8) for _ in range(100)]
        elif kind == 1:
            nums = [1 + next_random() % 3 for _ in range(100)]
        elif kind == 2:
            nums = [1 + next_random() % 8 for _ in range(100)]
        else:
            nums = [1 + next_random() % 255 for _ in range(100)]
        if kind == 3:
            nums.sort()
            i = next_random() % 100
            j = next_random() % 100
            nums[i], nums[j] = nums[j], nums[i]
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + (2 if can_sort_array(nums) else 1) + rnd) % 1000000007
    print(f"{count} arrays of 100 values, {rounds} rounds: checksum {check}")


main()
