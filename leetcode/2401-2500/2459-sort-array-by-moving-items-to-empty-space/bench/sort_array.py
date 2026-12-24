#!/usr/bin/env python3
# LeetCode #2459 bench -- Python: the star arm (cycle
# decomposition against both sorted targets) on 2000
# random cases from the LCG: permutations of 0..n-1 with
# n in 1..1000, Fisher-Yates from the back.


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


def main():
    seed = 2459
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 1000
        nums = list(range(n))
        i = n - 1
        while i > 0:
            seed, r = next_random(seed)
            j = r % (i + 1)
            nums[i], nums[j] = nums[j], nums[i]
            i -= 1
        got = sort_array(nums)
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
