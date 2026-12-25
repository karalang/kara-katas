#!/usr/bin/env python3
# LeetCode #3612: Process String
# with Special Operations I -- the
# star arm mirrored in Python. The
# input s holds lowercase letters
# and the operations '*', '#' and
# '%', processed left to right on a
# result that starts empty: a letter
# appends itself, '*' removes the
# last character if there is one,
# '#' duplicates the result and
# appends the copy to itself, and
# '%' reverses the result. Return
# the final string.
#
# As in the Kara star arm, the
# result lives in a deque plus a
# reversal flag: a letter appends at
# whichever physical end is
# currently the logical end, '*'
# pops from that end, '%' flips the
# flag, and only '#' materializes --
# rebuilding the deque in logical
# order first if the flag is set,
# then extending it by a copy of
# itself. The final string joins the
# deque in logical order. Output is
# byte-identical to
# process_str.kara.

from collections import deque


def process_str(s):
    d = deque()
    rev = False
    for c in s:
        if c == "*":
            if d:
                if rev:
                    d.popleft()
                else:
                    d.pop()
        elif c == "#":
            if rev:
                d = deque(reversed(d))
                rev = False
            d.extend(list(d))
        elif c == "%":
            rev = not rev
        elif rev:
            d.appendleft(c)
        else:
            d.append(c)
    if rev:
        return "".join(reversed(d))
    return "".join(d)


# The same cases as the Kara
# harness: the two examples, the
# extras (operations on the empty
# result, reversal and its
# cancellation, duplication, removal
# after reversal, operations before
# any letter, and the combined
# cases), then the 200 big cases of
# length 20 with '#' capped at 7 and
# the 1000 random cases of length
# 1..12 with '#' capped at 4, all
# from the LCG (seed 3612), every
# checksum folding a result as
# fold(check, result length) then
# fold(check, char code) per
# character, where fold(check, v) =
# (check * 131 + v) % 1000000007.


def fold(check, val):
    return (check * 131 + val) \
        % 1000000007


def fold_result(check, ans):
    check = fold(check, len(ans))
    for c in ans:
        check = fold(check, ord(c))
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_case(rng, length, hash_cap):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    cs = []
    hashes = 0
    for _ in range(length):
        d = rng.next()
        r = d % 32
        if r < 26:
            cs.append(alphabet[r])
        elif r < 28:
            cs.append("*")
        elif r < 30:
            cs.append("%")
        elif hashes < hash_cap:
            hashes += 1
            cs.append("#")
        else:
            cs.append(alphabet[d % 26])
    return "".join(cs)


def big_case(rng):
    return gen_case(rng, 20, 7)


def random_case(rng):
    length = 1 + rng.next() % 12
    return gen_case(rng, length, 4)


def main():
    cases = [
        "a#b%*",
        "z*#",
        "a",
        "*",
        "#",
        "%",
        "***",
        "abc",
        "abc%",
        "abc%%",
        "abc*",
        "abc**",
        "ab#",
        "ab##",
        "ab#%",
        "ab%#",
        "a#b",
        "ab%c",
        "ab%*",
        "ab%**c",
        "*a",
        "#a",
        "%a#",
        "abc#*",
        "abc#%*",
        "abcd%#*",
        "a##",
        "ab*c#",
        "ab#cd%",
        "xyz%*#",
        "a*b*c",
        "##%%**",
        "ab%%#",
        "abc%def",
        "zz%*z",
        "abcd%*%",
        "a#b#c",
        "ab#*%c"
    ]
    print(" ".join(
        "[" + process_str(s) + "]"
        for s in cases))
    rng = Lcg(3612)
    big = 0
    for _ in range(200):
        big = fold_result(
            big, process_str(big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3612)
    check = 0
    for _ in range(1000):
        check = fold_result(
            check,
            process_str(random_case(rng)))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()
