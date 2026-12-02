# LeetCode #2602: Minimum Operations to Make All Array Elements Equal -- a
# Python mirror of the ★ arm (equal.kara): the numbers sorted with their
# prefix sums, and each query split by binary search into the numbers
# below it and the rest. Prints the same output as every arm.

from bisect import bisect_left


def min_operations(nums, queries):
    s = sorted(nums)
    n = len(s)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + s[i]
    answers = []
    for q in queries:
        k = bisect_left(s, q)
        answers.append(k * q - prefix[k] + (prefix[n] - prefix[k]) - (n - k) * q)
    return answers


# ---- test harness ---------------------------------------------------------

seed = 2602


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(nums):
    return "[" + ", ".join(str(x) for x in nums) + "]"


def main():
    fixed = [
        ([3, 1, 6, 8], [1, 5]),
        ([2, 9, 6, 3], [10]),
        ([7], [7, 1, 100]),
        ([5, 5, 5], [1, 5, 9]),
        ([4, 2, 8, 6], [2, 4, 6, 8, 5]),
        ([1000000000, 1, 1000000000], [1, 1000000000]),
    ]
    for nums, queries in fixed:
        print(f"{show(nums)}, {show(queries)} -> {show(min_operations(nums, queries))}")
    for count, most, top in [(300, 10, 20), (3, 2000, 1000000000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = 2000 if most == 2000 else next_random() % most + 1
            m = 2000 if most == 2000 else next_random() % most + 1
            nums = []
            for _ in range(n):
                hi = next_random()
                lo = next_random()
                nums.append((hi * 32768 + lo) % top + 1)
            queries = []
            for _ in range(m):
                hi = next_random()
                lo = next_random()
                queries.append((hi * 32768 + lo) % (top + 5) + 1)
            for answer in min_operations(nums, queries):
                total += answer
                check = (check * 31 + answer) % 1000000007
        print(f"{count} cases of up to {most} numbers to {top}: total {total}, checksum {check}")


main()
