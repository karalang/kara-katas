# LeetCode #3105 bench -- the ★ arm's mirror: one pass keeping the lengths of
# the strictly rising and strictly falling runs ending at each value.


def longest_monotonic_subarray(nums):
    rising = 1
    falling = 1
    best = 1
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            rising += 1
            falling = 1
        elif nums[i] < nums[i - 1]:
            falling += 1
            rising = 1
        else:
            rising = 1
            falling = 1
        best = max(best, rising, falling)
    return best


seed = 3105


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size = 12, 1000000
    cases = []
    for r in range(count):
        # a walk that steps up with chance (50 + r) in 100, else down,
        # level one time in 20
        nums = [0]
        for _ in range(1, size):
            roll = next_random() % 100
            step = 0 if roll < 5 else (1 if roll < 55 + r else -1)
            nums.append(nums[-1] + step)
        cases.append(nums)
    check = 0
    for nums in cases:
        check = (check * 31 + longest_monotonic_subarray(nums)) % 1000000007
    print(f"{count} walks of {size} values: checksum {check}")


main()
