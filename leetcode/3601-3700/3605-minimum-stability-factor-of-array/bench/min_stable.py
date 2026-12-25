#!/usr/bin/env python3
# Bench for LeetCode #3605: the
# star arm on 8 cases generated in
# the loop. Each case has n =
# 20000 values drawn from the LCG
# seeded 3605 -- state = (state *
# 1103515245 + 12345) %
# 2147483648, draw = state // 65536
# -- continuing across cases.
# First max_c is drawn uniform in
# 0..2000. Then each value is
# 1 + (draw * 32768 + draw) %
# 1000000000, two draws per
# element, so values lie in
# 1..1000000000. Generation is
# inside the timed region for
# every implementation. The sink
# folds every answer as check =
# (check * 131 + ans) % 1000000007
# and prints "8 cases: checksum
# N".

from math import gcd


def min_stable(nums, max_c):
    n = len(nums)
    if n == 0:
        return 0
    budget = max(max_c, 0)
    logs = [0] * (n + 1)
    for i in range(2, n + 1):
        logs[i] = logs[i // 2] + 1
    st = [list(nums)]
    j = 1
    while (1 << j) <= n:
        span = 1 << j
        half = span // 2
        prev = st[-1]
        st.append([gcd(prev[i],
                       prev[i + half])
                   for i in range(n - span + 1)])
        j += 1

    def feasible(k):
        if k >= n:
            return True
        length = k + 1
        j = logs[length]
        span = 1 << j
        used = 0
        last = -1
        for l in range(n - k):
            if last >= l:
                continue
            g = gcd(st[j][l],
                    st[j][l + length - span])
            if g >= 2:
                used += 1
                if used > budget:
                    return False
                last = l + k
        return True

    lo, hi, ans = 0, n, n
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if feasible(mid):
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ans


def main():
    state = 3605
    check = 0
    for _case in range(8):
        state = (state * 1103515245 + 12345) \
            % 2147483648
        max_c = (state // 65536) % 2001
        nums = []
        for _i in range(20000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            hi = state // 65536
            state = (state * 1103515245
                     + 12345) % 2147483648
            lo = state // 65536
            nums.append(1
                        + (hi * 32768 + lo)
                        % 1000000000)
        ans = min_stable(nums, max_c)
        check = (check * 131 + ans) \
            % 1000000007
    print(f"8 cases: checksum {check}")


if __name__ == "__main__":
    main()
