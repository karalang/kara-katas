#!/usr/bin/env python3
# Bench for LeetCode #3677: the star arm on
# 200000 cases generated in the loop. Each
# case takes two steps of the LCG seeded 3677,
# state = (state * 1103515245 + 12345) %
# 2147483648, giving a and b, and combines
# them as n = (a % 1000000) * 1000000000 +
# (b % 1000000000), so n ranges over
# 0..10^15, touching the constraint ceiling's
# scale. Each case runs the full star arm, the
# prefix-mirror closed form. Generation is
# inside the timed region for every
# implementation. The sink folds every answer
# as check = (check * 131 + ans) % 1000000007
# and prints "200000 cases: checksum N".
#


MOD = 1000000007


def count_binary_palindromes(n):
    if n == 0:
        return 1
    length = n.bit_length()
    half = (length + 1) // 2
    shift = length - half
    prefix = n >> shift
    m = length - 1
    if m == 0:
        shorter = 0
    elif m % 2 == 0:
        shorter = (1 << (m // 2 + 1)) - 2
    else:
        shorter = 3 * (1 << (m // 2)) - 2
    x = prefix if length % 2 == 0 else prefix // 2
    rev = 0
    for i in range(shift):
        rev = rev * 2 + ((x >> i) & 1)
    pal = (prefix << shift) | rev
    ans = 1 + shorter + (prefix - (1 << (half - 1)))
    if pal <= n:
        ans += 1
    return ans


def main():
    state = 3677
    check = 0
    for _case in range(200000):
        state = (state * 1103515245
                 + 12345) % 2147483648
        a = state
        state = (state * 1103515245
                 + 12345) % 2147483648
        b = state
        n = ((a % 1000000) * 1000000000
             + (b % 1000000000))
        ans = count_binary_palindromes(n)
        check = (check * 131 + ans) % MOD
    print(f"200000 cases: checksum {check}")


if __name__ == "__main__":
    main()
