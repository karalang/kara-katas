# LeetCode #3038: Maximum Number of Operations With the Same Score I --
# the bench twin of score.kara: the first two elements fix the score,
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
    count, size, rounds = 50000, 100, 50
    seed = 3038

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        nums = []
        while len(nums) < size:
            if len(nums) >= 2 and nr() % 64 != 0:
                score = nums[0] + nums[1]
                a = 1 + nr() % (score - 1)
                nums.append(a)
                nums.append(score - a)
            else:
                nums.append(1 + nr() % 1000)
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + max_operations(nums) + rnd) % 1000000007
    print(f"{count} arrays of {size} values, {rounds} rounds: checksum {check}")


main()
