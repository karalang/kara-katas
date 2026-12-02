# LeetCode #1909: Remove One Element to Make the Array Strictly Increasing --
# the bench in Python: the ★ arm over 1000000 calls, as can_be_increasing.kara


def can_be_increasing(nums):
    dropped = False
    last = nums[0]
    for i in range(1, len(nums)):
        if nums[i] > last:
            last = nums[i]
            continue
        if dropped:
            return False
        dropped = True
        if i < 2 or nums[i] > nums[i - 2]:
            last = nums[i]
    return True


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    seed = [1909]
    lists = []
    for _ in range(20):
        nums = list(range(1, 1001))
        at = next_random(seed) % 1000
        nums[at] = 1 + next_random(seed) % 1000
        lists.append(nums)
    check = 0
    for i in range(1000000):
        k = (check + i) % 20
        check = (check * 31 + (2 if can_be_increasing(lists[k]) else 1)) % 1000000007
    print(f"1000000 calls: checksum {check}")


main()
