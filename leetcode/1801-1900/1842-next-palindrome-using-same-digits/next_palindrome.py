#!/usr/bin/env python3
# LeetCode #1842: Next Palindrome Using Same Digits -- Python mirror of
# the ★ arm: the next permutation of the first half's digits, mirrored.

def next_palindrome(num):
    h = len(num) // 2
    half = list(num[:h])
    i = h - 2
    while i >= 0 and half[i] >= half[i + 1]:
        i -= 1
    if i < 0:
        return ""
    j = h - 1
    while half[j] <= half[i]:
        j -= 1
    half[i], half[j] = half[j], half[i]
    half[i + 1:] = reversed(half[i + 1:])
    middle = num[h] if len(num) % 2 == 1 else ""
    return "".join(half) + middle + "".join(reversed(half))


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def hashed(s):
    h = 0
    for ch in s:
        h = (h * 131 + ord(ch)) % 1000000007
    return h


def drawn(seed):
    seed, r = next_random(seed)
    h = 1 + r % 6
    half = ""
    for _ in range(h):
        seed, r = next_random(seed)
        half += chr(ord("1") + r % 2)
    num = half
    seed, r = next_random(seed)
    if r % 2 == 1:
        seed, r = next_random(seed)
        num += chr(ord("1") + r % 2)
    return num + half[::-1], seed


def main():
    shown = [
        next_palindrome("1221"),
        next_palindrome("32123"),
        next_palindrome("45544554"),
        next_palindrome("2"),
        next_palindrome("12321"),
        next_palindrome("1001"),
    ]
    print(" ".join(f'"{s}"' for s in shown))
    big = "1" * 49999 + "22" + "1" * 49999
    answer = next_palindrome(big)
    print(f"100000 digits: length {len(answer)}, checksum {hashed(answer)}")
    seed = 1842
    check = 0
    found = 0
    for _ in range(2000):
        num, seed = drawn(seed)
        got = next_palindrome(num)
        if got:
            found += 1
        check = (check * 131 + hashed(got)) % 1000000007
    print(f"2000 random cases: {found} with a next palindrome, checksum {check}")


if __name__ == "__main__":
    main()
