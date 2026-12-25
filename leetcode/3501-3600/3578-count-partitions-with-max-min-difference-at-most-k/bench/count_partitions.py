#!/usr/bin/env python3
# Bench for LeetCode #3578: the star arm on 40
# cases of n = 50000 with k = 50, generated in
# the loop from the LCG (seed 3578, continuing
# across cases): each value is 1 + draw % 100,
# so values lie in 1..100 and the sliding
# window stays wide against k = 50. Generation
# is inside the timed region for every
# implementation. The sink folds every answer
# as check = (check * 131 + got % 1000000007)
# % 1000000007 and prints "40 cases: checksum
# N".


from collections import deque


def count_partitions(nums, k):
    n = len(nums)
    pref = [1]
    minq = deque()
    maxq = deque()
    left = 0
    dp = 0
    for i in range(n):
        while minq and nums[minq[-1]] >= nums[i]:
            minq.pop()
        minq.append(i)
        while maxq and nums[maxq[-1]] <= nums[i]:
            maxq.pop()
        maxq.append(i)
        while nums[maxq[0]] - nums[minq[0]] > k:
            if minq[0] == left:
                minq.popleft()
            if maxq[0] == left:
                maxq.popleft()
            left += 1
        dp = pref[i]
        if left > 0:
            dp -= pref[left - 1]
        dp %= 1000000007
        pref.append((pref[i] + dp) % 1000000007)
    return dp


def main():
    seed = 3578
    check = 0
    for _case in range(40):
        nums = []
        for _i in range(50000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            nums.append(1 + (seed // 65536) % 100)
        got = count_partitions(nums, 50)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"40 cases: checksum {check}")


if __name__ == "__main__":
    main()
