#!/usr/bin/env python3
# LeetCode #3448: Count Substrings Divisible By
# Last Digit -- Python mirror of the star arm: one
# pass, casework on the last digit using the
# classical divisibility rules. Substrings ending
# in 1, 2 or 5 always qualify. Ending in 3 or 6
# needs the digit sum divisible by 3 (ending in 6
# is already even), ending in 9 needs it divisible
# by 9, so prefix digit-sum residue frequencies
# count those in O(1). Ending in 4 is decided by
# the last two digits and ending in 8 by the last
# three, so once the relevant suffix is divisible
# every longer substring ending here qualifies at
# once. Only 7 has no such rule: a 7-state DP
# tracks substrings ending at the previous index
# by residue mod 7. O(n) time, O(1) space.


def count_substrings_divisible_by_last_digit(s):
    ans = 0
    # freq3[r] / freq9[r]: prefix digit sums so far
    # (the empty prefix included) that are r mod 3
    # / mod 9.
    freq3 = [0] * 3
    freq3[0] = 1
    freq9 = [0] * 9
    freq9[0] = 1
    digit_sum = 0
    # dp7[r]: substrings ending at the previous
    # index whose value is r mod 7.
    dp7 = [0] * 7
    prev = 0
    prev2 = 0
    for i, ch in enumerate(s):
        d = ord(ch) - 48
        digit_sum += d
        next7 = [0] * 7
        for r in range(7):
            next7[(r * 10 + d) % 7] += dp7[r]
        next7[d % 7] += 1
        dp7 = next7
        if d in (1, 2, 5):
            # every substring ending here qualifies
            ans += i + 1
        elif d in (3, 6):
            # ending in 6 is already even; both need
            # the digit sum divisible by 3
            ans += freq3[digit_sum % 3]
        elif d == 9:
            ans += freq9[digit_sum % 9]
        elif d == 4:
            ans += 1
            if i >= 1 and (prev * 10 + d) % 4 == 0:
                # every longer substring is decided
                # by its last two digits
                ans += i
        elif d == 8:
            ans += 1
            if i >= 1 and (prev * 10 + d) % 8 == 0:
                ans += 1
            if i >= 2 and (prev2 * 100 + prev * 10 + d) % 8 == 0:
                # every substring of length >= 3 is
                # decided by its last three digits
                ans += i - 1
        elif d == 7:
            ans += dp7[0]
        freq3[digit_sum % 3] += 1
        freq9[digit_sum % 9] += 1
        prev2 = prev
        prev = d
    return ans


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    f = count_substrings_divisible_by_last_digit
    shown = [
        f("12936"),
        f("5701283"),
        f("1010101010"),
        f("0"),
        f("1"),
        f("10"),
        f("14"),
        f("128"),
        f("36"),
        f("999"),
        f("2222"),
        f("70"),
        f("77"),
        f("1001"),
        f("123456789"),
        f(""),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: 3000 digits, digit i is
    # (i * 7 + 3) % 10.
    big = "".join(str((i * 7 + 3) % 10) for i in range(3000))
    print(f"big case: {len(big)} digits, answer {f(big)}")
    # 2000 random cases: 1..16 digits, each 0..9.
    seed = 3448
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 16
        chars = []
        for _i in range(n):
            seed, r = next_random(seed)
            chars.append(str(r % 10))
        check = fold_check(check, f("".join(chars)))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
