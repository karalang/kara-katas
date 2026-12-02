# LeetCode #3010: Divide an Array Into Subarrays With Minimum Cost I --
# mirrors cost.kara: nums[0] and the two smallest values after it, kept
# in one pass as the smallest and the runner-up.


def minimum_cost(nums):
    smallest = runner_up = 2**63 - 1
    for x in nums[1:]:
        if x < smallest:
            runner_up = smallest
            smallest = x
        elif x < runner_up:
            runner_up = x
    return nums[0] + smallest + runner_up


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    first = minimum_cost([1, 2, 3, 12])
    second = minimum_cost([5, 4, 3])
    third = minimum_cost([10, 3, 1, 1])
    print(f"{first} {second} {third}")
    same = [50] * 50
    falling = list(range(50, 0, -1))
    rising = list(range(1, 51))
    print(f"{minimum_cost(same)} {minimum_cost(falling)} {minimum_cost(rising)}")
    seed = [3010]
    total = 0
    check = 0
    for _ in range(20000):
        n = 3 + next_random(seed) % 48
        top = [1, 3, 10, 50][next_random(seed) % 4]
        nums = [1 + next_random(seed) % top for _ in range(n)]
        cost = minimum_cost(nums)
        total += cost
        check = (check * 31 + cost) % 1000000007
    print(f"20000 random arrays: cost {total}, checksum {check}")


main()
