#!/usr/bin/env python3
# Bench for LeetCode #3692: the star arm on
# 20000 cases generated in the loop. The LCG
# seeded 3692 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536 --
# continues across cases, and each case is a
# string of 100 lowercase letters, the
# constraint ceiling, each letter 'a' +
# draw % 26 after one LCG step, so each of
# the 26 letters occurs about 4 times and the
# majority group runs from 4 to 14 distinct
# characters, about 7 on average. Each case
# counts its letters into the 26-slot table,
# builds the group-size table, picks the
# majority group (most distinct, ties toward
# larger k) and collects it sorted;
# generation is inside the timed region for
# every implementation. The sink folds each
# result as fold(check, result length) then
# fold(check, char code) per character, where
# fold(check, v) = (check * 131 + v) %
# 1000000007, and prints "20000 cases:
# checksum N".


def majority_freq(s):
    n = len(s)
    if n == 0:
        return ""
    counts = [0] * 26
    other = {}
    for c in s:
        idx = ord(c) - 97
        if 0 <= idx < 26:
            counts[idx] += 1
        else:
            other[c] = other.get(c, 0) + 1
    groups = [0] * (n + 1)
    for i in range(26):
        if counts[i] > 0:
            groups[counts[i]] += 1
    for copies in other.values():
        groups[copies] += 1
    best_k = 0
    best_size = 0
    for k in range(1, len(groups)):
        if groups[k] > best_size or (
                groups[k] == best_size
                and groups[k] > 0):
            best_size = groups[k]
            best_k = k
    picked = [chr(97 + i) for i in range(26)
              if counts[i] == best_k]
    picked += [c for c, copies
               in other.items()
               if copies == best_k]
    return "".join(sorted(picked))


def main():
    state = 3692
    check = 0
    for _case in range(20000):
        cs = []
        for _i in range(100):
            state = (state * 1103515245
                     + 12345) % 2147483648
            cs.append(chr(
                97 + (state // 65536) % 26))
        ans = majority_freq("".join(cs))
        check = (check * 131 + len(ans)) \
            % 1000000007
        for c in ans:
            check = (check * 131 + ord(c)) \
                % 1000000007
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
