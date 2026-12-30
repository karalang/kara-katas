# Bench for LeetCode #3720: the star
# arm on 2000 cases generated in the
# loop, each an s and then a target of
# 300 letters over 'a'..'z' from the LCG
# seeded 3720 (state = (state *
# 1103515245 + 12345) % 2147483648, draw
# = state // 65536), continuing across
# cases. Each case walks the equal
# prefix keeping letter counts and the
# last feasible pivot, then emits the
# pivot answer; generation is inside the
# timed region for every implementation.
# The sink folds each answer string with
# fold_str (fold(check, len), then
# fold(acc, code) per character, fold(c,
# v) = (c * 131 + v) % 1000000007) and
# prints "2000 cases: checksum N".



def smallest_permutation_greater(s, target):
    counts = [0] * 26
    for ch in s:
        counts[ord(ch) - 97] += 1
    best_pos = -1
    best_char = 0
    for i, ch in enumerate(target):
        t = ord(ch) - 97
        c = t + 1
        while c < 26 and counts[c] == 0:
            c += 1
        if c < 26:
            best_pos = i
            best_char = c
        if counts[t] == 0:
            break
        counts[t] -= 1
    if best_pos < 0:
        return ""
    rest = [0] * 26
    for ch in s:
        rest[ord(ch) - 97] += 1
    for ch in target[:best_pos]:
        rest[ord(ch) - 97] -= 1
    rest[best_char] -= 1
    out = [target[:best_pos],
           chr(97 + best_char)]
    for c in range(26):
        out.append(chr(97 + c) * rest[c])
    return "".join(out)


def main():
    seed = 3720
    check = 0
    letters = "abcdefghijklmnopqrstuvwxyz"
    for _ in range(2000):
        pair = []
        for _side in range(2):
            chars = []
            for _ in range(300):
                seed = (seed * 1103515245
                        + 12345) % 2147483648
                chars.append(
                    letters[seed // 65536 % 26])
            pair.append("".join(chars))
        ans = smallest_permutation_greater(
            pair[0], pair[1])
        check = (check * 131
                 + len(ans)) % 1000000007
        for ch in ans:
            check = (check * 131
                     + ord(ch)) % 1000000007
    print(f"2000 cases: checksum {check}")


if __name__ == "__main__":
    main()
