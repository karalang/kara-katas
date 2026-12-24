#!/usr/bin/env python3
# LeetCode #3442 bench -- Python: the star arm (fixed
# frequency table plus max-odd/min-even probes) on
# 200000 random strings
# from the LCG, built from per-letter counts over the
# first k letters (k in 2..8): 'a' odd 1..9, 'b' even
# 2..10, later letters 0..9 -- the harness generation
# scaled up, so both parities are always present. The
# checksum folds in each answer (which can be
# negative) as ((check * 131 + got) % 1000000007 +
# 1000000007) % 1000000007.


def max_difference(s):
    freq = [0] * 26
    for ch in s:
        freq[ord(ch) - 97] += 1
    odd = [f for f in freq if f % 2 == 1]
    even = [f for f in freq if f > 0 and f % 2 == 0]
    if not odd or not even:
        return 0
    return max(odd) - min(even)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3442
    check = 0
    for _ in range(200000):
        seed, r = next_random(seed)
        k = 2 + r % 7
        chars = []
        for i in range(k):
            seed, r = next_random(seed)
            if i == 0:
                count = 1 + 2 * (r % 5)
            elif i == 1:
                count = 2 + 2 * (r % 5)
            else:
                count = r % 10
            chars.append(chr(ord("a") + i) * count)
        got = max_difference("".join(chars))
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007
    print(f"200000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
