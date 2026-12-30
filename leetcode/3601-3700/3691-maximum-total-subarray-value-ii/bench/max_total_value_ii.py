#!/usr/bin/env python3
# Bench for LeetCode #3691: the star arm on
# 20 cases generated in the loop. The LCG
# seeded 3691 -- state = (state * 1103515245 +
# 12345) % 2147483648 -- continues across cases,
# and each case is 2500 elements, each element
# state % 1000000000 after one LCG step, so
# values span 0..999999999, with k = 8000
# subarrays asked for. Each case builds the
# sparse tables and merges the per-left-end
# value lists through a heap; the answer x
# folds into the sink as check = (check * 131 +
# x) % 1000000007. Generation is inside the
# timed region for every implementation. Prints
# "20 cases: checksum N".
#

import heapq


def max_total_value_ii(nums, k):
    n = len(nums)
    take = min(k, n * (n + 1) // 2)
    logs = [0] * (n + 1)
    for i in range(2, n + 1):
        logs[i] = logs[i // 2] + 1
    st_max = [nums[:]]
    st_min = [nums[:]]
    level = 1
    while (1 << level) <= n:
        step = 1 << (level - 1)
        prev_max = st_max[-1]
        prev_min = st_min[-1]
        count = n - (1 << level) + 1
        st_max.append([
            max(prev_max[i], prev_max[i + step])
            for i in range(count)])
        st_min.append([
            min(prev_min[i], prev_min[i + step])
            for i in range(count)])
        level += 1

    def range_value(l, r):
        j = logs[r - l + 1]
        span = 1 << j
        hi = max(st_max[j][l],
                 st_max[j][r - span + 1])
        lo = min(st_min[j][l],
                 st_min[j][r - span + 1])
        return hi - lo

    heap = [(-range_value(l, n - 1), l, n - 1)
            for l in range(n)]
    heapq.heapify(heap)
    ans = 0
    for _ in range(take):
        neg_value, l, r = heapq.heappop(heap)
        ans -= neg_value
        if r > l:
            heapq.heappush(
                heap,
                (-range_value(l, r - 1), l, r - 1))
    return ans


def main():
    state = 3691
    check = 0
    for _case in range(20):
        nums = []
        for _i in range(2500):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(state % 1000000000)
        ans = max_total_value_ii(nums, 8000)
        check = (check * 131 + ans) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
