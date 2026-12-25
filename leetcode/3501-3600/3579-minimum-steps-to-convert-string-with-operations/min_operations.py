#!/usr/bin/env python3
# LeetCode #3579: Minimum Steps to Convert
# String With Operations -- Python mirror of
# the star arm: dp over prefixes, expanding
# each segment end from its start while
# maintaining the normal orientation's
# mismatches and complementary swap pairs
# with a waiting table of unpaired mismatch
# types, and rescanning the mirrored
# orientation for the optional reverse
# (plus 1), stopping that scan once its
# partial cost cannot beat the normal cost.
# The output is byte-identical to the Kara
# arms.


def min_operations(word1, word2):
    a = [ord(c) - 97 for c in word1]
    b = [ord(c) - 97 for c in word2]
    n = len(a)
    dp = [1000000] * (n + 1)
    dp[0] = 0
    wait = [0] * 676
    touched = []
    rwait = [0] * 676
    rtouched = []
    for l in range(n):
        mism = 0
        pairs = 0
        for r in range(l + 1, n + 1):
            i = r - 1
            if a[i] != b[i]:
                mism += 1
                rev = b[i] * 26 + a[i]
                if wait[rev] > 0:
                    wait[rev] -= 1
                    pairs += 1
                else:
                    cell = a[i] * 26 + b[i]
                    if wait[cell] == 0:
                        touched.append(cell)
                    wait[cell] += 1
            best = mism - pairs
            if best > 1:
                rmism = 0
                rpairs = 0
                for t in range(l, r):
                    x = a[l + r - 1 - t]
                    y = b[t]
                    if x != y:
                        rmism += 1
                        rev = y * 26 + x
                        if rwait[rev] > 0:
                            rwait[rev] -= 1
                            rpairs += 1
                        else:
                            cell = x * 26 + y
                            if rwait[cell] == 0:
                                rtouched.append(cell)
                            rwait[cell] += 1
                        if 1 + rmism - rpairs >= best:
                            break
                rcost = 1 + rmism - rpairs
                if rcost < best:
                    best = rcost
                for cell in rtouched:
                    rwait[cell] = 0
                rtouched.clear()
            cand = dp[l] + best
            if cand < dp[r]:
                dp[r] = cand
        for cell in touched:
            wait[cell] = 0
        touched.clear()
    return dp[n]


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def word_from_code(code, length, alpha):
    out = []
    v = code
    for _i in range(length):
        out.append(chr(97 + v % alpha))
        v //= alpha
    return "".join(out)


def random_case(rng):
    n = 1 + rng.next() % 7
    mode = rng.next() % 4
    alpha = [2, 3, 5, 26][mode]
    base = rng.next() % 26
    word1 = "".join(
        chr(97 + (base + rng.next() % alpha) % 26)
        for _i in range(n))
    word2 = "".join(
        chr(97 + (base + rng.next() % alpha) % 26)
        for _i in range(n))
    return word1, word2


def main():
    cases = [
        ("abcdf", "dacbe"),
        ("abceded", "baecfef"),
        ("abcdef", "fedabc"),
        ("a", "a"),
        ("a", "b"),
        ("ab", "ba"),
        ("ab", "cd"),
        ("aa", "bb"),
        ("abc", "cba"),
        ("abc", "bca"),
        ("abcd", "dcba"),
        ("abcd", "badc"),
        ("aaaa", "bbbb"),
        ("abcabc", "cbacba"),
        ("ab", "aa"),
        ("ba", "aa"),
        ("abc", "acb"),
        ("azby", "ybza"),
        ("abcdef", "cbafed"),
        ("zyx", "xyz"),
        ("aab", "baa"),
        ("abcd", "abce"),
    ]
    shown = [min_operations(w1, w2) for w1, w2 in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for code1 in range(81):
        word1 = word_from_code(code1, 4, 3)
        for code2 in range(81):
            word2 = word_from_code(code2, 4, 3)
            big = fold_check(
                big, min_operations(word1, word2))
    for code1 in range(32):
        word1 = word_from_code(code1, 5, 2)
        for code2 in range(32):
            word2 = word_from_code(code2, 5, 2)
            big = fold_check(
                big, min_operations(word1, word2))
    print(f"big case: checksum {big}")
    rng = Lcg(3579)
    check = 0
    for _ in range(1000):
        word1, word2 = random_case(rng)
        check = fold_check(
            check, min_operations(word1, word2))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
