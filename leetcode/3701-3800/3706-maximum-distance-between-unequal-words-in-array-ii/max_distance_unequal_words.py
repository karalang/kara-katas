# LeetCode #3706: Maximum Distance Between
# Unequal Words in Array II -- the star arm
# mirrored in Python. Given words, return the
# maximum of j - i + 1 over i < j with
# words[i] != words[j], or 0 if no two words
# differ. Premium problem: the examples are
# illustrative and mirror-verified (see the
# README). If the ends differ the whole array
# answers n; otherwise two inward scans find
# the farthest index differing from words[0]
# and the earliest index differing from
# words[-1], and the answer is the longer of
# the two end-anchored spans. The output is
# byte-identical to the Kara arms.


def max_distance_unequal_words(words):
    n = len(words)
    if n < 2:
        return 0
    if words[0] != words[n - 1]:
        return n
    j = n - 1
    while j > 0 and words[j] == words[0]:
        j -= 1
    if j == 0:
        return 0
    i = 0
    while words[i] == words[n - 1]:
        i += 1
    return max(j + 1, n - i)


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


POOL = ["aa", "bb", "cc", "dd"]


def make_words(rng, n):
    return [POOL[rng.next() % 4]
            for _ in range(n)]


def main():
    cases = [
        ["a", "b", "c"],
        ["a", "a", "a"],
        ["a", "b", "a"],
        [],
        ["a"],
        ["a", "a"],
        ["a", "b"],
        ["a", "a", "b"],
        ["a", "b", "b"],
        ["a", "a", "b", "a", "a"],
        ["a", "b", "a", "a"],
        ["a", "a", "a", "b", "a"],
        ["a", "b", "c", "a"],
        ["aa", "a", "aa"],
        ["", "a", ""],
        ["", ""],
        ["a", "b", "b", "b", "a"],
        ["a", "a", "b", "b", "a", "a"],
        ["x", "y", "x", "y"],
        ["a", "b", "a", "b", "a"],
    ]
    print(" ".join(
        str(max_distance_unequal_words(words))
        for words in cases))
    rng = Lcg(3706)
    big = 0
    for _ in range(20):
        n = 300 + rng.next() % 700
        words = make_words(rng, n)
        big = fold(big,
                   max_distance_unequal_words(
                       words))
    print(f"big case: checksum {big}")
    rng = Lcg(3706)
    check = 0
    for _ in range(1000):
        n = 2 + rng.next() % 39
        words = make_words(rng, n)
        check = fold(
            check,
            max_distance_unequal_words(words))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
