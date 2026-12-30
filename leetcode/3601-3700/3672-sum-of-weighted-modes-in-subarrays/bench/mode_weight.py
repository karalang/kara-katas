#!/usr/bin/env python3
# Bench for LeetCode #3672: the star arm on
# 3 cases generated in the loop. Each case is
# 100000 elements -- the length ceiling -- drawn
# from the LCG seeded 3672, state = (state *
# 1103515245 + 12345) % 2147483648, each element
# state % 100000 + 1 after one LCG step, so
# values span the whole 1..100000 range,
# continuing across cases, with k = 5000. Each
# case runs the full star arm: a count array
# indexed by value and a lazy-deletion heap of
# (-frequency, value) pairs. Generation is
# inside the timed region for every
# implementation. The sink folds every answer as
# check = (check * 131 + ans) % 1000000007 and
# prints "3 cases: checksum N".
#


from heapq import heappop, heappush


MOD = 1000000007


def mode_weight(nums, k):
    if k <= 0 or k > len(nums):
        return 0
    cnt = [0] * (max(nums) + 1)
    heap = []
    ans = 0
    for i, x in enumerate(nums):
        cnt[x] += 1
        heappush(heap, (-cnt[x], x))
        if i >= k:
            y = nums[i - k]
            cnt[y] -= 1
            heappush(heap, (-cnt[y], y))
        if i >= k - 1:
            while -heap[0][0] != cnt[heap[0][1]]:
                heappop(heap)
            ans += -heap[0][0] * heap[0][1]
    return ans


def main():
    state = 3672
    check = 0
    for _case in range(3):
        nums = []
        for _i in range(100000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(state % 100000 + 1)
        ans = mode_weight(nums, 5000)
        check = (check * 131 + ans) % MOD
    print(f"3 cases: checksum {check}")


if __name__ == "__main__":
    main()
