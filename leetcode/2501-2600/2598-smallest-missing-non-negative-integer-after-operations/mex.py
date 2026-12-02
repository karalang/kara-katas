# LeetCode #2598: Smallest Missing Non-negative Integer After Operations
# -- a Python mirror of the ★ arm (mex.kara): the numbers counted by
# remainder mod value, then m walked up from 0 using one number of m's
# remainder each time. Prints the same output as every arm.


def find_smallest_integer(nums, value):
    count = [0] * value
    for x in nums:
        count[x % value] += 1
    m = 0
    while count[m % value] > 0:
        count[m % value] -= 1
        m += 1
    return m


# ---- test harness ---------------------------------------------------------

seed = 2598


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(nums):
    return "[" + ", ".join(str(x) for x in nums) + "]"


def main():
    fixed = [
        ([1, -10, 7, 13, 6, 8], 5),
        ([1, -10, 7, 13, 6, 8], 7),
        ([0], 1),
        ([-1000000000], 100000),
        ([3, 13, -7, 23], 10),
        ([5, -5, 1000000000, 7], 1),
    ]
    for nums, value in fixed:
        print(f"{show(nums)}, value {value} -> {find_smallest_integer(nums, value)}")
    for count, most, spread, widest in [(300, 12, 20, 6), (20, 2000, 1000000000, 3000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = 2000 if most == 2000 else next_random() % most + 1
            nums = []
            for _ in range(n):
                hi = next_random()
                lo = next_random()
                nums.append((hi * 32768 + lo) % (2 * spread + 1) - spread)
            value = next_random() % widest + 1
            answer = find_smallest_integer(nums, value)
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} arrays of up to {most} numbers within {spread}, value up to {widest}: total {total}, checksum {check}")


main()
