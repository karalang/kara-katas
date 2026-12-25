#!/usr/bin/env python3
# LeetCode #3555 bench -- Python: the
# star arm (prefix-max and
# suffix-min boundary scans per
# window, answer the first-to-last
# unsettled span or 0) on 30 arrays
# of n = 1000 with k = 500, generated
# in the loop from the LCG (seed
# 3555), values in 1..1000000.
# Generation is inside the timed
# region. The checksum folds in
# every window answer as check =
# (check * 131 + got + 1) %
# 1000000007.


def min_subarray_sort(nums, k):
    answer = []
    if k < 1 or k > len(nums):
        return answer
    for s in range(len(nums) - k + 1):
        window = nums[s:s + k]
        prefix_max = [0] * k
        suffix_min = [0] * k
        for i in range(k):
            if i == 0:
                prefix_max[i] = window[i]
            else:
                prefix_max[i] = max(
                    prefix_max[i - 1],
                    window[i])
        for i in range(k - 1, -1, -1):
            if i == k - 1:
                suffix_min[i] = window[i]
            else:
                suffix_min[i] = min(
                    suffix_min[i + 1],
                    window[i])
        first = -1
        last = -1
        for i in range(k):
            unsettled = (
                (i > 0
                 and prefix_max[i - 1]
                 > window[i])
                or (i + 1 < k
                    and suffix_min[i + 1]
                    < window[i]))
            if unsettled:
                if first < 0:
                    first = i
                last = i
        if first < 0:
            answer.append(0)
        else:
            answer.append(last - first + 1)
    return answer


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    n = 1000
    k = 500
    seed = 3555
    check = 0
    for _case in range(30):
        nums = []
        for _i in range(n):
            seed, draw = next_random(seed)
            nums.append(1 + draw % 1000000)
        answer = min_subarray_sort(nums, k)
        for got in answer:
            check = (check * 131 + got + 1) % 1000000007
    print(f"30 cases: checksum {check}")


if __name__ == "__main__":
    main()
