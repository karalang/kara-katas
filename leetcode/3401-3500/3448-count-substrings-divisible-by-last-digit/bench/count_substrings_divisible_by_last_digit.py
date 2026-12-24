#!/usr/bin/env python3
# LeetCode #3448 bench -- Python: the star arm
# (divisibility-rule casework on the last digit,
# prefix digit-sum frequencies for 3/6/9, suffix
# rules for 4/8, a 7-state residue DP for 7) on 40
# random cases from the LCG: digit strings of
# 40000..60000 digits, each digit 0..9. The
# checksum folds in each case's answer. Generation
# is inside the timed region.


def count_substrings(digits):
    ans = 0
    freq3 = [0] * 3
    freq3[0] = 1
    freq9 = [0] * 9
    freq9[0] = 1
    digit_sum = 0
    dp7 = [0] * 7
    prev = 0
    prev2 = 0
    for i, d in enumerate(digits):
        digit_sum += d
        next7 = [0] * 7
        for r in range(7):
            next7[(r * 10 + d) % 7] += dp7[r]
        next7[d % 7] += 1
        dp7 = next7
        if d in (1, 2, 5):
            ans += i + 1
        elif d in (3, 6):
            ans += freq3[digit_sum % 3]
        elif d == 9:
            ans += freq9[digit_sum % 9]
        elif d == 4:
            ans += 1
            if i >= 1 and (prev * 10 + d) % 4 == 0:
                ans += i
        elif d == 8:
            ans += 1
            if i >= 1 and (prev * 10 + d) % 8 == 0:
                ans += 1
            if i >= 2 and (prev2 * 100 + prev * 10 + d) % 8 == 0:
                ans += i - 1
        elif d == 7:
            ans += dp7[0]
        freq3[digit_sum % 3] += 1
        freq9[digit_sum % 9] += 1
        prev2 = prev
        prev = d
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3448
    check = 0
    for _case in range(40):
        seed, r = next_random(seed)
        n = 40000 + r % 20001
        digits = []
        for _i in range(n):
            seed, r = next_random(seed)
            digits.append(r % 10)
        check = (check * 131 + count_substrings(digits)) % 1000000007
    print(f"40 queries: checksum {check}")


if __name__ == "__main__":
    main()
