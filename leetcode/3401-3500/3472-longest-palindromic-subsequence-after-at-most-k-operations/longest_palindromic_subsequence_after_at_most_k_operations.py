#!/usr/bin/env python3
# LeetCode #3472: Longest Palindromic Subsequence
# After at Most K Operations -- Python mirror of the
# star arm: minimum operations for every length in
# every interval, bottom-up by interval length with
# three rolling layers (here a list of rows per
# layer, where the Kara arm stores each layer flat).


def longest_palindromic_subsequence(s, k):
    codes = [ord(c) - ord("a") for c in s]
    n = len(codes)
    if n <= 1:
        return n
    if k >= 13 * (n // 2):
        return n
    inf = 1000000000
    # the empty-interval layer (length 0) and the
    # singleton layer (length 1)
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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        longest_palindromic_subsequence("abced", 2),
        longest_palindromic_subsequence("aaazzz", 4),
        longest_palindromic_subsequence("a", 1),
        longest_palindromic_subsequence("z", 1),
        longest_palindromic_subsequence("az", 1),
        longest_palindromic_subsequence("an", 1),
        longest_palindromic_subsequence("an", 13),
        longest_palindromic_subsequence("ab", 1),
        longest_palindromic_subsequence("abc", 1),
        longest_palindromic_subsequence("abc", 2),
        longest_palindromic_subsequence("abca", 1),
        longest_palindromic_subsequence("aaaa", 1),
        longest_palindromic_subsequence("abcd", 1),
        longest_palindromic_subsequence("abcd", 3),
        longest_palindromic_subsequence("abcd", 6),
        longest_palindromic_subsequence("zyx", 1),
        longest_palindromic_subsequence("zyx", 2),
        longest_palindromic_subsequence("racecar", 1),
        longest_palindromic_subsequence("abccbx", 1),
        longest_palindromic_subsequence("abccbx", 2),
        longest_palindromic_subsequence("azby", 2),
        longest_palindromic_subsequence("azby", 4),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 200 (the constraint maximum),
    # s[i] = 'a' + (i * 7 + 3) % 26, k = 100.
    big = "".join(chr(ord("a") + (i * 7 + 3) % 26) for i in range(200))
    print(f"big case: {longest_palindromic_subsequence(big, 100)}")
    # 300 random cases from the LCG, within the
    # constraints: n in 1..40, k in 1..40, letters in
    # a..z, drawn in that order.
    seed = 3472
    check = 0
    for _ in range(300):
        seed, r = next_random(seed)
        n = 1 + r % 40
        seed, r = next_random(seed)
        k = 1 + r % 40
        letters = []
        for _i in range(n):
            seed, r = next_random(seed)
            letters.append(chr(ord("a") + r % 26))
        s = "".join(letters)
        check = fold_check(check, longest_palindromic_subsequence(s, k))
    print(f"300 random cases: checksum {check}")


if __name__ == "__main__":
    main()
