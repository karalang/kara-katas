# LeetCode #3010: Divide an Array Into Subarrays With Minimum Cost I --
# the bench twin of cost.kara: nums[0] and the two smallest values after
# it, kept in one pass as the smallest and the runner-up.


def minimum_cost(nums):
    smallest = runner_up = 2**63 - 1
    for x in nums[1:]:
        if x < smallest:
            runner_up = smallest
            smallest = x
        elif x < runner_up:
            runner_up = x
    return nums[0] + smallest + runner_up


seed = 3010


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 200000, 10
    cases = [[1 + next_random() % 50 for _ in range(50)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + minimum_cost(nums) + rnd) % 1000000007
    print(f"{count} arrays of 50 values, {rounds} rounds: checksum {check}")


main()
