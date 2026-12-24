#!/usr/bin/env python3
# LeetCode #3460 bench -- Python: the star arm (two
# pointers, one skip: matching letters advance both, the
# first mismatch spends the one removal on s[i], a second
# mismatch ends the prefix) on 500 random cases from the
# LCG: t is 6..10 blocks of 2000..4000 copies of one
# letter drawn from a..d, and s is t with one extra
# letter from a..d inserted at a random position, so the
# scan runs the full length of both strings. The checksum
# folds in each answer.


def longest_common_prefix(s, t):
    n = len(s)
    m = len(t)
    i = 0
    j = 0
    removed = False
    while i < n and j < m:
        if s[i] == t[j]:
            i += 1
            j += 1
        elif removed:
            break
        else:
            removed = True
            i += 1
    return j


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3460
    check = 0
    for _ in range(500):
        seed, r = next_random(seed)
        blocks = 6 + r % 5
        parts = []
        for _b in range(blocks):
            seed, r = next_random(seed)
            letter = chr(ord("a") + r % 4)
            seed, r = next_random(seed)
            parts.append(letter * (2000 + r % 2001))
        t = "".join(parts)
        seed, r = next_random(seed)
        pos = r % (len(t) + 1)
        seed, r = next_random(seed)
        ins = chr(ord("a") + r % 4)
        s = t[:pos] + ins + t[pos:]
        check = (check * 131 + longest_common_prefix(s, t)) % 1000000007
    print(f"500 random cases: checksum {check}")


if __name__ == "__main__":
    main()
