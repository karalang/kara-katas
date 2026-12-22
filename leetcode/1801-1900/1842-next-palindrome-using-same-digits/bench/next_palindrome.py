#!/usr/bin/env python3
# LeetCode #1842 bench -- Python: the star arm (next permutation of the
# first half, mirrored) on 20000 rounds of a 1000-digit palindrome
# whose half is 500 digits drawn from the LCG, the first nonzero.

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


def main():
    seed = 1842
    check = 0
    for _ in range(20000):
        half = []
        seed = (seed * 1103515245 + 12345) % 2147483648
        half.append(chr(ord("1") + (seed // 65536) % 9))
        for _ in range(1, 500):
            seed = (seed * 1103515245 + 12345) % 2147483648
            half.append(chr(ord("0") + (seed // 65536) % 10))
        num = "".join(half) + "".join(reversed(half))
        got = next_palindrome(num)
        check = (check * 131 + len(got)) % 1000000007
        for ch in got:
            check = (check * 131 + ord(ch)) % 1000000007
    print(f"20000 rounds of 1000 digits: checksum {check}")


if __name__ == "__main__":
    main()
