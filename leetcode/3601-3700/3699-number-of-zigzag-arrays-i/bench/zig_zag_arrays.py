#!/usr/bin/env python3
# Bench for LeetCode #3699: the star arm on
# 20 cases generated in the loop. The LCG
# seeded 3699 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536 --
# continues across cases, and each case draws
# a length n uniform in 250..500, a width m
# uniform in 250..500 and l uniform in
# 1..1500 (so r = l + m - 1 stays within the
# 2000 ceiling), about 2.47 million DP cells
# in all. Each case runs the symmetry-folded
# suffix DP: one up array, a reverse suffix
# pass and a forward copy per round, the
# answer twice the final sum modulo 10^9 + 7;
# generation is inside the timed region for
# every implementation. The sink folds each
# answer with fold(check, ans), where
# fold(check, v) = (check * 131 + v) %
# 1000000007, and prints "20 cases: checksum
# N".


def zig_zag_arrays(n, l, r):
    m = r - l + 1
    if n <= 0 or m <= 0:
        return 0
    if n == 1:
        return m % 1000000007
    up = [1] * m
    suf = [0] * (m + 1)
    for _round in range(1, n):
        run = 0
        for i in range(m - 1, -1, -1):
            run = (run + up[i]) % 1000000007
            suf[i] = run
        for j in range(m):
            up[j] = suf[m - j]
    total = 0
    for i in range(m):
        total = (total + up[i]) % 1000000007
    return (2 * total) % 1000000007


def main():
    state = 3699
    check = 0
    for _case in range(20):
        state = (state * 1103515245
                 + 12345) % 2147483648
        n = 250 + (state // 65536) % 251
        state = (state * 1103515245
                 + 12345) % 2147483648
        m = 250 + (state // 65536) % 251
        state = (state * 1103515245
                 + 12345) % 2147483648
        l = 1 + (state // 65536) % 1500
        ans = zig_zag_arrays(n, l, l + m - 1)
        check = (check * 131 + ans) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
