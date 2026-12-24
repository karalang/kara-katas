#!/usr/bin/env python3
# LeetCode #3472 bench -- Python: the star arm
# (minimum operations for every length in every
# interval, three rolling layers as lists of rows)
# on 16 random strings of n = 200 (the constraint
# maximum) from the LCG, letters in a..z, at
# k = 100 -- below the 13 * 100 = 1300 saturation
# point, so no call takes the whole-string shortcut
# and every call sweeps the full interval-by-length
# table. The checksum folds in each answer.


def longest_palindromic_subsequence(s, k):
    codes = [ord(c) - ord("a") for c in s]
    n = len(codes)
    if n <= 1:
        return n
    if k >= 13 * (n // 2):
        return n
    inf = 1000000000
    prev2 = [[0] + [inf] * n for _ in range(n)]
    prev1 = [[0, 0] + [inf] * (n - 1) for _ in range(n)]
    for length in range(2, n + 1):
        cur = [[inf] * (n + 1) for _ in range(n)]
        for i in range(n - length + 1):
            j = i + length - 1
            d = abs(codes[i] - codes[j])
            pair = min(d, 26 - d)
            row = cur[i]
            row[0] = 0
            row[1] = 0
            skip_right = prev1[i]
            skip_left = prev1[i + 1]
            inner = prev2[i + 1]
            for l in range(2, length + 1):
                best = skip_right[l]
                if skip_left[l] < best:
                    best = skip_left[l]
                paired = inner[l - 2] + pair
                if paired < best:
                    best = paired
                row[l] = best
        prev2 = prev1
        prev1 = cur
    ans = 0
    for l in range(n + 1):
        if prev1[0][l] <= k:
            ans = l
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3472
    check = 0
    for _c in range(16):
        letters = []
        for _i in range(200):
            seed, r = next_random(seed)
            letters.append(chr(ord("a") + r % 26))
        s = "".join(letters)
        check = (check * 131
                 + longest_palindromic_subsequence(s, 100)) % 1000000007
    print(f"16 random cases: checksum {check}")


if __name__ == "__main__":
    main()
