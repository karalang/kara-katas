#!/usr/bin/env python3
# LeetCode #3485: Longest Common Prefix of K Strings
# After Removal -- Python mirror of the star arm: count
# every prefix in a dict, keep the best and second-best
# counts and the argmax prefix per depth, then answer
# each removal by checking depths from the top down,
# dropping the best count when the removed word carries
# the argmax prefix.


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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_word(seed, length, alpha):
    chars = []
    for _j in range(length):
        seed, r = next_random(seed)
        chars.append(chr(97 + r % alpha))
    return seed, "".join(chars)


def main():
    shown = []
    shown += longest_common_prefix(["jump", "run", "run", "jump", "run"], 2)
    shown += longest_common_prefix(["dog", "racer", "car"], 2)
    shown += longest_common_prefix(["abc", "a", "ab"], 1)
    shown += longest_common_prefix(["ab", "ac", "ad"], 3)
    shown += longest_common_prefix(["hello"], 1)
    shown += longest_common_prefix(["run", "run", "jump"], 2)
    shown += longest_common_prefix(["app", "apple", "apply"], 2)
    shown += longest_common_prefix(["aaa", "aaa", "aaa"], 2)
    shown += longest_common_prefix(["abc", "def", "ghi"], 2)
    shown += longest_common_prefix(["ab", "ab", "ac"], 2)
    shown += longest_common_prefix(["abcd", "abcd", "a"], 1)
    shown += longest_common_prefix(["a", "a"], 2)
    shown += longest_common_prefix(["a", "a", "b"], 2)
    shown += longest_common_prefix(["prefixa", "prefixb", "prefixc", "other"], 3)
    shown += longest_common_prefix(["prefixa", "prefixb", "prefixc", "other"], 2)
    shown += longest_common_prefix(["abc", "abd", "xyz", "xyw"], 2)
    shown += longest_common_prefix(["a"], 1)
    shown += longest_common_prefix(["ab", "a"], 2)
    print(" ".join(str(x) for x in shown))
    # the big line: 120 words of length 12 over the
    # first 4 letters from the LCG (seed 1234567), k = 4,
    # sized so the brute arm's removal-by-removal pairwise
    # scan still finishes; the star and solution arms are
    # linear in the total length at the constraint
    # maximum. The checksum folds in each answer element.
    seed = 1234567
    words = []
    for _i in range(120):
        seed, w = random_word(seed, 12, 4)
        words.append(w)
    check = 0
    for x in longest_common_prefix(words, 4):
        check = fold_check(check, x)
    print(f"big case: checksum {check}")
    # 1000 random cases from the LCG (seed 3485), within
    # the constraints: n in 1..12, k in 1..n drawn next,
    # then each word of length 1..6 over 'abc' -- a small
    # alphabet so shared prefixes, duplicates and the
    # k = 1 and k = n edges are all common. The checksum
    # folds in each answer element.
    seed = 3485
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, r = next_random(seed)
        k = 1 + r % n
        words = []
        for _i in range(n):
            seed, r = next_random(seed)
            length = 1 + r % 6
            seed, w = random_word(seed, length, 3)
            words.append(w)
        for x in longest_common_prefix(words, k):
            check = fold_check(check, x)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
