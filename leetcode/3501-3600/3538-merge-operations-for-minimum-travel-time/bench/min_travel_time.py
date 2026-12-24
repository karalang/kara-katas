#!/usr/bin/env python3
# LeetCode #3538 bench -- Python: the
# star arm (iterative DP over kept
# signs, flat dp[a][sz][used] table)
# on 2000 pre-generated cases of
# n = 50, k = 10. Each case is drawn
# from the LCG (seed 3538): 49 gaps in
# 1..=2000, then 50 times in 1..=2
# (so sum(time) <= 100). All 2000
# cases are generated first, then
# solved; generation is inside the
# timed region. The checksum folds in
# every answer as
# check = (check * 131 + ans) % 1000000007.


def min_travel_time(l, n, k, position, time):
    inf = 1000000000000
    pref = [0] * (n + 1)
    for i in range(n):
        pref[i + 1] = pref[i] + time[i]
    w = k + 1
    dp = [inf] * (n * w * w)
    dp[0] = 0
    for a in range(n - 1):
        sz_max = a if a < k else k
        for sz in range(sz_max + 1):
            rate = pref[a + 1] - pref[a - sz]
            row = (a * w + sz) * w
            for used in range(sz, k + 1):
                cur = dp[row + used]
                if cur != inf:
                    b_max = a + 2 + (k - used)
                    if b_max > n:
                        b_max = n
                    for b in range(a + 1, b_max):
                        gap = b - a - 1
                        idx = ((b * w + gap) * w
                               + used + gap)
                        value = (cur + rate
                                 * (position[b]
                                    - position[a]))
                        if value < dp[idx]:
                            dp[idx] = value
    ans = inf
    for sz in range(k + 1):
        value = dp[((n - 1) * w + sz) * w + k]
        if value < ans:
            ans = value
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def make_case(seed, n, gap_mod, time_mod):
    position = [0]
    for _sign in range(1, n):
        seed, r = next_random(seed)
        position.append(position[-1] + 1 + r % gap_mod)
    time = []
    for _sign in range(n):
        seed, r = next_random(seed)
        time.append(1 + r % time_mod)
    return seed, (position, time)


def main():
    seed = 3538
    cases = []
    for _case in range(2000):
        seed, case = make_case(seed, 50, 2000, 2)
        cases.append(case)
    check = 0
    for position, time in cases:
        ans = min_travel_time(position[49], 50, 10,
                              position, time)
        check = (check * 131 + ans) % 1000000007
    print(f"2000 cases: checksum {check}")


if __name__ == "__main__":
    main()
