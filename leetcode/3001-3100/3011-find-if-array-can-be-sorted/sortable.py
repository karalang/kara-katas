# LeetCode #3011: Find if Array Can Be Sorted -- mirrors sortable.kara:
# one pass over the runs of neighbours sharing a set-bit count, each
# run's smallest checked against the previous run's largest.


def can_sort_array(nums):
    before = 0
    low = high = nums[0]
    for i in range(1, len(nums)):
        if bin(nums[i]).count("1") == bin(nums[i - 1]).count("1"):
            low = min(low, nums[i])
            high = max(high, nums[i])
        else:
            if low < before:
                return False
            before = high
            low = high = nums[i]
    return low >= before


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def text(b):
    return "true" if b else "false"


def main():
    first = can_sort_array([8, 4, 2, 30, 15])
    second = can_sort_array([1, 2, 3, 4, 5])
    third = can_sort_array([3, 16, 8, 4, 2])
    print(f"{text(first)} {text(second)} {text(third)}")
    powers = [1 << (7 - i % 8) for i in range(100)]
    rising = list(range(1, 101))
    falling = list(range(100, 0, -1))
    print(f"{text(can_sort_array(powers))} {text(can_sort_array(rising))} {text(can_sort_array(falling))}")
    seed = [3011]
    yes = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random(seed) % 100
        kind = next_random(seed) % 4
        if kind == 0:
            nums = [1 << (next_random(seed) % 8) for _ in range(n)]
        elif kind == 1:
            nums = [1 + next_random(seed) % 3 for _ in range(n)]
        elif kind == 2:
            nums = [1 + next_random(seed) % 8 for _ in range(n)]
        else:
            nums = [1 + next_random(seed) % 255 for _ in range(n)]
        if kind == 3:
            nums.sort()
            for _ in range(next_random(seed) % 3):
                i = next_random(seed) % n
                j = next_random(seed) % n
                nums[i], nums[j] = nums[j], nums[i]
        can = can_sort_array(nums)
        if can:
            yes += 1
        check = (check * 31 + (2 if can else 1)) % 1000000007
    print(f"20000 random arrays: {yes} sortable, checksum {check}")


main()
