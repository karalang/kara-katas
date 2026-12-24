#!/usr/bin/env python3
# LeetCode #3541 bench -- Python: the star
# arm (one pass into a 26-slot count list,
# then the two class maxima) on 100000
# strings of length 100 generated in the
# loop from the LCG (seed 3541): each
# character advances seed = (seed *
# 1103515245 + 12345) % 2147483648 and
# takes the letter (seed // 65536) % 26.
# Generation is inside the timed region.
# The checksum folds in every answer as
# check = (check * 131 + got) % 1000000007.


def max_freq_sum(s):
    counts = [0] * 26
    for c in s:
        counts[ord(c) - 97] += 1
    vowel = 0
    consonant = 0
    for i in range(26):
        if i in (0, 4, 8, 14, 20):
            if counts[i] > vowel:
                vowel = counts[i]
        elif counts[i] > consonant:
            consonant = counts[i]
    return vowel + consonant


def main():
    seed = 3541
    check = 0
    for _i in range(100000):
        chars = []
        for _j in range(100):
            seed = (seed * 1103515245 + 12345) % 2147483648
            chars.append(chr(97 + (seed // 65536) % 26))
        s = "".join(chars)
        check = (check * 131 + max_freq_sum(s)) % 1000000007
    print(f"100000 strings: checksum {check}")


if __name__ == "__main__":
    main()
