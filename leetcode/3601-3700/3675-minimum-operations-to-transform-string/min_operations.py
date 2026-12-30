#!/usr/bin/env python3
# LeetCode #3675: Minimum Operations to
# Transform String -- Python mirror of
# the star arm. A letter at offset i
# from 'a' needs (26 - i) % 26 advances
# of its own group to reach 'a', and
# advancing the smallest non-'a' letter
# repeatedly merges every other letter
# into the sweep, so the answer is the
# largest distance over the letters
# present, or 0 for an all-'a' (or
# empty) string. Characters outside
# a..z are ignored. The output is
# byte-identical to the Kara arms.


def min_operations(s):
    return max(
        ((26 - (ord(c) - 97)) % 26
         for c in s if 'a' <= c <= 'z'),
        default=0)


def fold(check, ans):
    return (check * 131 + ans) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(rng):
    return "".join(chr(97 + rng.next() % 26)
                   for _ in range(20))


def random_case(rng):
    n = 1 + rng.next() % 12
    return "".join(chr(97 + rng.next() % 26)
                   for _ in range(n))


def main():
    cases = [
        "yz", "a", "", "aaaa", "z", "b",
        "c", "m", "zy", "az", "za", "ab",
        "ba", "bz", "byz", "xyz", "cdef",
        "mnop",
        "abcdefghijklmnopqrstuvwxyz",
        "zyxwvutsrqponmlkjihgfedcba",
        "programming", "banana",
        "mississippi", "hello", "zzzyzz",
        "qwerty",
    ]
    print(" ".join(str(min_operations(s))
                   for s in cases))
    rng = Lcg(3675)
    big = 0
    for _ in range(200):
        big = fold(big,
                   min_operations(big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3675)
    check = 0
    for _ in range(1000):
        check = fold(
            check,
            min_operations(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
