# LeetCode #3101 bench -- the ★ arm's mirror: a running alternating run
# length, reset to 1 wherever two neighbours match, added up.


def count_alternating_subarrays(nums):
    run = 0
    total = 0
    for i in range(len(nums)):
        if i > 0 and nums[i] != nums[i - 1]:
            run += 1
        else:
            run = 1
        total += run
    return total


seed = 3101


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size = 16, 1000000
    cases = []
    for r in range(count):
        # each value flipped from the last with chance (90 + r) in 100
        nums = [0]
        for _ in range(1, size):
            last = nums[-1]
            nums.append(1 - last if next_random() % 100 < 90 + r else last)
        cases.append(nums)
    check = 0
    for nums in cases:
        check = (check * 31 + count_alternating_subarrays(nums)) % 1000000007
    print(f"{count} arrays of {size} values: checksum {check}")


main()
