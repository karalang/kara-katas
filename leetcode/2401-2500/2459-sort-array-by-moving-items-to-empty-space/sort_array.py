#!/usr/bin/env python3
# LeetCode #2459: Sort Array by Moving Items to Empty
# Space -- Python mirror of the star arm: cycle
# decomposition against both sorted targets, `[0, 1, ...]`
# and `[1, 2, ..., 0]`. A cycle of length m > 1 containing
# the empty space's target position costs m - 1 moves; any
# other cycle costs m + 1. The answer is the cheaper target.


def target_cost(nums, shift, blank_target):
    n = len(nums)
    visited = [False] * n
    total = 0
    for i in range(n):
        if visited[i] or (nums[i] + shift) % n == i:
            visited[i] = True
            continue
        length = 0
        contains_blank = False
        j = i
        while not visited[j]:
            visited[j] = True
            length += 1
            if j == blank_target:
                contains_blank = True
            j = (nums[j] + shift) % n
        total += length - 1 if contains_blank else length + 1
    return total


def sort_array(nums):
    n = len(nums)
    if n <= 1:
        return 0
    return min(target_cost(nums, 0, 0), target_cost(nums, n - 1, n - 1))


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 6
    nums = list(range(n))
    i = n - 1
    while i > 0:
        seed, r = next_random(seed)
        j = r % (i + 1)
        nums[i], nums[j] = nums[j], nums[i]
        i -= 1
    return seed, nums


def factorial(n):
    f = 1
    for i in range(2, n + 1):
        f *= i
    return f


def main():
    shown = [
        sort_array([4,2,0,3,1]),
        sort_array([1,2,3,4,0]),
        sort_array([0,1,2,3]),
        sort_array([0]),
        sort_array([]),
        sort_array([1,0]),
        sort_array([0,2,1]),
        sort_array([2,0,1]),
        sort_array([2,1,0]),
        sort_array([0,2,3,1]),
        sort_array([0,3,2,1]),
        sort_array([3,2,1,0]),
        sort_array([2,3,0,1]),
        sort_array([1,0,3,2]),
        sort_array([5,4,3,2,1,0]),
        sort_array([2,0,3,1,4]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every permutation of 0..n-1 for n in
    # 0..6, decoded from its Lehmer code -- 874 permutations
    check = 0
    total = 0
    for n in range(0, 7):
        for code in range(factorial(n)):
            available = list(range(n))
            nums = []
            rest = code
            for i in range(n):
                f = factorial(n - 1 - i)
                idx = rest // f
                rest = rest % f
                nums.append(available.pop(idx))
            got = sort_array(nums)
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 874 permutations, {total} moves in all, checksum {check}")
    seed = 2459
    check = 0
    total = 0
    for _ in range(2000):
        seed, nums = random_case(seed)
        got = sort_array(nums)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} moves in all, checksum {check}")


if __name__ == "__main__":
    main()
