#!/usr/bin/env python3
# LeetCode #1858 bench -- Python: the star arm (set of words, prefix
# slices looked up) on 200 rounds of 20000 prefix-chain words: 2000
# length-10 bases over a..z drawn from the LCG, all prefixes emitted.

def longest_word(words):
    seen = set(words)
    best = ""
    for w in words:
        if all(w[:i] in seen for i in range(1, len(w) + 1)):
            if len(w) > len(best) or (len(w) == len(best) and w < best):
                best = w
    return best


def main():
    seed = 1858
    check = 0
    for _ in range(200):
        words = []
        for _ in range(2000):
            base = ""
            for _ in range(10):
                seed = (seed * 1103515245 + 12345) % 2147483648
                base += chr(ord("a") + (seed // 65536) % 26)
            for i in range(1, 11):
                words.append(base[:i])
        got = longest_word(words)
        check = (check * 131 + len(got) + 1) % 1000000007
        for b in got.encode():
            check = (check * 131 + b) % 1000000007
    print(f"200 rounds of 20000 words: checksum {check}")


if __name__ == "__main__":
    main()
