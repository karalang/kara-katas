#!/usr/bin/env python3
# LeetCode #3538: Merge Operations
# for Minimum Travel Time -- Python
# mirror of the star arm: an iterative
# DP over kept signs. Exactly k
# interior signs are removed, the
# first and last signs stay, and the
# rate on the segment starting at a
# kept sign a is the sum of the times
# of the removed signs just before a
# plus time[a] (just time[0] for
# a = 0; time[n - 1] is never used).
# dp[a][sz][used], stored flat, is the
# cheapest cost of reaching sign a
# when sz removed signs sit just
# before a -- fixing a's rate through
# the time prefix sums -- and used
# merges have been spent; from a the
# next kept sign b is at most
# k - used + 1 places ahead and pays
# rate(a) * (position[b] - position[a]).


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


def make_case(seed, n, k, gap_mod, time_mod):
    position = [0]
    for _sign in range(1, n):
        seed, r = next_random(seed)
        position.append(position[-1] + 1 + r % gap_mod)
    time = []
    for _sign in range(n):
        seed, r = next_random(seed)
        time.append(1 + r % time_mod)
    return seed, [[position[n - 1], n, k], position, time]


def random_case(seed):
    seed, r = next_random(seed)
    n = 2 + r % 11
    k_max = n - 2
    if k_max > 10:
        k_max = 10
    seed, r = next_random(seed)
    k = r % (k_max + 1)
    return make_case(seed, n, k, 20, 7)


def big_case():
    _seed, case = make_case(1234567, 50, 10, 2000, 2)
    return case


def solve_case(case):
    return min_travel_time(case[0][0], case[0][1],
                           case[0][2], case[1], case[2])


def main():
    cases = [
        [[10, 4, 1], [0, 3, 8, 10], [5, 8, 3, 6]],
        [[5, 5, 1], [0, 1, 2, 3, 5], [8, 3, 9, 3, 3]],
        [[10, 4, 0], [0, 3, 8, 10], [5, 8, 3, 6]],
        [[10, 4, 2], [0, 3, 8, 10], [5, 8, 3, 6]],
        [[7, 2, 0], [0, 7], [4, 9]],
        [[10, 3, 1], [0, 4, 10], [2, 3, 95]],
        [[5, 5, 0], [0, 1, 2, 3, 5], [8, 3, 9, 3, 3]],
        [[5, 5, 3], [0, 1, 2, 3, 5], [8, 3, 9, 3, 3]],
        [[6, 4, 1], [0, 2, 3, 6], [1, 1, 1, 1]],
        [[100000, 3, 1], [0, 99999, 100000],
         [1, 1, 98]],
        [[9, 5, 2], [0, 1, 4, 6, 9],
         [10, 20, 30, 5, 35]],
        [[12, 6, 2], [0, 1, 2, 9, 10, 12],
         [3, 1, 1, 1, 1, 93]],
        [[1, 2, 0], [0, 1], [99, 1]],
    ]
    shown = [str(solve_case(case)) for case in cases]
    print(" ".join(shown))
    print(f"big case: answer {solve_case(big_case())}")
    # 1000 random cases from the LCG (seed
    # 3538), generated as in random_case,
    # each answer folded in as
    # check = (check * 131 + ans) % 1000000007.
    seed = 3538
    check = 0
    for _case in range(1000):
        seed, case = random_case(seed)
        check = ((check * 131 + solve_case(case))
                 % 1000000007)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
