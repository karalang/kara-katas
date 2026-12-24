#!/usr/bin/env python3
# LeetCode #3485 bench -- Python: the star arm (count
# every prefix in a dict, keep the best and second-best
# counts and the argmax prefix per depth, answer each
# removal by checking depths from the top down) on 100
# random instances of n = 1000 words of length 10 over
# the first 4 letters from the LCG (seed 3485), k = 10.
# Generation is inside the timed region. The checksum
# folds in each answer element.


def longest_common_prefix(words, k):
    max_len = max((len(w) for w in words), default=0)
    counts = {}
    best = [0] * (max_len + 1)
    second = [0] * (max_len + 1)
    argmax = [""] * (max_len + 1)
    for w in words:
        for d in range(1, len(w) + 1):
            prefix = w[:d]
            c = counts.get(prefix, 0) + 1
            counts[prefix] = c
            if prefix == argmax[d]:
                best[d] = c
            elif c > best[d]:
                second[d] = best[d]
                best[d] = c
                argmax[d] = prefix
            elif c > second[d]:
                second[d] = c
    top = 0
    for d in range(1, max_len + 1):
        if best[d] >= k:
            top = d
    ans = []
    for w in words:
        here = 0
        for d in range(top, 0, -1):
            eff = best[d]
            if d <= len(w) and w.startswith(argmax[d]):
                eff = max(second[d], best[d] - 1)
            if eff >= k:
                here = d
                break
        ans.append(here)
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3485
    check = 0
    for _case in range(100):
        words = []
        for _i in range(1000):
            chars = []
            for _j in range(10):
                seed, r = next_random(seed)
                chars.append(chr(97 + r % 4))
            words.append("".join(chars))
        for x in longest_common_prefix(words, 10):
            check = (check * 131 + x) % 1000000007
    print(f"100 random cases: checksum {check}")


if __name__ == "__main__":
    main()
