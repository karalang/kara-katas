# LeetCode #3714: Longest Balanced
# Substring II -- the star arm mirrored in
# Python. Split by distinct count: longest
# run for one character, per-pair prefix
# difference maps (third character is a
# barrier) for two, and a map from the pair
# of prefix differences to its first
# position for three. The output is
# byte-identical to the Kara arms.


def pair_best(s, x, y):
    first = {0: -1}
    diff = 0
    best = 0
    for i, ch in enumerate(s):
        if ch != x and ch != y:
            first = {0: i}
            diff = 0
        else:
            diff += 1 if ch == x else -1
            if diff in first:
                best = max(best, i - first[diff])
            else:
                first[diff] = i
    return best


def longest_balanced(s):
    best = 0
    run = 0
    for i, ch in enumerate(s):
        run = run + 1 if i > 0 and ch == s[i - 1] else 1
        best = max(best, run)
    for x, y in (("a", "b"), ("a", "c"), ("b", "c")):
        best = max(best, pair_best(s, x, y))
    first = {(0, 0): -1}
    ca = cb = cc = 0
    for i, ch in enumerate(s):
        if ch == "a":
            ca += 1
        elif ch == "b":
            cb += 1
        else:
            cc += 1
        key = (ca - cb, ca - cc)
        if key in first:
            best = max(best, i - first[key])
        else:
            first[key] = i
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


def gen_string(length, rng):
    letters = "abc"
    return "".join(letters[rng.next() % 3]
                   for _ in range(length))


def main():
    cases = ["abbac", "aabcc", "aba", "a",
             "aa", "abc", "abca", "aabbcc",
             "aaabbb", "abccba", "ccc", "abab",
             "aabbaa", "abcabc", "", "c",
             "aab", "baa", "aaaabbbb",
             "abcaabcc", "acbacba"]
    print(" ".join(str(longest_balanced(c))
                   for c in cases))
    rng = Lcg(3714)
    big = 0
    for _ in range(200):
        big = fold(big, longest_balanced(
            gen_string(60, rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3714)
    check = 0
    for _ in range(1000):
        length = 1 + rng.next() % 20
        check = fold(check, longest_balanced(
            gen_string(length, rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
