#!/usr/bin/env python3
# LeetCode #3542: Minimum Operations to
# Convert All Elements to Zero -- Python
# mirror of the star arm: one pass with a
# monotonic increasing stack. A zero clears
# the stack; a positive x pops every larger
# open value and starts a new chain (one
# more operation) unless x is already the
# open top. Output is byte-identical to the
# Kara arms.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_nums(seed, n, bound):
    nums = []
    for _i in range(n):
        seed, draw = next_random(seed)
        nums.append(draw % bound)
    return seed, nums


def main():
    cases = [
        [0, 2],
        [3, 1, 2, 1],
        [1, 2, 1, 2, 1, 2],
        [],
        [0],
        [0, 0, 0],
        [5],
        [5, 5, 5],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [2, 1, 2],
        [2, 2, 1, 2, 2],
        [0, 1, 0, 1, 0],
        [100000],
        [100000, 1, 100000],
        [3, 3, 2, 2, 1, 1],
        [1, 3, 2, 3, 1],
        [2, 3, 1, 3, 2],
    ]
    print(" ".join(str(min_operations(nums))
                   for nums in cases))
    seed, big = random_nums(987654321, 5000, 51)
    big_check = (0 * 131 + min_operations(big)) % 1000000007
    print(f"big case: checksum {big_check}")
    seed = 3542
    check = 0
    for _case in range(1000):
        seed, draw = next_random(seed)
        n = 1 + draw % 30
        seed, nums = random_nums(seed, n, 7)
        check = (check * 131 + min_operations(nums)) % 1000000007
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
