#!/usr/bin/env python3
# LeetCode #3458 bench -- Python: the star arm (candidate
# intervals from each letter's first occurrence, expanded
# to cover the last occurrence of every letter met, then
# greedy by right end) on 2000 random block strings from
# the LCG: 4..8 blocks, each 800..1400 copies of one letter
# drawn from a..f, k in 1..4 -- repeated block letters are
# what make some blocks special and others not. The
# checksum folds in each answer.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3458
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        blocks = 4 + r % 5
        seed, r = next_random(seed)
        k = 1 + r % 4
        parts = []
        for _b in range(blocks):
            seed, r = next_random(seed)
            letter = chr(ord("a") + r % 6)
            seed, r = next_random(seed)
            parts.append(letter * (800 + r % 601))
        s = "".join(parts)
        check = (check * 131 + (1 if max_substring_length(s, k) else 0)) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
