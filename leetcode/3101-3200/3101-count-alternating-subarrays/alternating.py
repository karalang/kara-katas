# LeetCode #3101 -- the ★ arm's mirror: a running alternating run length,
# reset to 1 wherever two neighbours match, added up.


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
    print(f"{count_alternating_subarrays([0, 1, 1, 1])} {count_alternating_subarrays([1, 0, 1, 0])}")
    alternating = [i % 2 for i in range(4000)]
    broken = [(i - i // 5) % 2 for i in range(4000)]
    print(f"{count_alternating_subarrays(alternating)} {count_alternating_subarrays(broken)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 60
        chance = 1 + next_random() % 3
        nums = [next_random() % 2]
        for _ in range(1, n):
            last = nums[-1]
            nums.append(1 - last if next_random() % 4 < chance else last)
        count = count_alternating_subarrays(nums)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"20000 random arrays: count sum {total}, checksum {check}")


main()
