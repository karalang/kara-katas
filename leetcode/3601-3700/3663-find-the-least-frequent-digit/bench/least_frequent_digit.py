#!/usr/bin/env python3
# Bench for LeetCode #3663: the star arm
# on 300000 cases generated in the loop.
# The LCG seeded 3663 -- state = (state
# * 1103515245 + 12345) % 2147483648 --
# continues across cases, and each case
# takes n = 1 + state % 2147483647, so
# nearly every case is a full ten digits
# spread over the whole constraint range
# and every digit is peeled and counted
# before the ten slots are scanned; no
# case exits early. The work is the per-
# digit peel, the fixed ten-slot
# frequency count and the answer scan,
# on top of the same generation step
# every implementation runs. Generation
# is inside the timed region for every
# implementation. The sink folds every
# answer digit as check = (check * 131 +
# answer) % 1000000007 and prints
# "300000 cases: checksum N".


def least_frequent_digit(n):
    if n == 0:
        return 0
    counts = [0] * 10
    x = -n if n < 0 else n
    while x > 0:
        counts[x % 10] += 1
        x //= 10
    best = 0
    best_count = 11
    for d in range(10):
        if 0 < counts[d] < best_count:
            best = d
            best_count = counts[d]
    return best


def main():
    state = 3663
    check = 0
    for _case in range(300000):
        state = (state * 1103515245
                 + 12345) % 2147483648
        n = 1 + state % 2147483647
        ans = least_frequent_digit(n)
        check = (check * 131 + ans) \
            % 1000000007
    print(f"300000 cases: checksum {check}")


if __name__ == "__main__":
    main()
