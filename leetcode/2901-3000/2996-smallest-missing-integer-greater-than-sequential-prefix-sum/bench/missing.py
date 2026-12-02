# LeetCode #2996: Smallest Missing Integer Greater Than Sequential Prefix
# Sum -- the bench: 100000 lists of 50 numbers up to 50, LeetCode's
# most, each a sequential run then random numbers, answered 100 times by ★.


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


SEED = [2996]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def main():
    count, rounds = 100000, 100
    cases = []
    for _ in range(count):
        start = 1 + next_random() % 50
        length = 1 + next_random() % (51 - start)
        nums = list(range(start, start + length))
        while len(nums) < 50:
            nums.append(1 + next_random() % 50)
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + missing_integer(nums) + rnd) % 1000000007
    print(f"{count} lists of 50 numbers, {rounds} rounds: checksum {check}")


main()
