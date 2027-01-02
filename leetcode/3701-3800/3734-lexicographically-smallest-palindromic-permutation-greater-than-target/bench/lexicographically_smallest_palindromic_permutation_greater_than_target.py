# Bench for LeetCode #3734: the star
# arm on 2000 cases generated in the
# loop, each an s built as a drawn half
# of 150 letters over 'a'..'z' plus its
# reverse (length 300, always
# palindromic-permutable, so the arm
# does its full match/pivot work rather
# than exiting on odd counts) and then a
# target of 300 letters over 'a'..'z',
# from the LCG seeded 3734 (state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536),
# continuing across cases. Generation
# is inside the timed region for every
# implementation. The sink folds each
# answer string with fold_str
# (fold(check, len), then fold(acc, code)
# per character, fold(c, v) = (c * 131 +
# v) % 1000000007) and prints "2000
# cases: checksum N".



def smallest_palindromic_permutation_greater(s, target):
    counts = [0] * 26
    for ch in s:
        counts[ord(ch) - 97] += 1
    odd = [c for c in range(26)
           if counts[c] % 2 == 1]
    if len(odd) > 1:
        return ""
    mid = chr(97 + odd[0]) if odd else ""
    half = [counts[c] // 2 for c in range(26)]
    m = len(s) // 2
    pref = target[:m]
    pref_counts = [0] * 26
    for ch in pref:
        pref_counts[ord(ch) - 97] += 1
    if pref_counts == half:
        cand = pref + mid + pref[::-1]
        if cand > target:
            return cand
    rest = half[:]
    best_pos = -1
    best_char = 0
    for i, ch in enumerate(pref):
        t = ord(ch) - 97
        c = t + 1
        while c < 26 and rest[c] == 0:
            c += 1
        if c < 26:
            best_pos = i
            best_char = c
        if rest[t] == 0:
            break
        rest[t] -= 1
    if best_pos < 0:
        return ""
    suffix = half[:]
    for ch in pref[:best_pos]:
        suffix[ord(ch) - 97] -= 1
    suffix[best_char] -= 1
    out = [pref[:best_pos],
           chr(97 + best_char)]
    for c in range(26):
        out.append(chr(97 + c) * suffix[c])
    h = "".join(out)
    return h + mid + h[::-1]

def main():
    seed = 3734
    check = 0
    letters = "abcdefghijklmnopqrstuvwxyz"
    for _ in range(2000):
        pair = []
        for length in (150, 300):
            chars = []
            for _ in range(length):
                seed = (seed * 1103515245
                        + 12345) % 2147483648
                chars.append(
                    letters[seed // 65536 % 26])
            pair.append("".join(chars))
        s = pair[0] + pair[0][::-1]
        ans = smallest_palindromic_permutation_greater(s, pair[1])
        check = (check * 131
                 + len(ans)) % 1000000007
        for ch in ans:
            check = (check * 131
                     + ord(ch)) % 1000000007
    print(f"2000 cases: checksum {check}")


if __name__ == "__main__":
    main()
