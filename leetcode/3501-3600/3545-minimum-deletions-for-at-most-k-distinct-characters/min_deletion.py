#!/usr/bin/env python3
# LeetCode #3545: Minimum Deletions
# for At Most K Distinct Characters
# -- Python mirror of the star arm:
# count into a 26-slot frequency
# array, collect the nonzero
# frequencies, sort them, and delete
# every occurrence of the smallest
# (distinct - k) letters whole.
# Output is byte-identical to the
# Kara arms.


def min_deletion(s, k):
    counts = [0] * 26
    for c in s:
        counts[ord(c) - 97] += 1
    freqs = sorted(f for f in counts if f > 0)
    excess = len(freqs) - k
    if excess <= 0:
        return 0
    return sum(freqs[:excess])


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    length = 1 + draw % 16
    seed, draw = next_random(seed)
    alpha = 2 + draw % 8
    chars = []
    for _pos in range(length):
        seed, draw = next_random(seed)
        chars.append(chr(97 + draw % alpha))
    seed, draw = next_random(seed)
    k = 1 + draw % 10
    return seed, ("".join(chars), k)


def big_case():
    seed = 1234567
    chars = []
    for _pos in range(120):
        seed, draw = next_random(seed)
        chars.append(chr(97 + draw % 10))
    return "".join(chars)


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def main():
    cases = ["abc", "aabb", "yyyzz", "a",
             "z", "ab", "ab", "abc", "abc",
             "aabbc", "aabbc", "aaabbbcc",
             "aaabbbcc",
             "abcdefghiabcdefghi", "abcabc",
             "mississippi", "mississippi",
             "bookkeeper", "zzzzyyyyxxxx",
             "abacaba", "abacaba", "aaaa"]
    ks = [2, 2, 1, 1, 16, 1, 2, 3, 1, 2, 1,
          1, 2, 16, 26, 2, 3, 2, 2, 1, 2, 1]
    shown = [min_deletion(cases[i], ks[i])
             for i in range(len(cases))]
    print(" ".join(str(x) for x in shown))
    big_s = big_case()
    big = 0
    for k in range(1, 12):
        big = fold_check(
            big, min_deletion(big_s, k))
    print(f"big case: checksum {big}")
    seed = 3545
    check = 0
    for _case in range(1000):
        seed, (s, k) = random_case(seed)
        check = fold_check(
            check, min_deletion(s, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
