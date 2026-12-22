#!/usr/bin/env python3
# LeetCode #1858: Longest Word With All Prefixes -- Python mirror of
# the ★ arm: every word in a set, then a word qualifies when each of
# its prefixes is in the set; longest wins, ties lexicographically
# smallest.

def longest_word(words):
    seen = set(words)
    best = ""
    for w in words:
        if all(w[:i] in seen for i in range(1, len(w) + 1)):
            if len(w) > len(best) or (len(w) == len(best) and w < best):
                best = w
    return best


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def drawn_word(alpha, seed):
    seed, r = next_random(seed)
    n = 1 + r % 8
    w = ""
    for _ in range(n):
        seed, r = next_random(seed)
        w += chr(ord("a") + r % alpha)
    return w, seed


def big_words(seed):
    words = []
    for _ in range(10000):
        base = ""
        for _ in range(10):
            seed, r = next_random(seed)
            base += chr(ord("a") + r % 4)
        for i in range(1, 11):
            words.append(base[:i])
    return words, seed


def main():
    shown = [
        longest_word(["k", "ki", "kir", "kirik", "kiri"]),
        longest_word(["a", "banana", "app", "appl", "ap", "apply", "apple"]),
        longest_word(["abc", "bc", "ab", "qwe"]),
        longest_word(["a"]),
        longest_word(["ab", "a", "aa"]),
        longest_word(["abcd", "abc", "ab", "a", "abce"]),
    ]
    print(" ".join(f"[{w}]" for w in shown))
    seed = 1858
    big, seed = big_words(seed)
    print(f"100000 words: {longest_word(big)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 20
        words = []
        for _ in range(n):
            w, seed = drawn_word(4, seed)
            words.append(w)
        got = longest_word(words)
        total += len(got)
        check = (check * 131 + len(got) + 1) % 1000000007
        for b in got.encode():
            check = (check * 131 + b) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()
