#!/usr/bin/env python3
# Bench for LeetCode #3640: the star arm
# on 20 queries, each at the constraint
# ceiling of n = 100000, generated in
# the loop from the LCG seeded 3640 --
# state = (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536 --
# continuing across queries. Each query
# draws a kind, then the first and
# middle segment lengths a and b, each
# uniform in 20000..39999 steps (the
# last segment takes the remaining 99999
# - a - b steps), then one step size
# uniform in 1..3 per step, walking up
# from -30000, then down, then up. Kind
# 0 is trionic as built; kind 1 flips
# the very last step down, trimming the
# best final segment by one step while
# the scan still walks the whole array
# either way. Values stay within about
# -90000..90000, inside the constraint
# range, and every query has a trionic
# subarray. Generation is inside the
# timed region for every implementation.
# The sink folds every answer as check =
# (check * 131 + answer +
# 400000000000000) % 1000000007 and
# prints "20 cases: checksum N".



NEG = -400000000000000


def max_sum_trionic(nums):
    if len(nums) < 4:
        return NEG
    ans = NEG
    up1 = down = up2 = 0
    has_up1 = has_down = has_up2 = False
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            new_up2 = NEG
            new_has_up2 = False
            if has_down:
                new_up2 = max(new_up2,
                              down + nums[i])
                new_has_up2 = True
            if has_up2:
                new_up2 = max(new_up2,
                              up2 + nums[i])
                new_has_up2 = True
            cand = nums[i - 1] + nums[i]
            if has_up1:
                cand = max(cand, up1 + nums[i])
            up1 = cand
            has_up1 = True
            has_down = False
            up2 = new_up2
            has_up2 = new_has_up2
            if has_up2:
                ans = max(ans, up2)
        elif nums[i] < nums[i - 1]:
            new_down = NEG
            new_has_down = False
            if has_up1:
                new_down = max(new_down,
                               up1 + nums[i])
                new_has_down = True
            if has_down:
                new_down = max(new_down,
                               down + nums[i])
                new_has_down = True
            down = new_down
            has_down = new_has_down
            has_up1 = False
            has_up2 = False
        else:
            has_up1 = False
            has_down = False
            has_up2 = False
    return ans

class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3640)
    check = 0
    for _q in range(20):
        kind = rng.next() % 2
        a = 20000 + rng.next() % 20000
        b = 20000 + rng.next() % 20000
        c = 99999 - a - b
        cur = -30000
        nums = [cur]
        for _i in range(a):
            cur += 1 + rng.next() % 3
            nums.append(cur)
        for _i in range(b):
            cur -= 1 + rng.next() % 3
            nums.append(cur)
        for i in range(c):
            step = 1 + rng.next() % 3
            if kind == 1 and i == c - 1:
                cur -= step
            else:
                cur += step
            nums.append(cur)
        check = (check * 131
                 + max_sum_trionic(nums)
                 + 400000000000000) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
