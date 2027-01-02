# LeetCode #3734: Lexicographically
# Smallest Palindromic Permutation
# Greater Than Target -- the star arm
# mirrored in Python. More than one odd
# count in s answers ""; otherwise the
# odd letter is the forced middle and
# the palindrome is fixed by its first
# half. Try the match candidate (half
# equal to target's first half) first,
# then the smallest half greater than
# that prefix via the last feasible
# pivot; no candidate answers "". The
# output is byte-identical to the Kara
# arms.


def smallest_palindromic_permutation_greater(s, target):
    counts = [0] * 26
    for ch in s:
        counts[ord(ch) - 97] += 1
    odd = [c for c in range(26)
           if counts[c] % 2 == 1]
    if len(odd) > 1:
        return ""
    mid = chr(97 + odd[0]) if odd else ""
    half = [counts[c] // 2 for c in range(26)]
    m = len(s) // 2
    pref = target[:m]
    pref_counts = [0] * 26
    for ch in pref:
        pref_counts[ord(ch) - 97] += 1
    if pref_counts == half:
        cand = pref + mid + pref[::-1]
        if cand > target:
            return cand
    rest = half[:]
    best_pos = -1
    best_char = 0
    for i, ch in enumerate(pref):
        t = ord(ch) - 97
        c = t + 1
        while c < 26 and rest[c] == 0:
            c += 1
        if c < 26:
            best_pos = i
            best_char = c
        if rest[t] == 0:
            break
        rest[t] -= 1
    if best_pos < 0:
        return ""
    suffix = half[:]
    for ch in pref[:best_pos]:
        suffix[ord(ch) - 97] -= 1
    suffix[best_char] -= 1
    out = [pref[:best_pos],
           chr(97 + best_char)]
    for c in range(26):
        out.append(chr(97 + c) * suffix[c])
    h = "".join(out)
    return h + mid + h[::-1]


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


def gen_big_s(rng):
    half = gen_string(5, 3, rng)
    mid = gen_string(1, 3, rng)
    return half + mid + half[::-1]


def main():
    cases = [("baba", "abba"),
             ("baba", "bbaa"),
             ("abc", "abb"),
             ("aac", "abb"),
             ("a", "a"),
             ("a", "z"),
             ("b", "a"),
             ("ba", "ab"),
             ("aa", "aa"),
             ("aa", "az"),
             ("aab", "aab"),
             ("aab", "aba"),
             ("aabb", "abba"),
             ("aabb", "baab"),
             ("aabb", "aaab"),
             ("aabbcc", "abcabc"),
             ("aabbcc", "abczzz"),
             ("aabbcc", "abccba"),
             ("aabbcc", "baccab"),
             ("zyx", "xzy"),
             ("aaabaaa", "aaaaaaa"),
             ("aabbccdd", "abcdabcd"),
             ("aabbccdd", "dcbadcba"),
             ("banana", "ananab"),
             ("racecar", "racecar"),
             ("aazz", "azza"),
             ("", "")]
    print("|".join(
        smallest_palindromic_permutation_greater(s, t)
        for s, t in cases))
    rng = Lcg(3734)
    big = 0
    for _ in range(200):
        s = gen_big_s(rng)
        target = gen_string(11, 3, rng)
        big = fold_str(
            big,
            smallest_palindromic_permutation_greater(s, target))
    print(f"big case: checksum {big}")
    rng = Lcg(3734)
    check = 0
    for _ in range(1000):
        length = 1 + rng.next() % 8
        s = gen_string(length, 4, rng)
        target = gen_string(length, 4, rng)
        check = fold_str(
            check,
            smallest_palindromic_permutation_greater(s, target))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
