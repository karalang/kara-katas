# LeetCode #3038: Maximum Number of Operations With the Same Score I --
# the Python mirror of score.kara: the first two elements fix the score,
# and pairs are taken from the front two at a time while each sums to
# it.


def max_operations(nums):
    score = nums[0] + nums[1]
    count = 0
    i = 0
    while i + 1 < len(nums) and nums[i] + nums[i + 1] == score:
        count += 1
        i += 2
    return count


def main():
    first = max_operations([3, 2, 1, 4, 5])
    second = max_operations([3, 2, 6, 1, 4])
    print(f"{first} {second}")
    same = [7] * 100
    alternating = [1 if i % 2 == 0 else 999 for i in range(100)]
    alternating[99] = 998
    print(f"{max_operations(same)} {max_operations(alternating)}")
    seed = 3038

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = check = 0
    for _ in range(20000):
        top = [2, 10, 1000][nr() % 3]
        n = 2 + nr() % 99
        nums = []
        while len(nums) < n:
            if len(nums) >= 2 and len(nums) + 1 < n and nr() % 4 < 3:
                score = nums[0] + nums[1]
                a = 1 + nr() % (score - 1)
                nums.append(a)
                nums.append(score - a)
            else:
                nums.append(1 + nr() % top)
        count = max_operations(nums)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"20000 random arrays: {total} operations, checksum {check}")


main()
