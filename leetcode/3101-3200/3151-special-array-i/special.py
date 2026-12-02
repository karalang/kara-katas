# LeetCode #3151 -- the ★ arm's mirror: each value against the one
# before it, returning false at the first pair of the same parity.


def is_array_special(nums):
    for i in range(1, len(nums)):
        if nums[i] % 2 == nums[i - 1] % 2:
            return False
    return True


seed = 3151


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(n):
    start = next_random() % 2
    nums = [2 * (next_random() % 50) + 1 - (start + i) % 2 for i in range(n)]
    if next_random() % 2 == 0:
        i = next_random() % n
        nums[i] = 1 + next_random() % 100
    return nums


def show(b):
    return "true" if b else "false"


def main():
    print(f"{show(is_array_special([1]))} {show(is_array_special([2, 1, 4]))} {show(is_array_special([4, 3, 1, 6]))}")
    long = [100 - i for i in range(100)]
    alternating = is_array_special(long)
    long[99] = 2
    print(f"100 values: {show(alternating)} {show(is_array_special(long))}")
    special = 0
    check = 0
    for case in range(3000):
        n = 1 + next_random() % 12
        if is_array_special(draw(n)):
            special += 1
            check = (check * 31 + case) % 1000000007
    print(f"3000 random arrays: {special} special, checksum {check}")


main()
