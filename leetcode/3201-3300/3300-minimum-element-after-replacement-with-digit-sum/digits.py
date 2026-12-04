# LeetCode #3300 -- Python mirror of digits.kara: each value replaced by
# the sum of its digits, taken off the end with % 10 and // 10, and the
# least of those kept.


def digit_sum(value):
    rest = value
    total = 0
    while rest > 0:
        total += rest % 10
        rest //= 10
    return total


def min_element(nums):
    return min(digit_sum(x) for x in nums)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    global seed
    examples = [[10, 12, 13, 14], [1, 2, 3, 4], [999, 19, 199], [10000], [9999]]
    print(show([min_element(nums) for nums in examples]))
    seed = 3300
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 100
        nums = [1 + next_random() % 10000 for _ in range(n)]
        least = min_element(nums)
        total += least
        check = (check * 31 + least) % 1000000007
    print(f"3000 random arrays: least sum {total}, checksum {check}")


main()
