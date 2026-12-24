# LeetCode #2599: Make the Prefix Sum Non-negative
# -- a Python mirror of the star arm (prefix_nonneg.kara): scan
# keeping the prefix sum of the elements not deferred, every
# negative seen pushed on a min-heap; when the sum goes
# negative, defer the most negative element seen so far.
# Prints the same output as every arm.

import heapq


def make_pref_sum_non_negative(nums):
    negatives = []
    total = 0
    ops = 0
    for x in nums:
        total += x
        if x < 0:
            heapq.heappush(negatives, x)
        while total < 0:
            total -= heapq.heappop(negatives)
            ops += 1
    return ops


# ---- test harness ---------------------------------------------------------

seed = 2599


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    return (next_random() * 32768 + next_random()) * 32768 + next_random()


def draw_array(n, spread):
    while True:
        nums = [wide_random() % (2 * spread + 1) - spread
                for _ in range(n)]
        if sum(nums) >= 0:
            return nums


def show(nums):
    return "[" + ", ".join(str(x) for x in nums) + "]"


def main():
    fixed = [
        [2, 3, -5, 4],
        [3, -5, -2, 6],
        [0],
        [-1, -2, 3],
        [5, -5],
        [-1000000000, 1000000000],
        [-5, -4, -3, 20],
        [1, -2, 1],
        [4, -1, -4, 2],
    ]
    print("; ".join(
        f"{show(nums)} -> {make_pref_sum_non_negative(nums)}"
        for nums in fixed))
    count = 0
    total = 0
    check = 0
    for code in range(15625):
        rest = code
        nums = []
        for _ in range(6):
            nums.append(rest % 5 - 2)
            rest //= 5
        if sum(nums) < 0:
            continue
        got = make_pref_sum_non_negative(nums)
        count += 1
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"big sweep: {count} arrays of 6 numbers from -2 to 2 "
          f"with non-negative total, total {total}, checksum {check}")
    for cases, most, spread in [(2000, 12, 10), (20, 14, 1000000000)]:
        total = 0
        check = 0
        for _ in range(cases):
            n = 14 if most == 14 else next_random() % most + 1
            nums = draw_array(n, spread)
            got = make_pref_sum_non_negative(nums)
            total += got
            check = (check * 131 + got) % 1000000007
        print(f"{cases} random arrays, length up to {most}, "
              f"values within {spread}: total {total}, checksum {check}")


main()
