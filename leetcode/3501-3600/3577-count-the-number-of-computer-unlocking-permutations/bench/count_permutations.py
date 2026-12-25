#!/usr/bin/env python3
# Bench for LeetCode #3577: the star arm
# on 50 cases of n = 100000, generated in
# the loop from the LCG (seed 3577,
# continuing across cases):
# complexity[0] = 1 and each tail value
# is 2 + draw % 1000000, so every case is
# unblocked and the scan plus the
# (n - 1)! factorial loop both run in
# full. Generation is inside the timed
# region for every implementation. The
# sink folds every answer as check =
# (check * 131 + got % 1000000007) %
# 1000000007 and prints "50 cases:
# checksum N".


def count_permutations(complexity):
    n = len(complexity)
    for i in range(1, n):
        if complexity[i] <= complexity[0]:
            return 0
    ans = 1
    for i in range(2, n):
        ans = ans * i % 1000000007
    return ans


def main():
    seed = 3577
    check = 0
    for _case in range(50):
        complexity = [1]
        for _i in range(1, 100000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            complexity.append(2 + (seed // 65536) % 1000000)
        got = count_permutations(complexity)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"50 cases: checksum {check}")


if __name__ == "__main__":
    main()
