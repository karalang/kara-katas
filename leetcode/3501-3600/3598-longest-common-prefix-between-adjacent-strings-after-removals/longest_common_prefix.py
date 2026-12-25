#!/usr/bin/env python3
# LeetCode #3598: Longest Common Prefix
# Between Adjacent Strings After Removals
# -- Python mirror of the star arm: prefix
# and suffix maxima of the adjacent LCPs,
# plus the bridge pair. Removing words[i]
# destroys the adjacent pairs either side
# of it, keeps every other adjacent pair,
# and creates at most one new pair, the
# bridge words[i - 1] / words[i + 1]; so
# answer[i] is the max of the best
# surviving pair to the left (a prefix
# maximum), the best to the right (a
# suffix maximum), and the bridge LCP.
# With n <= 2 every answer is 0. The
# output is byte-identical to the Kara
# arms.


def lcp_len(a, b):
    k = 0
    while k < len(a) and k < len(b) \
            and a[k] == b[k]:
        k += 1
    return k


def longest_common_prefix(words):
    n = len(words)
    if n <= 1:
        return [0] * n
    m = n - 1
    adj = [lcp_len(words[i], words[i + 1])
           for i in range(m)]
    pref = [0] * m
    cur = 0
    for i in range(m):
        cur = max(cur, adj[i])
        pref[i] = cur
    suff = [0] * m
    cur = 0
    for i in range(m - 1, -1, -1):
        cur = max(cur, adj[i])
        suff[i] = cur
    ans = [0] * n
    for i in range(n):
        best = 0
        if i >= 2:
            best = max(best, pref[i - 2])
        if i + 1 < m:
            best = max(best, suff[i + 1])
        if 0 < i < n - 1:
            best = max(best, lcp_len(
                words[i - 1], words[i + 1]))
        ans[i] = best
    return ans


def fold(check, ans):
    return (check * 131 + ans + 1) % 1000000007


def fold_vec(check, ans):
    check = fold(check, len(ans))
    for v in ans:
        check = fold(check, v)
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_words(rng):
    n = 1 + rng.next() % 9
    alpha = 2 + rng.next() % 3
    words = []
    for _ in range(n):
        length = 1 + rng.next() % 7
        w = "".join(chr(97 + rng.next() % alpha)
                    for _ in range(length))
        words.append(w)
    return words


def big_words():
    return ["a" * ((i * 7) % 13)
            + chr(98 + i % 3)
            + "c" * (i % 5)
            for i in range(400)]


def format_ans(ans):
    return "[" + " ".join(str(v) for v in ans) \
        + "]"


def main():
    cases = [
        ["jump", "run", "run", "jump", "run"],
        ["dog", "racer", "car"],
        ["a"],
        ["ab", "ac"],
        ["abc", "abd", "xyz"],
        ["abc", "xyz", "abd"],
        ["abcd", "abce", "abxy", "wxyz"],
        ["aaaa", "aaab", "aaac", "bbbb"],
        ["ab", "ab", "ab"],
        ["z", "za", "zb", "zc"],
        ["flower", "flow", "flight"],
        [],
    ]
    print(" ".join(format_ans(
        longest_common_prefix(c)) for c in cases))
    big = fold_vec(0, longest_common_prefix(
        big_words()))
    print(f"big case: checksum {big}")
    rng = Lcg(3598)
    check = 0
    for _ in range(1000):
        words = random_words(rng)
        check = fold_vec(check,
                         longest_common_prefix(words))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
