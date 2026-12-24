#!/usr/bin/env python3
# LeetCode #3442: Maximum Difference Between Even and
# Odd Frequency I -- Python mirror of the star arm:
# count every letter once into a fixed 26-entry table
# indexed by letter, then take the largest odd entry
# and the smallest positive even entry. Output is
# byte-identical to the Kara arms.


def max_difference(s):
    freq = [0] * 26
    for ch in s:
        freq[ord(ch) - 97] += 1
    odd = [f for f in freq if f % 2 == 1]
    even = [f for f in freq if f > 0 and f % 2 == 0]
    if not odd or not even:
        return 0
    return max(odd) - min(even)


def fold_answer(check, got):
    return ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


# A random case built from per-letter counts over the
# first k letters (k in 2..8): 'a' gets an odd count
# 1..9, 'b' an even count 2..10, and every later letter
# a count in 0..9 (0 means absent), so an odd-frequency
# and an even-frequency character are always present,
# as the statement guarantees.
def random_string(seed):
    seed, r = next_random(seed)
    k = 2 + r % 7
    chars = []
    for i in range(k):
        seed, r = next_random(seed)
        if i == 0:
            count = 1 + 2 * (r % 5)
        elif i == 1:
            count = 2 + 2 * (r % 5)
        else:
            count = r % 10
        chars.append(chr(ord("a") + i) * count)
    return seed, "".join(chars)


def main():
    shown = [
        max_difference("aaaaabbc"),
        max_difference("abcabcab"),
        max_difference("aab"),
        max_difference("aaabbbcc"),
        max_difference("abbbcc"),
        max_difference("aaaaabb"),
        max_difference("abcdd"),
        max_difference("aabbccd"),
        max_difference("aaaaaaabbbbcc"),
        max_difference("zzy"),
        max_difference("abcdefghijklmnopqrstuvwxyz"),
        max_difference(""),
        max_difference("aaa"),
        max_difference("aabb"),
    ]
    print(" | ".join(str(v) for v in shown))
    # the big line: the constraint-maximum length 100 --
    # 51 'a's, 48 'b's and one 'c', so the largest odd
    # frequency is 51 and the smallest even one is 48.
    big = "a" * 51 + "b" * 48 + "c"
    print(f"big case: length 100, answer {max_difference(big)}")
    # 2000 random cases from the count construction above.
    seed = 3442
    check = 0
    for _ in range(2000):
        seed, s = random_string(seed)
        check = fold_answer(check, max_difference(s))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
