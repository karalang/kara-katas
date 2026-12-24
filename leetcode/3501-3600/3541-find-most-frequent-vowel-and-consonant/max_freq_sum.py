#!/usr/bin/env python3
# LeetCode #3541: Find Most Frequent Vowel
# and Consonant -- Python mirror of the
# star arm: one pass into a 26-slot count
# list, then one scan of the slots keeping
# the vowel and consonant maxima apart
# (slots 0, 4, 8, 14, 20 are a, e, i, o,
# u). A class that never appears keeps its
# maximum at 0. Output is byte-identical
# to the Kara arms.


def max_freq_sum(s):
    counts = [0] * 26
    for c in s:
        counts[ord(c) - 97] += 1
    vowel = 0
    consonant = 0
    for i in range(26):
        if i in (0, 4, 8, 14, 20):
            if counts[i] > vowel:
                vowel = counts[i]
        elif counts[i] > consonant:
            consonant = counts[i]
    return vowel + consonant


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed):
    seed, draw = next_random(seed)
    length = 1 + draw % 100
    chars = []
    for _i in range(length):
        seed, draw = next_random(seed)
        chars.append(chr(97 + draw % 26))
    return seed, "".join(chars)


def main():
    cases = ["successes", "aeiaeia", "a", "b",
             "aeiou", "bcdfg", "aaaa", "zzzz",
             "aabbaa", "queue", "rhythm",
             "aeiouaeiou", "bbbbbbaaaaaa",
             "abcdefghijklmnopqrstuvwxyz",
             "mississippi", "bookkeeper",
             "abst", "yyzz"]
    print(" ".join(str(max_freq_sum(s))
                   for s in cases))
    big = 0
    total = 5
    for length in range(1, 7):
        for code in range(total):
            x = code
            chars = []
            for _pos in range(length):
                chars.append("aeibc"[x % 5])
                x //= 5
            big = (big * 131
                   + max_freq_sum("".join(chars))) % 1000000007
        total *= 5
    print(f"big case: checksum {big}")
    seed = 3541
    check = 0
    for _case in range(1000):
        seed, s = random_string(seed)
        check = (check * 131 + max_freq_sum(s)) % 1000000007
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
