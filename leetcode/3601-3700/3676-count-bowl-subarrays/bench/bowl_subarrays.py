#!/usr/bin/env python3
# Bench for LeetCode #3676: the star arm on 100
# cases generated in the loop. Each case is
# 100000 elements -- the length ceiling -- a
# distinct permutation built from the LCG seeded
# 3676, state = (state * 1103515245 + 12345) %
# 2147483648, one step per case giving an offset
# state % 100000, element i equal to (((i * 7919
# + offset) % 100000) + 1) * 10000: 7919 is
# coprime to 100000, so the residues are a
# permutation of 0..99999 and the values span
# 10000..1000000000, touching the value ceiling.
# Each case runs the full star arm, the
# decreasing-stack pass. Generation is inside
# the timed region for every implementation. The
# sink folds every answer as check = (check *
# 131 + ans) % 1000000007 and prints "100 cases:
# checksum N".
#


MOD = 1000000007


def bowl_subarrays(nums):
    stack = []
    ans = 0
    for x in nums:
        while stack and stack[-1] < x:
            stack.pop()
            if stack:
                ans += 1
        stack.append(x)
    return ans


def main():
    state = 3676
    check = 0
    for _case in range(100):
        state = (state * 1103515245
                 + 12345) % 2147483648
        offset = state % 100000
        nums = [(((i * 7919 + offset) % 100000)
                 + 1) * 10000
                for i in range(100000)]
        ans = bowl_subarrays(nums)
        check = (check * 131 + ans) % MOD
    print(f"100 cases: checksum {check}")


if __name__ == "__main__":
    main()
