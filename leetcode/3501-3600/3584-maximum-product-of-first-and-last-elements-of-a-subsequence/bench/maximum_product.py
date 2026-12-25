#!/usr/bin/env python3
# Bench for LeetCode #3584: the star arm on 20
# cases of n = 100000 (the constraint ceiling),
# generated in the loop from the LCG (seed
# 3584, continuing across cases): each value is
# draw % 2001 - 1000, so values lie in
# -1000..1000 with both signs dense, and m
# spreads deterministically over the cases as
# 2 + (case * 4999) % 99999, so the eligible-
# prefix boundary lands at a different depth
# each case. Generation is inside the timed
# region for every implementation. Answers can
# be negative, so the sink folds every answer
# as check = (check * 131 + ((got % 1000000007)
# + 1000000007) % 1000000007) % 1000000007 and
# prints "20 cases: checksum N".


def maximum_product(nums, m):
    if m == 1:
        return max(x * x for x in nums)
    pre_min = pre_max = nums[0]
    ans = None
    for j in range(m - 1, len(nums)):
        if j > m - 1:
            x = nums[j - m + 1]
            pre_min = min(pre_min, x)
            pre_max = max(pre_max, x)
        cand = (pre_max if nums[j] >= 0
                else pre_min) * nums[j]
        ans = cand if ans is None else max(ans, cand)
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3584)
    check = 0
    for c in range(20):
        m = 2 + (c * 4999) % 99999
        nums = [rng.next() % 2001 - 1000
                for _ in range(100000)]
        got = maximum_product(nums, m)
        check = (check * 131
                 + ((got % 1000000007) + 1000000007)
                 % 1000000007) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
