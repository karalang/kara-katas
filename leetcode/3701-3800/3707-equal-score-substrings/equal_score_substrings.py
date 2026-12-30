# LeetCode #3707: Equal Score Substrings --
# the star arm mirrored in Python. Score a
# lowercase string by alphabet position
# ('a' = 1, ..., 'z' = 26) and return True
# if it splits into two non-empty
# substrings of equal score. Equal halves
# force an even total, and the split is
# where a prefix first reaches half the
# total; prefix scores strictly increase,
# so the scan stops once it passes the
# target, and it never takes the last
# character. The output is byte-identical
# to the Kara arms.


def equal_score_substrings(s):
    if len(s) < 2:
        return False
    total = sum(ord(c) - 96 for c in s)
    if total % 2 == 1:
        return False
    target = total // 2
    prefix = 0
    for c in s[:-1]:
        prefix += ord(c) - 96
        if prefix == target:
            return True
        if prefix > target:
            return False
    return False


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_string(length, alpha, rng):
    return "".join(
        chr(97 + rng.next() % alpha)
        for _ in range(length))


def main():
    cases = [
        "adcb",
        "bace",
        "aa",
        "ab",
        "ba",
        "zz",
        "az",
        "za",
        "abc",
        "acb",
        "abcd",
        "dcba",
        "aaaa",
        "aaa",
        "aaaaa",
        "aabbaa",
        "zaza",
        "azaz",
        "abcdefghijklmnopqrstuvwxyz",
        "zyxwvutsrqponmlkjihgfedcba",
        "mm",
        "mn",
        "nm",
        "",
        "a",
        "z",
        "aaabaaa",
        "abca",
        "bbaa",
        "cba",
        "bac",
    ]
    print(" ".join(
        str(1 if equal_score_substrings(s)
            else 0)
        for s in cases))
    rng = Lcg(3707)
    big = 0
    for _ in range(200):
        s = gen_string(100, 26, rng)
        big = fold(
            big,
            1 if equal_score_substrings(s)
            else 0)
    print(f"big case: checksum {big}")
    rng = Lcg(3707)
    check = 0
    for _ in range(1000):
        length = 2 + rng.next() % 19
        s = gen_string(length, 6, rng)
        check = fold(
            check,
            1 if equal_score_substrings(s)
            else 0)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
