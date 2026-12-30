#!/usr/bin/env python3
# Bench for LeetCode #3693: the star arm on
# 20 cases generated in the loop. The LCG
# seeded 3693 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536 --
# continues across cases, and each case is a
# staircase of 100000 steps, the constraint
# ceiling, each landing cost 1 + draw % 10000
# after one LCG step, so costs span the full
# 1..10000 range and the optimum mixes jump
# lengths to skip expensive steps. Each case
# runs the rolling three-value DP over the
# generated array; generation is inside the
# timed region for every implementation. The
# sink folds each answer as fold(check,
# answer), where fold(check, v) = (check *
# 131 + v) % 1000000007, and prints "20
# cases: checksum N".

INF = float("inf")


def climb_stairs_ii(n, costs):
    steps = min(n, len(costs))
    if steps <= 0:
        return 0
    prev1, prev2, prev3 = 0, INF, INF
    for j in range(1, steps + 1):
        cur = costs[j - 1] + min(
            prev1 + 1, prev2 + 4, prev3 + 9)
        prev1, prev2, prev3 = cur, prev1, prev2
    return prev1


def main():
    state = 3693
    check = 0
    for _case in range(20):
        costs = []
        for _i in range(100000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            costs.append(
                1 + (state // 65536) % 10000)
        ans = climb_stairs_ii(len(costs), costs)
        check = (check * 131 + ans) \
            % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
