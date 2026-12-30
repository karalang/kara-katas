#!/usr/bin/env python3
# LeetCode #3662: Filter Characters by
# Frequency -- Python mirror of the star
# arm. Count every letter into a fixed
# 26-slot table indexed by ord(c) -
# ord('a') (characters outside a..z,
# which the constraints exclude, go into
# a small overflow dict), then keep each
# character whose count is below k, in
# original order. k <= 1 answers empty
# at once. The output is byte-identical
# to the Kara arms.


def filter_characters(s, k):
    if k <= 1:
        return ""
    counts = [0] * 26
    other = {}
    for c in s:
        idx = ord(c) - 97
        if 0 <= idx < 26:
            counts[idx] += 1
        else:
            other[c] = other.get(c, 0) + 1
    out = []
    for c in s:
        idx = ord(c) - 97
        copies = counts[idx] if 0 <= idx < 26 \
            else other.get(c, 0)
        if copies < k:
            out.append(c)
    return "".join(out)


def fold(check, val):
    return (check * 131 + val) % 1000000007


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


def big_case(rng):
    k = 1 + rng.next() % 6
    s = "".join(chr(97 + rng.next() % 6)
                for _ in range(20))
    return s, k


def random_case(rng):
    n = 1 + rng.next() % 12
    k = 1 + rng.next() % 6
    s = "".join(chr(97 + rng.next() % 5)
                for _ in range(n))
    return s, k


def main():
    cases = [
        ("aadbbcccca", 3),
        ("xyz", 2),
        ("aaaa", 2),
        ("a", 1),
        ("a", 2),
        ("aabbcc", 3),
        ("abcabc", 2),
        ("abacabad", 3),
        ("programming", 2),
        ("aaabbc", 3),
        ("zyx", 1),
        ("zyx", 2),
        ("banana", 2),
        ("banana", 3),
        ("mississippi", 3),
        ("aabbaa", 3),
        ("abcdeabcde", 3),
        ("abcdeabcde", 2),
        ("zzzyzz", 4),
        ("abcdefghijklmnopqrstuvwxyz", 2),
        ("abcdefghijklmnopqrstuvwxyz", 1),
        ("aaaaaaaaaa", 10),
        ("aaaaaaaaaa", 11),
        ("hello", 2),
        ("bookkeeper", 3),
        ("z", 100),
    ]
    print(" ".join(
        "[" + filter_characters(s, k) + "]"
        for s, k in cases))
    rng = Lcg(3662)
    big = 0
    for _ in range(200):
        s, k = big_case(rng)
        big = fold_result(
            big, filter_characters(s, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3662)
    check = 0
    for _ in range(1000):
        s, k = random_case(rng)
        check = fold_result(
            check, filter_characters(s, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
