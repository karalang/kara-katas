#!/usr/bin/env python3
# Bench for LeetCode #3603: the star arm
# on 40 cases generated in the loop. Each
# case is a 316x316 grid (99856 cells,
# inside the m * n <= 10^5 constraint)
# whose wait costs are drawn row-major
# from the LCG seeded 3603 -- state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state // 65536, wait
# = draw % 100000 -- continuing across
# cases. Generation is inside the timed
# region for every implementation. The
# sink folds every answer as check =
# (check * 131 + ans + 2) % 1000000007
# and prints "40 cases: checksum N".


def min_cost(m, n, wait):
    if m < 1 or n < 1 or len(wait) != m:
        return -1
    for i in range(m):
        if len(wait[i]) != n:
            return -1
    inf = 1000000000000
    dp = [inf] * n
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0:
                dp[j] = 1
                continue
            best = inf
            if i > 0:
                w = 0 if i == 1 and j == 0 \
                    else wait[i - 1][j]
                best = min(best, dp[j] + w)
            if j > 0:
                w = 0 if i == 0 and j == 1 \
                    else wait[i][j - 1]
                best = min(best, dp[j - 1] + w)
            dp[j] = best + (i + 1) * (j + 1)
    return dp[n - 1]


def main():
    state = 3603
    check = 0
    for _case in range(40):
        wait = []
        for _i in range(316):
            row = []
            for _j in range(316):
                state = (state * 1103515245
                         + 12345) % 2147483648
                row.append((state // 65536)
                           % 100000)
            wait.append(row)
        ans = min_cost(316, 316, wait)
        check = (check * 131 + ans + 2) \
            % 1000000007
    print(f"40 cases: checksum {check}")


if __name__ == "__main__":
    main()
