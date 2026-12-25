#!/usr/bin/env python3
# LeetCode #3571: Find the Shortest
# Superstring II -- Python mirror of
# the star arm: KMP automaton overlap
# in both directions. Containment
# returns the longer string (s1 when
# equal); otherwise the shorter merge
# wins, a tie going to the s1-first
# merge -- the canonical choice every
# arm makes. Output is byte-identical
# to the Kara arms.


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


def fold_str(check, got):
    check = fold_check(check, len(got))
    for c in got:
        check = fold_check(check, ord(c))
    return check


def make_pattern(kind, n):
    out = []
    for i in range(n):
        if kind == 0:
            v = i % 26
        elif kind == 1:
            v = 25 - i % 26
        elif kind == 2:
            v = 0
        elif kind == 3:
            v = 0 if i % 2 == 0 else 25
        else:
            v = (2 * i) % 26
        out.append(chr(97 + v))
    return "".join(out)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_pair(seed):
    seed, draw = next_random(seed)
    n = 1 + draw % 12
    seed, draw = next_random(seed)
    m = 1 + draw % 12
    seed, draw = next_random(seed)
    alpha = [2, 3, 4, 26][draw % 4]
    s1 = []
    for _i in range(n):
        seed, draw = next_random(seed)
        s1.append(chr(97 + draw % alpha))
    s2 = []
    for _i in range(m):
        seed, draw = next_random(seed)
        s2.append(chr(97 + draw % alpha))
    return seed, "".join(s1), "".join(s2)


def main():
    cases = [('aba', 'bab'), ('aa', 'aaa'), ('a', 'a'), ('a', 'b'), ('b', 'a'), ('abc', 'bcd'), ('bcd', 'abc'), ('aaaa', 'aa'), ('aa', 'aaaa'), ('abc', 'abc'), ('abcd', 'bc'), ('bc', 'abcd'), ('xyz', 'abc'), ('abc', 'xyz'), ('abab', 'baba'), ('aab', 'aa'), ('aa', 'aab'), ('abcab', 'cabx'), ('z', 'za'), ('za', 'z'), ('aaaaab', 'aaab'), ('abcde', 'cdefg'), ('cdefg', 'abcde'), ('ab', 'ba'), ('ba', 'ab'), ('aaaa', 'aaaa')]
    shown = [shortest_superstring(a, b) for a, b in cases]
    print(" ".join(shown))
    small = []
    for length in range(1, 6):
        for mask in range(2 ** length):
            small.append("".join(
                chr(97 + (mask // (1 << i)) % 2)
                for i in range(length)))
    big = 0
    for a in small:
        for b in small:
            big = fold_str(big, shortest_superstring(a, b))
    for a in range(5):
        for b in range(5):
            big = fold_str(big, shortest_superstring(
                make_pattern(a, 40), make_pattern(b, 40)))
    print(f"big case: checksum {big}")
    seed = 3571
    check = 0
    for _case in range(1000):
        seed, s1, s2 = random_pair(seed)
        check = fold_str(check, shortest_superstring(s1, s2))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
