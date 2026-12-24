#!/usr/bin/env python3
# LeetCode #2559: Count Vowel Strings in Ranges --
# Python mirror of the star arm: one pass builds the
# prefix sums of vowel-ended words (first and last
# character both vowels), then each query [l, r]
# answers as prefix[r + 1] - prefix[l].


def vowel_strings(words, queries):
    prefix = [0]
    for word in words:
        good = 1 if word and word[0] in "aeiou" and word[-1] in "aeiou" else 0
        prefix.append(prefix[-1] + good)
    return [prefix[r + 1] - prefix[l] for l, r in queries]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_word(seed, length):
    vowels = "aeiou"
    letters = "abcdefghijklmnopqrstuvwxyz"
    word = ""
    for _ in range(length):
        seed, r = next_random(seed)
        if r % 2 == 0:
            seed, r = next_random(seed)
            word += vowels[r % 5]
        else:
            seed, r = next_random(seed)
            word += letters[r % 26]
    return seed, word


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 9
    words = []
    for _ in range(n):
        seed, r = next_random(seed)
        seed, word = random_word(seed, 1 + r % 4)
        words.append(word)
    seed, r = next_random(seed)
    q = 1 + r % 6
    queries = []
    for _ in range(q):
        seed, a = next_random(seed)
        seed, b = next_random(seed)
        a %= n
        b %= n
        queries.append([min(a, b), max(a, b)])
    return seed, words, queries


def fold(ans, check, total):
    for v in ans:
        total += v
        check = (check * 131 + v) % 1000000007
    return check, total


def main():
    shown = [
        vowel_strings(["aba", "bcb", "ece", "aa", "e"], [[0, 2], [1, 4], [1, 1]]),
        vowel_strings(["a", "e", "i"], [[0, 2], [0, 1], [2, 2]]),
        vowel_strings(["bcb", "aaa", "e"], [[0, 2], [0, 0], [2, 2], [1, 1]]),
        vowel_strings(["b"], [[0, 0]]),
        vowel_strings(["a", "e", "i", "o", "u"], [[0, 4], [1, 3]]),
        vowel_strings(["ab", "ba", "aa", "bb"], [[0, 3], [0, 1], [2, 3]]),
        vowel_strings(["aaaaaaaaaa", "bbbbbbbbbb", "aeiouaeiou"], [[0, 2], [1, 1]]),
        vowel_strings(["aba"], []),
        vowel_strings([], []),
    ]
    print(" | ".join(",".join(str(v) for v in ans) for ans in shown))
    # the big line: every list of 1..3 words over the six
    # kinds a / b / aa / ab / ba / bb, each asked every
    # query l <= r -- 258 lists, 1410 answers in all
    kinds = ["a", "b", "aa", "ab", "ba", "bb"]
    check = 0
    total = 0
    for n in range(1, 4):
        for code in range(6 ** n):
            words = []
            rest = code
            for _ in range(n):
                words.append(kinds[rest % 6])
                rest //= 6
            queries = [[l, r] for l in range(n) for r in range(l, n)]
            check, total = fold(vowel_strings(words, queries), check, total)
    print(f"big sweep: 258 lists, 1410 answers, {total} in all, checksum {check}")
    seed = 2559
    check = 0
    total = 0
    for _ in range(2000):
        seed, words, queries = random_case(seed)
        check, total = fold(vowel_strings(words, queries), check, total)
    print(f"2000 random cases: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()
