# LeetCode #3300 -- the bench, in Python, the same as digits.kara: each
# value replaced by the sum of its digits, taken off the end with % 10
# and // 10, and the least of those kept.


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



def main():
    # 2000 arrays of 100 values, the constraints' most, from 1 to 10000,
    # all drawn before any is answered, then answered 60 times over
    global seed
    seed = 3300
    cases = [[1 + next_random() % 10000 for _ in range(100)] for _ in range(2000)]
    total = 0
    check = 0
    for _ in range(60):
        for nums in cases:
            least = min_element(nums)
            total += least
            check = (check * 31 + least) % 1000000007
    print(f"2000 arrays of 100 values, 60 rounds: least sum {total}, checksum {check}")


main()
