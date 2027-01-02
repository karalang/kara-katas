# LeetCode #3735: Lexicographically
# Smallest String After Reverse II --
# the star arm mirrored in Python. With
# t the reverse of s, reversing the
# first k gives t[n-k:] + s[k:] and
# reversing the last k (p = n - k) gives
# s[:p] + t[:n-p]; a 64-bit polynomial
# rolling hash (base 131, masked to 64
# bits) over s and t hashes any
# candidate prefix in O(1), binary
# search on the longest common prefix
# compares two candidates in O(log n),
# and all 2n candidates are scanned
# against the best so far without
# building any of them. The output is
# byte-identical to the Kara arms.

MASK = (1 << 64) - 1


def lex_smallest(s):
    n = len(s)
    if n == 0:
        return ""
    t = s[::-1]

    def hash_prefix(x):
        pref = [0]
        for ch in x:
            pref.append((pref[-1] * 131
                         + ord(ch) - 96) & MASK)
        return pref

    spref = hash_prefix(s)
    tpref = hash_prefix(t)
    pow131 = [1]
    for _ in range(n):
        pow131.append(pow131[-1] * 131 & MASK)

    def seg_hash(src, start, length):
        pref = spref if src == 0 else tpref
        return (pref[start + length]
                - pref[start]
                * pow131[length]) & MASK

    def segments(kind, param):
        if kind == 0:
            return (1, n - param, param,
                    0, param, n - param)
        return (0, 0, param, 1, 0, n - param)

    def cand_hash(kind, param, total):
        seg = segments(kind, param)
        if total <= seg[2]:
            return seg_hash(seg[0], seg[1],
                            total)
        return (seg_hash(seg[0], seg[1], seg[2])
                * pow131[total - seg[2]]
                + seg_hash(seg[3], seg[4],
                           total - seg[2])) & MASK

    def cand_char(kind, param, pos):
        seg = segments(kind, param)
        if pos < seg[2]:
            src = s if seg[0] == 0 else t
            return src[seg[1] + pos]
        src = s if seg[3] == 0 else t
        return src[seg[4] + pos - seg[2]]

    def cand_less(kind, param,
                  best_kind, best_param):
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if (cand_hash(kind, param, mid)
                    == cand_hash(best_kind,
                                 best_param, mid)):
                lo = mid
            else:
                hi = mid - 1
        return (lo < n
                and cand_char(kind, param, lo)
                < cand_char(best_kind,
                            best_param, lo))

    best_kind, best_param = 0, 1
    for k in range(1, n + 1):
        if cand_less(0, k, best_kind, best_param):
            best_kind, best_param = 0, k
    for p in range(n):
        if cand_less(1, p, best_kind, best_param):
            best_kind, best_param = 1, p
    seg = segments(best_kind, best_param)
    first = s if seg[0] == 0 else t
    second = s if seg[3] == 0 else t
    return (first[seg[1]:seg[1] + seg[2]]
            + second[seg[4]:seg[4] + seg[5]])


def fold(check, val):
    return (check * 131 + val) % 1000000007


def fold_str(check, s):
    acc = fold(check, len(s))
    for ch in s:
        acc = fold(acc, ord(ch))
    return acc


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_string(length, alpha, rng):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return "".join(
        letters[rng.next() % alpha]
        for _ in range(length))


def main():
    cases = ["dcab", "abba", "zxy", "a", "z",
             "ba", "ab", "cba", "aab", "baa",
             "bca", "acb", "baaab", "abca",
             "banana", "racecar", "abcdef",
             "fedcba", "aaabaaa", "zyxwv",
             "aazz", "zaza", "mississippi", ""]
    print("|".join(lex_smallest(c)
                   for c in cases))
    rng = Lcg(3735)
    big = 0
    for _ in range(200):
        s = gen_string(60, 3, rng)
        big = fold_str(big, lex_smallest(s))
    print(f"big case: checksum {big}")
    rng = Lcg(3735)
    check = 0
    for _ in range(1000):
        length = 1 + rng.next() % 12
        s = gen_string(length, 4, rng)
        check = fold_str(check, lex_smallest(s))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
