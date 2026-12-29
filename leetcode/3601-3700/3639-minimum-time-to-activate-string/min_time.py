#!/usr/bin/env python3
# LeetCode #3639: Minimum Time to
# Activate String -- the star arm
# mirrored in Python. Starting at
# time t = 0, the character at
# index order[t] of s is replaced
# by '*' at each step. A substring
# is valid when it contains at
# least one '*', the string is
# active when at least k substrings
# are valid, and the answer is the
# minimum t at which it is active,
# or -1 when even the all-star
# string has fewer than k valid
# substrings. Only the length of s
# matters, never its letters.
#
# Run the process backwards. With
# every position starred, all
# n * (n + 1) / 2 substrings are
# valid; if that is below k the
# answer is -1 at once. Otherwise
# un-star positions in reverse
# order, keeping the still-starred
# positions in a doubly linked list
# through left and right neighbour
# arrays. Un-starring i, whose
# nearest still-starred neighbours
# are l and r, destroys exactly the
# (i - l) * (r - i) substrings
# whose only star was i. Each
# removal that leaves at least k
# valid substrings moves the answer
# one step earlier; the first that
# drops below k stops the walk.
# The empty string answers -1 and
# k <= 0 answers 0. Output is
# byte-identical to min_time.kara.
#


def min_time(s, order, k):
    n = len(s)
    total = n * (n + 1) // 2
    if k > total:
        return -1
    left = [i - 1 for i in range(n)]
    right = [i + 1 for i in range(n)]
    valid = total
    ans = n - 1
    t = n - 1
    while t > 0:
        i = order[t]
        l = left[i]
        r = right[i]
        valid -= (i - l) * (r - i)
        if l >= 0:
            right[l] = r
        if r < n:
            left[r] = l
        if valid >= k:
            ans = t - 1
        else:
            return ans
        t -= 1
    return ans


# ---- test harness
# ------------------------ The first
# three cases are the examples in
# the README: ("abc", [1, 0, 2], 2)
# answering 0, ("cat", [0, 2, 1], 6)
# answering 2 and ("xy", [0, 1], 4)
# answering -1. Then extras: a
# single character at and past its
# only substring; length 2 at
# k = 1, 2 and 3 in both orders;
# length 4 starred from the left at
# k = 4 and 5, from the right at
# k = 10 (all substrings), and in
# the order [1, 3, 0, 2] at k = 10
# and 9; k = 1000000000 on length
# 3, far past its 6 substrings;
# length 5 starred middle-first at
# k = 9, exactly what the first
# star covers, and at k = 10; and
# two cases outside the
# constraints, the empty string
# answering -1 and k = 0 answering
# 0. Answers are printed
# space-separated on the first
# line: 0 2 -1 0 -1 0 0 1 1 0 1 3 3
# 2 -1 0 1 -1 0. Then a big case
# folding the 125 constructed cases
# with x, y and z each in 0..4
# (s = "abcde", order[i] = (x + i *
# step) % 5 with step = 1 + z, or 1
# when z = 4, and k = 3 * y + z + 1,
# so k runs 1..17 against 15
# substrings and 10 of the cases
# answer -1) (big case: checksum
# 822383709). And 1000 random cases
# from the LCG (seed 3639): each
# case draws a length n uniform in
# 1..9, takes s as the first n
# lowercase letters, shuffles
# order = [0..n - 1] by Fisher-Yates
# (for i from n - 1 down to 1, swap
# order[i] with order[j], j uniform
# in 0..i), then draws k uniform in
# 1..total + 3 where total = n *
# (n + 1) / 2, so impossible k
# occur; 276 of the 1000 answer -1,
# 336 answer 0 and 388 answer later
# (1000 random cases: checksum
# 39186926). Every checksum folds an
# answer as check = (check * 131 +
# answer + 1) % 1000000007, so -1
# folds as 0.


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
    n = 1 + rng.next() % 9
    s = "".join(chr(97 + i) for i in range(n))
    order = list(range(n))
    i = n - 1
    while i > 0:
        j = rng.next() % (i + 1)
        order[i], order[j] = order[j], order[i]
        i -= 1
    total = n * (n + 1) // 2
    k = 1 + rng.next() % (total + 3)
    return s, order, k


def constructed_case(x, y, z):
    step = 1 + z
    if step == 5:
        step = 1
    order = [(x + i * step) % 5
             for i in range(5)]
    return "abcde", order, 3 * y + z + 1


def main():
    cases = [
        ("abc", [1, 0, 2], 2),
        ("cat", [0, 2, 1], 6),
        ("xy", [0, 1], 4),
        ("a", [0], 1),
        ("a", [0], 2),
        ("ab", [0, 1], 1),
        ("ab", [0, 1], 2),
        ("ab", [0, 1], 3),
        ("ab", [1, 0], 3),
        ("abcd", [0, 1, 2, 3], 4),
        ("abcd", [0, 1, 2, 3], 5),
        ("abcd", [3, 2, 1, 0], 10),
        ("abcd", [1, 3, 0, 2], 10),
        ("abcd", [1, 3, 0, 2], 9),
        ("abc", [2, 1, 0], 1000000000),
        ("abcde", [2, 0, 4, 1, 3], 9),
        ("abcde", [2, 0, 4, 1, 3], 10),
        ("", [], 1),
        ("ab", [1, 0], 0),
    ]
    shown = []
    for s, order, k in cases:
        shown.append(str(min_time(s, order, k)))
    print(" ".join(shown))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                s, order, k = \
                    constructed_case(x, y, z)
                big = fold(big,
                           min_time(s, order, k)
                           + 1)
    print(f"big case: checksum {big}")
    rng = Lcg(3639)
    check = 0
    for _case in range(1000):
        s, order, k = random_case(rng)
        check = fold(check,
                     min_time(s, order, k) + 1)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
