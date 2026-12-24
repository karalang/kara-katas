#!/usr/bin/env python3
# LeetCode #1910: Remove All Occurrences of a Substring --
# Python mirror of the star arm: read `s` onto a stack of chars, and
# whenever the stack's suffix equals `part`, truncate it away.


def remove_occurrences(s, part):
    p = list(part)
    stack = []
    for c in s:
        stack.append(c)
        if len(stack) >= len(p) and stack[len(stack) - len(p):] == p:
            del stack[len(stack) - len(p):]
    return "".join(stack)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n):
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append(chr(ord("a") + r % 3))
    return seed, "".join(chars)


def fold(check, result):
    for c in result:
        check = (check * 131 + ord(c)) % 1000000007
    return check


def main():
    shown = [
        remove_occurrences("daabcbaabcbc", "abc"),
        remove_occurrences("axxxxyyyyb", "xy"),
        remove_occurrences("aaaa", "aa"),
        remove_occurrences("ababa", "aba"),
        remove_occurrences("xyz", "q"),
        remove_occurrences("aaa", "a"),
        remove_occurrences("abcabc", "abc"),
    ]
    print(" ".join(f"[{x}]" for x in shown))
    seed = 1910
    seed, big = random_string(seed, 100000)
    got = remove_occurrences(big, "abc")
    print(f"100000 chars: length {len(got)}, checksum {fold(0, got)}")
    parts = ["abc", "ab", "aa", "bc", "aab"]
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 30
        seed, s = random_string(seed, n)
        seed, r = next_random(seed)
        part = parts[r % 5]
        got = remove_occurrences(s, part)
        total += len(got)
        check = fold(check, got)
    print(f"2000 random cases: total length {total}, checksum {check}")


if __name__ == "__main__":
    main()
