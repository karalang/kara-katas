#!/usr/bin/env python3
# LeetCode #3614: Process String
# with Special Operations II --
# the star arm mirrored in
# Python. Build a result from s
# (lowercase letters and '*',
# '#', '%') by appending each
# letter, popping the last
# character on '*', duplicating
# the whole result on '#', and
# reversing it on '%'; return
# the k-th character (0-indexed)
# of the final result, or '.'
# when k is out of bounds.
#
# A forward length-only pass
# records the result length
# after every operation (+1
# letter, -1 floored at 0 for
# '*', doubled for '#',
# unchanged for '%'), capped at
# 10**18 so no length overflows
# the fixed-width mirrors; then
# the index is undone backwards:
# a letter appended at position
# prev is the answer when
# idx == prev, '*' leaves idx
# alone, '#' subtracts prev
# when idx fell in the second
# copy, and '%' mirrors idx to
# prev - 1 - idx. Output is
# byte-identical to
# process_str_k.kara.


def star_lengths(cs):
    lens = [0]
    length = 0
    for c in cs:
        if c == '*':
            if length > 0:
                length -= 1
        elif c == '#':
            if length > 500000000000000000:
                length = 1000000000000000000
            else:
                length *= 2
        elif c == '%':
            pass
        elif length < 1000000000000000000:
            length += 1
        lens.append(length)
    return lens


def process_str_k(s, k):
    cs = list(s)
    lens = star_lengths(cs)
    if k < 0 or k >= lens[len(cs)]:
        return '.'
    idx = k
    i = len(cs)
    while i > 0:
        i -= 1
        c = cs[i]
        prev = lens[i]
        if c == '*':
            pass
        elif c == '#':
            if idx >= prev:
                idx -= prev
        elif c == '%':
            idx = prev - 1 - idx
        elif idx == prev:
            return c
    return '.'


# ---- test harness
# ------------------------
# The same cases as the Kara
# harness: the three examples,
# the extras (empty string,
# popping and reversing empty
# and nonempty results,
# duplicated halves, "ab"
# duplicated ten times to length
# 2048), then the 200
# constructed big cases and the
# 1000 random cases from the LCG
# (seed 3614), every checksum
# folding an answer's character
# code as check = (check * 131 +
# code) % 1000000007.


def fold(check, ans):
    return (check * 131 + ord(ans)) \
        % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_case(rng, n_ops, cap_len):
    alpha = "abcdefghijklmnopqrstuvwxyz"
    s = []
    length = 0
    for _ in range(n_ops):
        v = rng.next() % 32
        if v < 20:
            s.append(alpha[rng.next() % 26])
            length += 1
        elif v < 24:
            s.append('*')
            if length > 0:
                length -= 1
        elif v < 28:
            if length > cap_len:
                s.append('%')
            else:
                s.append('#')
                length *= 2
        else:
            s.append('%')
    if rng.next() % 4 == 0:
        k = rng.next() % 100000
    else:
        k = rng.next() % (length + 3)
    return "".join(s), k


def big_case(rng):
    return gen_case(rng, 60, 2048)


def random_case(rng):
    n = rng.next() % 13
    return gen_case(rng, n, 512)


def main():
    cases = [
        ("a#b%*", 1),
        ("cd%#*#", 3),
        ("z*#", 0),
        ("", 0),
        ("a", 0),
        ("a", 1),
        ("ab", 1),
        ("ab*", 0),
        ("ab*", 1),
        ("*", 0),
        ("#%", 0),
        ("ab#", 2),
        ("ab#", 3),
        ("ab%", 0),
        ("ab%", 1),
        ("abc%#", 4),
        ("abc%*", 0),
        ("a#", 1),
        ("ab##", 7),
        ("ab##", 8),
        ("ab%#*", 2),
        ("abcd%#", 5),
        ("a#b", 1),
        ("a#b%", 0),
        ("ab##########", 2047),
        ("ab##########", 1024),
        ("ab##########", 2048),
        ("abc##%", 0),
        ("abc##%", 11),
        ("a*b", 0),
        ("ab*c", 1),
        ("ab%%", 0),
        ("ab%#%#", 5),
    ]
    print(" ".join(process_str_k(s, k)
                   for s, k in cases))
    rng = Lcg(3614)
    big = 0
    for _ in range(200):
        big = fold(big,
                   process_str_k(*big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3614)
    check = 0
    for _ in range(1000):
        check = fold(
            check,
            process_str_k(*random_case(rng)))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()
