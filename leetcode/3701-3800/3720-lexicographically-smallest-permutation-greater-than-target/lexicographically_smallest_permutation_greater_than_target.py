# LeetCode #3720: Lexicographically
# Smallest Permutation Greater Than
# Target -- the star arm mirrored in
# Python. Walk target keeping the counts
# of s not yet spent on the equal prefix,
# remember the last feasible pivot (the
# smallest remaining letter greater than
# target[i]), then emit that prefix, the
# pivot letter and the remaining letters
# in ascending order; no pivot answers
# "". The output is byte-identical to
# the Kara arms.


def smallest_permutation_greater(s, target):
    counts = [0] * 26
    for ch in s:
        counts[ord(ch) - 97] += 1
    best_pos = -1
    best_char = 0
    for i, ch in enumerate(target):
        t = ord(ch) - 97
        c = t + 1
        while c < 26 and counts[c] == 0:
            c += 1
        if c < 26:
            best_pos = i
            best_char = c
        if counts[t] == 0:
            break
        counts[t] -= 1
    if best_pos < 0:
        return ""
    rest = [0] * 26
    for ch in s:
        rest[ord(ch) - 97] += 1
    for ch in target[:best_pos]:
        rest[ord(ch) - 97] -= 1
    rest[best_char] -= 1
    out = [target[:best_pos],
           chr(97 + best_char)]
    for c in range(26):
        out.append(chr(97 + c) * rest[c])
    return "".join(out)


def fold(check, val):
    return (check * 131 + val) % 1000000007


def fold_str(check, s):
    acc = fold(check, len(s))
    for ch in s:
        acc = fold(acc, ord(ch))
    return acc


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_string(length, alpha, rng):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return "".join(
        letters[rng.next() % alpha]
        for _ in range(length))


def main():
    cases = [("abc", "bba"),
             ("leet", "code"),
             ("baba", "bbaa"), ("a", "a"),
             ("a", "z"), ("b", "a"),
             ("ba", "ab"), ("ab", "ba"),
             ("abc", "abc"), ("abc", "cba"),
             ("abc", "bac"), ("aab", "aba"),
             ("aab", "baa"), ("aaa", "aaa"),
             ("zyx", "xzy"),
             ("dcba", "abcd"),
             ("aabc", "abca"),
             ("aabbcc", "abcabc"),
             ("zyxwvuts", "abcdefgh"),
             ("aabbccdd", "ddccbbaa"),
             ("abcd", "dcab"),
             ("cba", "abc"),
             ("aaabbb", "bbbaaa"),
             ("banana", "ananab"), ("", "")]
    print("|".join(
        smallest_permutation_greater(s, t)
        for s, t in cases))
    rng = Lcg(3720)
    big = 0
    for _ in range(200):
        s = gen_string(11, 3, rng)
        target = gen_string(11, 3, rng)
        big = fold_str(
            big,
            smallest_permutation_greater(
                s, target))
    print(f"big case: checksum {big}")
    rng = Lcg(3720)
    check = 0
    for _ in range(1000):
        length = 1 + rng.next() % 8
        s = gen_string(length, 4, rng)
        target = gen_string(length, 4, rng)
        check = fold_str(
            check,
            smallest_permutation_greater(
                s, target))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
