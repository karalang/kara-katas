#!/usr/bin/env python3
# LeetCode #2559 bench -- Python: the star arm (prefix
# sums of vowel-ended words, O(1) per query) on 20
# random cases from the LCG: 1..32768 words of 1..10
# letters each (every other letter drawn as a vowel)
# and as many queries as words, so building the words
# and the prefix array is the work.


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


def main():
    seed = 2559
    check = 0
    for _ in range(20):
        seed, r = next_random(seed)
        n = 1 + r % 32768
        words = []
        for _ in range(n):
            seed, r = next_random(seed)
            seed, word = random_word(seed, 1 + r % 10)
            words.append(word)
        queries = []
        for _ in range(n):
            seed, a = next_random(seed)
            seed, b = next_random(seed)
            a %= n
            b %= n
            queries.append([min(a, b), max(a, b)])
        for v in vowel_strings(words, queries):
            check = (check * 131 + v) % 1000000007
    print(f"20 random cases: checksum {check}")


if __name__ == "__main__":
    main()
