#!/usr/bin/env python3
# LeetCode #3571 bench -- Python: the
# star arm (KMP automaton overlap in
# both directions, containment first)
# on 20000 pairs of length-100 strings
# over a 4-letter alphabet, generated
# in the loop from the LCG (seed 3571,
# continuing across pairs): s1's 100
# letters, then s2's, each 'a' plus a
# draw modulo 4. Generation is inside
# the timed region for every
# implementation. The checksum folds
# in every result as its length, then
# each letter's character code, every
# step folding as check = (check * 131
# + got) % 1000000007.


def kmp_overlap(text, pat):
    m = len(pat)
    pi = [0] * m
    k = 0
    for i in range(1, m):
        while k > 0 and pat[i] != pat[k]:
            k = pi[k - 1]
        if pat[i] == pat[k]:
            k += 1
        pi[i] = k
    state = 0
    for c in text:
        while state > 0 and c != pat[state]:
            state = pi[state - 1]
        if c == pat[state]:
            state += 1
        if state == m:
            state = pi[state - 1]
    return state


def shortest_superstring(s1, s2):
    if s2 in s1 or s1 in s2:
        return s1 if len(s1) >= len(s2) else s2
    o12 = kmp_overlap(s1, s2)
    o21 = kmp_overlap(s2, s1)
    if o12 >= o21:
        return s1 + s2[o12:]
    return s2 + s1[o21:]


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def main():
    seed = 3571
    check = 0
    for _case in range(20000):
        chars = []
        for _i in range(200):
            seed = (seed * 1103515245 + 12345) % 2147483648
            chars.append(chr(97 + (seed // 65536) % 4))
        s1 = "".join(chars[:100])
        s2 = "".join(chars[100:])
        got = shortest_superstring(s1, s2)
        check = fold_check(check, len(got))
        for c in got:
            check = fold_check(check, ord(c))
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
