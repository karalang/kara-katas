#!/usr/bin/env python3
# Bench for LeetCode #3681: the star arm on
# 20 cases generated in the loop. Each case
# is 100000 elements -- the length ceiling
# -- drawn by the LCG seeded 3681, state =
# (state * 1103515245 + 12345) % 2147483648,
# continuing across cases, one step per
# element giving value ((state // 65536) *
# 1103515245) % 1000000001, so values span
# the full range up to the 10^9 ceiling.
# Each case runs the full star arm, the
# leading-bit basis insertion and the
# descending greedy pass; with 100000
# full-range values the basis saturates at
# full rank and every case answers
# 1073741823 = 2^30 - 1, so the timed work
# is the insertion throughput at the
# ceiling. Generation is inside the timed
# region for every implementation. The sink
# folds every answer as check = (check *
# 131 + ans) % 1000000007 and prints "20
# cases: checksum N".


MOD = 1000000007


def max_xor_subsequences(nums):
    basis = [0] * 31
    for v in nums:
        x = v
        while x > 0:
            b = x.bit_length() - 1
            if basis[b] == 0:
                basis[b] = x
                break
            x ^= basis[b]
    ans = 0
    for b in range(30, -1, -1):
        ans = max(ans, ans ^ basis[b])
    return ans


def main():
    state = 3681
    check = 0
    for _case in range(20):
        nums = []
        for _i in range(100000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(((state // 65536)
                         * 1103515245)
                        % 1000000001)
        ans = max_xor_subsequences(nums)
        check = (check * 131 + ans) % MOD
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
