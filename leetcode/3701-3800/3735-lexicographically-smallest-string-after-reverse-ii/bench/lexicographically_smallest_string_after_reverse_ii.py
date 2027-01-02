# Bench for LeetCode #3735: the star
# arm on 200 cases generated in the
# loop, each a string of length 1000
# over 'a'..'z' from the LCG seeded
# 3735 (state = (state * 1103515245 +
# 12345) % 2147483648, draw = state /
# 65536), continuing across cases.
# Generation is inside the timed region
# for every implementation. The sink
# folds each answer string with fold_str
# (fold(check, len), then fold(acc, code)
# per character, fold(c, v) = (c * 131 +
# v) % 1000000007) and prints "200
# cases: checksum N".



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


def main():
    seed = 3735
    check = 0
    letters = "abcdefghijklmnopqrstuvwxyz"
    for _ in range(200):
        chars = []
        for _ in range(1000):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            chars.append(
                letters[seed // 65536 % 26])
        ans = lex_smallest("".join(chars))
        check = (check * 131
                 + len(ans)) % 1000000007
        for ch in ans:
            check = (check * 131
                     + ord(ch)) % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
