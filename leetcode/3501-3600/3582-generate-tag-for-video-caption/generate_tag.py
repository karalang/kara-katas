#!/usr/bin/env python3
# LeetCode #3582: Generate Tag for Video Caption -- Python mirror of the
# star arm: a single left-to-right scan carrying in_word (the previous
# character was a letter) and seen_word (an earlier word has
# contributed), uppercasing exactly the word-initial letters of later
# words, lowercasing everything else, and stopping once the tag reaches
# 100 characters. The output is byte-identical to the Kara arms.


def generate_tag(caption):
    out = ["#"]
    in_word = False
    seen_word = False
    for c in caption:
        if len(out) >= 100:
            break
        if c.isalpha():
            if in_word:
                out.append(c.lower())
            elif seen_word:
                out.append(c.upper())
                in_word = True
            else:
                out.append(c.lower())
                seen_word = True
                in_word = True
        else:
            in_word = False
    return "".join(out)


def fold_check(check, got):
    return (check * 131 + got % 1000000007 + 1) % 1000000007


def fold_str(check, got):
    check = fold_check(check, len(got))
    for c in got:
        check = fold_check(check, ord(c))
    return check


def repeat_char(c, n):
    return c * n


def pattern_caption(kind, n):
    cycle_a = "AbC dEf "
    cycle_b = "a B c D "
    out = []
    for i in range(n):
        if kind == 0:
            c = "h"
        elif kind == 1:
            c = "H"
        elif kind == 2:
            c = cycle_a[i % 8]
        elif kind == 3:
            c = cycle_b[i % 8]
        elif i < n // 2:
            c = "x"
        elif i == n // 2:
            c = " "
        else:
            c = "Y"
        out.append(c)
    return "".join(out)


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_caption(rng):
    n = 1 + rng.next() % 150
    out = []
    for _ in range(n):
        t = rng.next()
        if t % 8 == 0:
            out.append(" ")
        elif (t // 208) % 2 == 0:
            out.append(chr(97 + (t // 8) % 26))
        else:
            out.append(chr(65 + (t // 8) % 26))
    return "".join(out)


def main():
    cases = [
        "Leetcode daily streak achieved",
        "can I Go There",
        repeat_char("h", 101),
        "a", "A", "HELLO WORLD", "hello",
        "a b c", "  hello   WORLD  again ",
        " ", "   ", "AbC dEf G", "z Z",
        "Aa Bb Cc",
        repeat_char("a", 99),
        repeat_char("a", 100),
        repeat_char("a", 98) + " Bcdef",
    ]
    shown = [generate_tag(s) for s in cases]
    print(" ".join(shown))
    alpha = ["a", "B", " "]
    big = 0
    for n in range(1, 7):
        for mask in range(3 ** n):
            s = []
            m = mask
            for _ in range(n):
                s.append(alpha[m % 3])
                m //= 3
            big = fold_str(big, generate_tag("".join(s)))
    for n in [1, 2, 50, 98, 99, 100, 101, 120, 150]:
        for kind in range(5):
            big = fold_str(big, generate_tag(pattern_caption(kind, n)))
    print(f"big case: checksum {big}")
    rng = Lcg(3582)
    check = 0
    for _ in range(1000):
        s = random_caption(rng)
        check = fold_str(check, generate_tag(s))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
