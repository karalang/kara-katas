# LeetCode #3105 -- the ★ arm's mirror: one pass keeping the lengths of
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
    print(f"{longest_monotonic_subarray([1, 4, 3, 3, 2])} {longest_monotonic_subarray([3, 3, 3, 3])} {longest_monotonic_subarray([3, 2, 1])}")
    stairs = [i % 30 + i // 30 for i in range(300)]
    saw = [i % 25 if i % 25 < 10 else 25 - i % 25 for i in range(300)]
    print(f"{longest_monotonic_subarray(stairs)} {longest_monotonic_subarray(saw)}")
    total = 0
    check = 0
    for _ in range(5000):
        n = 1 + next_random() % 50
        nums = [1 + next_random() % 50 for _ in range(n)]
        length = longest_monotonic_subarray(nums)
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"5000 random arrays: length sum {total}, checksum {check}")


main()
