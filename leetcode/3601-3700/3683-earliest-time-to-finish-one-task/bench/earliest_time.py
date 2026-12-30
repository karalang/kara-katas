#!/usr/bin/env python3
# Bench for LeetCode #3683: the star arm on
# 20000 cases generated in the loop. Each case
# is 100 tasks -- the length ceiling -- with
# start and duration each in 1..100, the full
# value range, drawn two per task from the LCG
# seeded 3683, state = (state * 1103515245 +
# 12345) % 2147483648, value = 1 + (state /
# 65536) % 100. Each case runs the full star
# arm: map every task to its finish s + t and
# take the minimum. Generation is inside the
# timed region for every implementation. The
# sink folds every answer as check = (check *
# 131 + ans) % 1000000007 and prints "20000
# cases: checksum N".
#



MOD = 1000000007


def earliest_time(tasks):
    return min(s + t for s, t in tasks)


def main():
    state = 3683
    check = 0
    for _case in range(20000):
        tasks = []
        for _i in range(100):
            state = (state * 1103515245
                     + 12345) % 2147483648
            s = 1 + (state // 65536) % 100
            state = (state * 1103515245
                     + 12345) % 2147483648
            t = 1 + (state // 65536) % 100
            tasks.append([s, t])
        ans = earliest_time(tasks)
        check = (check * 131 + ans) % MOD
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
