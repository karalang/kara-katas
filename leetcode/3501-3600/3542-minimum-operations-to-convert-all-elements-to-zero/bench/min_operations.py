#!/usr/bin/env python3
# LeetCode #3542 bench -- Python: the star
# arm (one pass with a monotonic increasing
# stack) on 4000 arrays of length 2000
# generated in the loop from the LCG (seed
# 3542): each step advances seed = (seed *
# 1103515245 + 12345) % 2147483648 and takes
# the value seed % 100001, covering the full
# constraint range 0..=100000. Generation is
# inside the timed region. The checksum
# folds in every answer as check = (check *
# 131 + got) % 1000000007.


def min_operations(nums):
    stack = []
    ops = 0
    for x in nums:
        if x == 0:
            stack.clear()
            continue
        while stack and stack[-1] > x:
            stack.pop()
        if not stack or stack[-1] < x:
            stack.append(x)
            ops += 1
    return ops


def main():
    seed = 3542
    check = 0
    for _case in range(4000):
        nums = []
        for _i in range(2000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            nums.append(seed % 100001)
        check = (check * 131 + min_operations(nums)) % 1000000007
    print(f"4000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
