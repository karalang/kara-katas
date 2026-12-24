# LeetCode #2599: Make the Prefix Sum Non-negative
# -- the star arm in Python, benched: the same scan and
# the same workload as prefix_nonneg.kara.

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


seed = 2599


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    return (next_random() * 32768 + next_random()) * 32768 + next_random()


def main():
    check = 0
    for _ in range(10):
        while True:
            nums = [wide_random() % 2000000001 - 1000000000
                    for _ in range(100000)]
            if sum(nums) >= 0:
                break
        got = make_pref_sum_non_negative(nums)
        check = (check * 131 + got) % 1000000007
    print(f"10 random cases of 100000 numbers: checksum {check}")


main()
