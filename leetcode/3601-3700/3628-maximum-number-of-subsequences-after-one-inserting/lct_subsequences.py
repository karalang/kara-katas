#!/usr/bin/env python3
# LeetCode #3628: Maximum Number of
# Subsequences After One Inserting --
# the star arm mirrored in Python.
# Insert at most one uppercase letter
# anywhere in s to maximize the number
# of "LCT" subsequences; return that
# maximum, with no modulus on the
# answer.
#
# r starts as the total number of "T"s
# and is decremented as the main pass
# consumes each "T", so at every split l
# and r are the "L"s before it and the
# "T"s after it. The pass maintains lc
# "LC" pairs, ct "CT" pairs and lct
# completed triples, and records the
# largest l * r over all splits. An
# inserted "L" at the front gains ct, an
# inserted "T" at the end gains lc, an
# inserted "C" at the best split gains
# the largest l * r, and any other
# letter gains nothing, so the answer is
# lct plus the largest of the three
# gains. Output is byte-identical to
# lct_subsequences.kara.
#


def lct_subsequences(s):
    r = 0
    for c in s:
        if c == "T":
            r += 1
    l = 0
    lc = 0
    ct = 0
    lct = 0
    best_c = 0
    for c in s:
        if l * r > best_c:
            best_c = l * r
        if c == "L":
            l += 1
        elif c == "C":
            lc += l
            ct += r
        elif c == "T":
            lct += lc
            r -= 1
    if l * r > best_c:
        best_c = l * r
    gain = ct
    if lc > gain:
        gain = lc
    if best_c > gain:
        gain = best_c
    return lct + gain


# ---- test harness
# ------------------------ The first
# three cases are the examples in the
# README: "LMCT" answering 2, "LCCT"
# answering 4 and "L" answering 0. Then
# extras: the empty string; a lone "C"
# and a lone "T"; "CT" (insert an "L" in
# front), "LC" (insert a "T" at the end)
# and "LT" (insert a "C" in the middle),
# each answering 1; "LCT" itself; "LLCT"
# and "LCTT"; "LLLTTT", where an
# inserted "C" between the blocks makes
# 3 * 3 = 9; "CCC", which no single
# insertion can complete; "TLCT"; "TLC"
# and "CTL", each one insertion away
# from a single subsequence; "LLCCTT" (8
# already present, 4 more from any of
# the three useful insertions); and
# "ABCLTXYZ", where the irrelevant
# letters change nothing. Answers are
# printed space-separated on the first
# line: 2 4 0 0 0 0 1 1 1 2 4 4 9 0 2 1
# 1 12 1. Then a big case folding the
# answer for every block string "L" * a
# + "C" * b + "T" * c with a, b and c
# each in 0..4 (125 strings). And 1000
# random cases from the LCG (seed 3628):
# length uniform in 0..8, each character
# drawn from the eight slots "LLCCTTAM"
# (draw % 8), so "L", "C" and "T" recur
# often and irrelevant letters appear
# too. Answers can exceed the checksum
# modulus, so every checksum folds an
# answer as check = (check * 131 + got %
# 1000000007) % 1000000007, reducing got
# first.
#


def fold(check, got):
    return (check * 131
            + got % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = rng.next() % 9
    alphabet = "LLCCTTAM"
    cs = []
    for _i in range(n):
        cs.append(alphabet[rng.next() % 8])
    return "".join(cs)


def block_string(a, b, c):
    return "L" * a + "C" * b + "T" * c


def main():
    cases = [
        "LMCT", "LCCT", "L", "", "C", "T",
        "CT", "LC", "LT", "LCT", "LLCT",
        "LCTT", "LLLTTT", "CCC", "TLCT",
        "TLC", "CTL", "LLCCTT", "ABCLTXYZ",
    ]
    print(" ".join(str(lct_subsequences(s))
                   for s in cases))
    big = 0
    for a in range(5):
        for b in range(5):
            for c in range(5):
                s = block_string(a, b, c)
                big = fold(big,
                           lct_subsequences(s))
    print(f"big case: checksum {big}")
    rng = Lcg(3628)
    check = 0
    for _case in range(1000):
        s = random_case(rng)
        check = fold(check, lct_subsequences(s))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()
