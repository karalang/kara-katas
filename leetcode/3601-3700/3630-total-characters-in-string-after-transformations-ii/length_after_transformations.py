#!/usr/bin/env python3
# LeetCode #3630: Total Characters
# in String After Transformations II
# -- the star arm mirrored in
# Python. One transformation
# replaces every character c with
# the next nums[c - 'a'] consecutive
# letters, wrapping from 'z' to
# 'a'; return the length after
# exactly t transformations modulo
# 1000000007, with t up to 10^9.
#
# Only letter counts matter: the
# count vector evolves by cnt' =
# cnt * M, where M[c][d] = 1 when d
# is one of the next nums[c] letters
# after c. M^t is computed by
# binary exponentiation, squaring
# the base matrix while multiplying
# it into the result whenever a bit
# of t is set; the multiplication
# runs in i, j, k order, skips zero
# entries of the left factor, and
# reduces a row only after eight
# products have accumulated, as in
# the Kara arm. The answer is the
# letter counts of s dotted with
# the row sums of M^t. Output is
# byte-identical to
# length_after_transformations.kara.
#


def mat_mul(a, b):
    c = []
    for i in range(26):
        row = [0] * 26
        since = 0
        for j in range(26):
            aij = a[i][j]
            if aij != 0:
                bj = b[j]
                for k in range(26):
                    row[k] += aij * bj[k]
                since += 1
                if since == 8:
                    for k in range(26):
                        row[k] %= 1000000007
                    since = 0
        for k in range(26):
            row[k] %= 1000000007
        c.append(row)
    return c


def length_after_transformations(s, t, nums):
    base = []
    result = []
    for c in range(26):
        row = [0] * 26
        for j in range(1, nums[c] + 1):
            row[(c + j) % 26] = 1
        base.append(row)
        id_row = [0] * 26
        id_row[c] = 1
        result.append(id_row)
    e = t
    while e > 0:
        if e & 1 == 1:
            result = mat_mul(result, base)
        e >>= 1
        if e > 0:
            base = mat_mul(base, base)
    cnt = [0] * 26
    for c in s:
        cnt[ord(c) - 97] += 1
    ans = 0
    for c in range(26):
        if cnt[c] != 0:
            row_sum = 0
            for d in range(26):
                row_sum = (row_sum
                           + result[c][d]) \
                    % 1000000007
            ans = (ans + cnt[c] * row_sum) \
                % 1000000007
    return ans


# ---- test harness
# ------------------------ The first
# two cases are the examples in the
# README: "abcyy" with t = 2 and
# nums all 1 except nums[25] = 2
# answering 7, and "azbk" with
# t = 1 and nums all 2 answering 8.
# Then extras: the empty string; t
# = 0; a lone "a" under all-1 nums;
# "z" once and twice under the
# example nums ("z" becomes "ab",
# then "bc"); "a" three times under
# all-2 nums, doubling each time to
# 8; "az" once under all-25 nums;
# "abc" once under the ramp nums
# 1, 2, ..., 25, 1, gaining
# 1 + 2 + 3; "y" once under all-3
# nums, wrapping to "zab"; "z" twice
# under all-25 nums, 25 * 25;
# "hello" four times under all-1
# nums, which only rotates the
# letters; "a" five times under the
# alternating 1, 3 nums; "zzza" three
# times under the example nums;
# "azbk" four times under the
# alternating nums; "q" six times
# under all-2 nums; the whole
# alphabet once under the ramp nums,
# gaining the sum 1 + ... + 25 + 1;
# and "mnop" twice under all-3 nums.
# Answers are printed
# space-separated on the first line:
# 7 8 0 1 1 2 2 8 50 6 3 625 5 21 7
# 64 64 326 36. Then a big case
# folding the answers over six
# strings ("a", "z", "az", "abcyy",
# "zzza", "bk"), t in 0..5 and six
# nums patterns (all 1, all 2, all
# 3, the example nums, the
# alternating 1, 3 nums and the
# cycling 1, 2, 3 nums), 216 cases
# in all. And 1000 random cases from
# the LCG (seed 3630): length
# uniform in 0..6, each character a
# uniform lowercase letter, t
# uniform in 0..6 and each nums
# entry uniform in 1..3, so the
# brute arm's literal expansion
# stays small. Every checksum folds
# an answer as check = (check * 131
# + got) % 1000000007; answers are
# already below the modulus.
#


def nums_all(v):
    return [v] * 26


def nums_example():
    nums = [1] * 26
    nums[25] = 2
    return nums


def nums_ramp():
    return [i % 25 + 1 for i in range(26)]


def nums_alt():
    return [1 if i % 2 == 0 else 3
            for i in range(26)]


def nums_cycle():
    return [i % 3 + 1 for i in range(26)]


def fold(check, got):
    return (check * 131 + got) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = rng.next() % 7
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    cs = []
    for _i in range(n):
        cs.append(alphabet[rng.next() % 26])
    s = "".join(cs)
    t = rng.next() % 7
    nums = [rng.next() % 3 + 1
            for _i in range(26)]
    return s, t, nums


def main():
    cases_s = [
        "abcyy", "azbk", "", "a", "a",
        "z", "z", "a", "az", "abc", "y",
        "z", "hello", "a", "zzza", "azbk",
        "q", "abcdefghijklmnopqrstuvwxyz",
        "mnop",
    ]
    cases_t = [
        2, 1, 5, 0, 1, 1, 2, 3, 1, 1, 1,
        2, 4, 5, 3, 4, 6, 1, 2,
    ]
    cases_nums = [
        nums_example(), nums_all(2),
        nums_all(2), nums_all(25),
        nums_all(1), nums_example(),
        nums_example(), nums_all(2),
        nums_all(25), nums_ramp(),
        nums_all(3), nums_all(25),
        nums_all(1), nums_alt(),
        nums_example(), nums_alt(),
        nums_all(2), nums_ramp(),
        nums_all(3),
    ]
    shown = []
    for i in range(len(cases_s)):
        ans = length_after_transformations(
            cases_s[i], cases_t[i],
            cases_nums[i])
        shown.append(str(ans))
    print(" ".join(shown))
    big_s = [
        "a", "z", "az", "abcyy", "zzza",
        "bk",
    ]
    big_nums = [
        nums_all(1), nums_all(2),
        nums_all(3), nums_example(),
        nums_alt(), nums_cycle(),
    ]
    big = 0
    for s in big_s:
        for t in range(6):
            for nums in big_nums:
                big = fold(big,
                    length_after_transformations(
                        s, t, nums))
    print(f"big case: checksum {big}")
    rng = Lcg(3630)
    check = 0
    for _case in range(1000):
        s, t, nums = random_case(rng)
        check = fold(check,
            length_after_transformations(
                s, t, nums))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()
