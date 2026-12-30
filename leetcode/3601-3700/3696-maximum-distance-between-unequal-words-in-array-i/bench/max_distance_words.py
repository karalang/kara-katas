#!/usr/bin/env python3
# Bench for LeetCode #3696: the star arm on
# 20000 cases generated in the loop. The LCG
# seeded 3696 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536 --
# continues across cases, and each case is an
# array of 100 words, the secondary constraint
# ceiling, each word "b" when the draw is a
# multiple of 8 and "a" otherwise, so about
# twelve words in a hundred are "b", the
# endpoints usually match, and the answer
# shrinks in from 100 by the run of "a"s at the
# nearer end (answers run from 57 to 100, with
# 4357 of the 20000 answering the full 100).
# Each case runs the two endpoint scans --
# first index differing from the last word,
# last index differing from the first -- and
# takes the wider span; generation is inside
# the timed region for every implementation.
# The sink folds each answer with
# fold(check, ans), where fold(check, v) =
# (check * 131 + v) % 1000000007, and prints
# "20000 cases: checksum N".


def max_distance_words(words):
    n = len(words)
    if n < 2:
        return 0
    best = 0
    for i in range(n):
        if words[i] != words[n - 1]:
            best = n - i
            break
    for j in range(n - 1, -1, -1):
        if words[j] != words[0]:
            best = max(best, j + 1)
            break
    return best


def main():
    state = 3696
    check = 0
    for _case in range(20000):
        words = []
        for _i in range(100):
            state = (state * 1103515245
                     + 12345) % 2147483648
            if (state // 65536) % 8 == 0:
                words.append("b")
            else:
                words.append("a")
        ans = max_distance_words(words)
        check = (check * 131 + ans) % 1000000007
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
