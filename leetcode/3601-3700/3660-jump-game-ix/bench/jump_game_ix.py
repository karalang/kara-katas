#!/usr/bin/env python3
# Bench for LeetCode #3660: the star
# arm on 120 cases generated in the
# loop. Each case has n = 25000 values
# drawn from the LCG seeded 3660 --
# state = (state * 1103515245 + 12345)
# % 2147483648, draw = state / 65536 --
# continuing across cases. The first
# draw of a case picks the shape by
# its parity, 60 cases each: even,
# values uniform in 1..1000, where a
# deep dip bridges nearly everything
# to near the maximum; odd, values
# 1 + i + draw % 7, ascending with
# local dips, where most indices
# answer near their own value and the
# prefix maximum rarely exceeds the
# suffix minimum by much. Either way
# the whole array is scanned twice --
# prefix maxima left to right, then
# the answer right to left against the
# suffix minimum -- and every answer
# element is folded into the sink, so
# no case exits early. Generation is
# inside the timed region for every
# implementation. The sink folds each
# answer element in order as check =
# (check * 131 + ans[i]) % 1000000007
# and prints "120 cases: checksum N".



def jump_game_ix(nums):
    n = len(nums)
    if n == 0:
        return []
    pre = []
    best = nums[0]
    for x in nums:
        if x > best:
            best = x
        pre.append(best)
    ans = [0] * n
    ans[n - 1] = pre[n - 1]
    suf = nums[n - 1]
    for i in range(n - 2, -1, -1):
        ans[i] = ans[i + 1] if pre[i] > suf \
            else pre[i]
        if nums[i] < suf:
            suf = nums[i]
    return ans


def main():
    state = 3660
    check = 0
    for _case in range(120):
        state = (state * 1103515245
                 + 12345) % 2147483648
        ascending = (state // 65536) % 2 == 1
        nums = []
        for i in range(25000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            draw = state // 65536
            if ascending:
                nums.append(1 + i + draw % 7)
            else:
                nums.append(1 + draw % 1000)
        for v in jump_game_ix(nums):
            check = (check * 131 + v) \
                % 1000000007
    print(f"120 cases: checksum {check}")


if __name__ == "__main__":
    main()
