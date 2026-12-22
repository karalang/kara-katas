#!/usr/bin/env python3
# LeetCode #1794: Count Pairs of Equal Substrings With Minimum
# Difference -- Python mirror of the star arm: first-occurrence and
# last-occurrence tables of 26 slots, then count the letters
# attaining the minimum of first[c] - last[c]. The optimum
# quadruple is always a single character (see README).


def count_quadruples(first, second):
    first_at = [-1] * 26
    for i, ch in enumerate(first):
        slot = ord(ch) - 97
        if first_at[slot] < 0:
            first_at[slot] = i
    last_at = [-1] * 26
    for i, ch in enumerate(second):
        last_at[ord(ch) - 97] = i
    best = 0
    count = 0
    for slot in range(26):
        if first_at[slot] >= 0 and last_at[slot] >= 0:
            diff = first_at[slot] - last_at[slot]
            if count == 0 or diff < best:
                best = diff
                count = 1
            elif diff == best:
                count += 1
    return count


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(length, letters, seed):
    chars = []
    for _ in range(length):
        seed, r = next_random(seed)
        chars.append(chr(97 + r % letters))
    return seed, "".join(chars)


def main():
    shown = [
        str(count_quadruples("abcd", "bccda")),
        str(count_quadruples("ab", "cd")),
        str(count_quadruples("a", "a")),
        str(count_quadruples("aa", "aa")),
        str(count_quadruples("ab", "ab")),
        str(count_quadruples("ba", "ab")),
        str(count_quadruples("abc", "cba")),
    ]
    print(" | ".join(shown))
    seed = 1794
    seed, big_first = random_string(200000, 26, seed)
    seed, big_second = random_string(200000, 26, seed)
    print(f"200000 chars each: answer {count_quadruples(big_first, big_second)}")
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        seed, first = random_string(1 + r % 10, 4, seed)
        seed, r = next_random(seed)
        seed, second = random_string(1 + r % 10, 4, seed)
        check = (check * 131 + count_quadruples(first, second) + 2) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
