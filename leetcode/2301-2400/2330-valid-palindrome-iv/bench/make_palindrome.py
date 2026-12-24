#!/usr/bin/env python3
# LeetCode #2330 bench -- Python: the star arm (two pointers
# counting mismatched mirror pairs, stopping at the third) on
# 100000 random cases from the LCG: length 1..48 over `abcd`.


def make_palindrome(s):
    bad = 0
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]:
            bad += 1
            if bad > 2:
                return False
        i += 1
        j -= 1
    return True


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    letters = "abcd"
    seed = 2330
    check = 0
    for _ in range(100000):
        seed, r = next_random(seed)
        n = 1 + r % 48
        chars = []
        for _ in range(n):
            seed, r = next_random(seed)
            chars.append(letters[r % 4])
        got = int(make_palindrome("".join(chars)))
        check = (check * 131 + got) % 1000000007
    print(f"100000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
