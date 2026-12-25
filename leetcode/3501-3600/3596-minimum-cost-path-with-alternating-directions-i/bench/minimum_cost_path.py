#!/usr/bin/env python3
# Bench for LeetCode #3596: the star arm on
# 2000000 cases generated in the loop. Each
# case draws m and n uniform in 1..1000000
# (the constraint ceiling) from the LCG
# seeded 3596 -- state = (state * 1103515245
# + 12345) % 2147483648, draw = state //
# 65536 -- and every 1000th case is then
# overwritten with a reachable size, cycling
# (1, 1), (2, 1), (1, 2) by c % 1000, so the
# reachable answers recur among the
# unreachable ceiling-sized ones. Generation
# is inside the timed region for every
# implementation; the arm itself is O(1), so
# the loop and the LCG dominate. The sink
# folds every answer as check = (check * 131
# + ans + 2) % 1000000007 and prints
# "2000000 cases: checksum N".


def min_cost(m, n):
    if m < 1 or n < 1:
        return -1
    s = m + n - 2
    if s == 0:
        return 1
    if s == 1:
        return 1 + m * n
    return -1


def main():
    state = 3596
    check = 0
    for c in range(2000000):
        state = (state * 1103515245 + 12345) \
            % 2147483648
        m = 1 + (state // 65536) % 1000000
        state = (state * 1103515245 + 12345) \
            % 2147483648
        n = 1 + (state // 65536) % 1000000
        if c % 1000 == 0:
            m = 1
            n = 1
        elif c % 1000 == 1:
            m = 2
            n = 1
        elif c % 1000 == 2:
            m = 1
            n = 2
        ans = min_cost(m, n)
        check = (check * 131 + ans + 2) \
            % 1000000007
    print(f"2000000 cases: checksum {check}")


if __name__ == "__main__":
    main()
