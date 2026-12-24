#!/usr/bin/env python3
# LeetCode #3517 bench -- Python: the star
# arm (counting sort over the 26 letters:
# half of each count in 'a'..'z' order,
# then the odd-count letter, then the half
# reversed) on 20 random palindromes of
# length 100000 (the constraint maximum)
# from the LCG (seed 3517): a left half of
# 50000 letters in a..z, mirrored. Each
# case counts 100000 letters, builds the
# 100000-letter answer and folds it into
# the checksum. Generation is inside the
# timed region. The checksum folds in each
# answer's length, then each letter as
# letter - 'a' + 1.


def smallest_palindrome(s):
    counts = [0] * 26
    for ch in s:
        counts[ord(ch) - 97] += 1
    half = []
    middle = ""
    for c in range(26):
        half.append(chr(97 + c) * (counts[c] // 2))
        if counts[c] % 2 == 1:
            middle = chr(97 + c)
    left = "".join(half)
    return left + middle + left[::-1]


def fold_check(check, got):
    check = (check * 131 + len(got)) % 1000000007
    for ch in got:
        check = (check * 131 + (ord(ch) - 97 + 1)) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3517
    check = 0
    for _case in range(20):
        left = []
        for _i in range(50000):
            seed, r = next_random(seed)
            left.append(chr(97 + r % 26))
        s = "".join(left) + "".join(reversed(left))
        check = fold_check(check, smallest_palindrome(s))
    print(f"20 random cases: checksum {check}")


if __name__ == "__main__":
    main()
