#!/usr/bin/env python3
# Bench for LeetCode #3583: the star arm on 20
# cases of n = 100000 (the constraint ceiling),
# generated in the loop from the LCG (seed 3583,
# continuing across cases): each value is draw %
# 16, so values lie in 0..15 and doubled outer
# values occur constantly. Generation is inside
# the timed region for every implementation. The
# sink folds every answer as check = (check *
# 131 + got % 1000000007) % 1000000007 and
# prints "20 cases: checksum N".


def special_triplets(nums):
    mx = max(nums) if nums else 0
    left = [0] * (mx + 1)
    right = [0] * (mx + 1)
    for x in nums:
        right[x] += 1
    ans = 0
    for x in nums:
        right[x] -= 1
        if 2 * x <= mx:
            ans = (ans + left[2 * x] * right[2 * x]) % 1000000007
        left[x] += 1
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3583)
    check = 0
    for _ in range(20):
        nums = [rng.next() % 16 for _ in range(100000)]
        got = special_triplets(nums)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
