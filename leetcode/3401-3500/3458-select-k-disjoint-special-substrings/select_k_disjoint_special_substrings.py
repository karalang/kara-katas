#!/usr/bin/env python3
# LeetCode #3458: Select K Disjoint Special Substrings --
# Python mirror of the star arm: for each letter's first
# occurrence, expand the right end to cover the last
# occurrence of every letter met (rejecting the start if a
# met letter first occurs before it) to get the shortest
# special substring starting there, then greedily take the
# candidates in order of right end. The whole string is
# excluded as a candidate.


def max_substring_length(s, k):
    n = len(s)
    first = [n] * 26
    last = [-1] * 26
    for i, ch in enumerate(s):
        c = ord(ch) - ord("a")
        if i < first[c]:
            first[c] = i
        last[c] = i
    candidates = []
    for c in range(26):
        if last[c] < 0:
            continue
        i = first[c]
        r = last[c]
        j = i
        ok = True
        while j <= r:
            d = ord(s[j]) - ord("a")
            if first[d] < i:
                ok = False
                break
            if last[d] > r:
                r = last[d]
            j += 1
        if ok and not (i == 0 and r == n - 1):
            candidates.append((r, i))
    candidates.sort()
    count = 0
    prev_end = -1
    for r, i in candidates:
        if i > prev_end:
            count += 1
            prev_end = r
    return count >= k


def fold_check(check, got):
    return (check * 131 + (1 if got else 0)) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n, m):
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append(chr(ord("a") + r % m))
    return seed, "".join(chars)


def main():
    shown = [
        max_substring_length("abcdbaefab", 2),
        max_substring_length("cdefdc", 3),
        max_substring_length("abeabe", 0),
        max_substring_length("cdefdc", 2),
        max_substring_length("abcdbaefab", 3),
        max_substring_length("ab", 1),
        max_substring_length("ab", 2),
        max_substring_length("aa", 1),
        max_substring_length("aa", 0),
        max_substring_length("abc", 3),
        max_substring_length("abca", 2),
        max_substring_length("abca", 3),
        max_substring_length("aaaa", 1),
        max_substring_length("ababa", 1),
        max_substring_length("aabbaa", 3),
        max_substring_length("aabbaa", 4),
        max_substring_length("zyx", 3),
    ]
    print(" ".join(str(x).lower() for x in shown))
    # the big line: "abcd" repeated 12499 times plus "zzzz"
    # (50000 letters, the constraint maximum) at k = 2 -- the
    # whole "abcd" stretch and the "zzzz" block are the two
    # disjoint special substrings.
    print(f"big case: {str(max_substring_length('abcd' * 12499 + 'zzzz', 2)).lower()}")
    # 2000 random cases: 2..60 letters over the first 1..6
    # letters of the alphabet, k in 0..6.
    seed = 3458
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 59
        seed, r = next_random(seed)
        m = 1 + r % 6
        seed, r = next_random(seed)
        k = r % 7
        seed, s = random_string(seed, n, m)
        check = fold_check(check, max_substring_length(s, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
