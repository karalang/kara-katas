# LeetCode #3696: Maximum Distance Between
# Unequal Words in Array I -- the star arm
# mirrored in Python. Given an array of
# words, return the maximum of j - i + 1 over
# indices i < j with words[i] != words[j], or
# 0 when no such pair exists. This is a
# premium problem; the examples are
# illustrative and mirror-verified, and the
# constraints in the README are
# secondary-source values. The output is
# byte-identical to the Kara arms.
#


def max_distance_words(words):
    n = len(words)
    if n < 2:
        return 0
    best = 0
    for i in range(n):
        if words[i] != words[n - 1]:
            best = n - i
            break
    for j in range(n - 1, -1, -1):
        if words[j] != words[0]:
            best = max(best, j + 1)
            break
    return best


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(rng):
    return ["b" if rng.next() % 8 == 0 else "a"
            for _ in range(100)]


def random_case(rng):
    n = 1 + rng.next() % 12
    pool = ["a", "a", "a", "b", "c"]
    return [pool[rng.next() % 5]
            for _ in range(n)]


def main():
    cases = [
        ["apple", "banana", "cherry"],
        ["same", "same", "same"],
        ["a", "a", "b", "a", "a"],
        ["x", "y", "x"],
        [],
        ["a"],
        ["a", "a"],
        ["a", "b"],
        ["b", "a"],
        ["a", "a", "b"],
        ["b", "a", "a"],
        ["a", "b", "a"],
        ["a", "a", "b", "a"],
        ["a", "b", "a", "a"],
        ["a", "a", "a", "b", "a", "a", "a"],
        ["a", "b", "c", "a"],
        ["ab", "a", "ab"],
        ["", "a", ""],
        ["a", "A", "a"],
        ["x", "x", "y", "z", "x"],
        ["x", "y", "z", "x", "x"],
        ["a", "b", "c", "d", "e"],
        ["a", "b", "a", "b", "a"],
        ["a", "b", "a", "b"],
        ["a", "a", "a", "a", "a", "a", "a", "a", "a", "a"],
        ["a", "a", "a", "a", "a", "b", "a", "a", "a", "a", "a"],
        ["cat", "dog", "cat", "dog", "cat"],
        ["one", "two", "three", "one"],
    ]
    print(" ".join(
        str(max_distance_words(words))
        for words in cases))
    rng = Lcg(3696)
    big = 0
    for _ in range(200):
        big = fold(big, max_distance_words(
            big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3696)
    check = 0
    for _ in range(1000):
        check = fold(check, max_distance_words(
            random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
