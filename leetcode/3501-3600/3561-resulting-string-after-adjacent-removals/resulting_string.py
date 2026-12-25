#!/usr/bin/env python3
# LeetCode #3561: Resulting String After
# Adjacent Removals -- Python mirror of
# the star arm: one left-to-right stack
# pass, popping when the new letter is
# consecutive with the stack top (codes
# differing by 1, or by 25 for the
# circular 'a'/'z' pair) and pushing
# otherwise; the stack is the reduced
# form of the prefix read so far, which
# is what makes the leftmost-removal
# order come out right. Output is byte-
# identical to the Kara arms.


def resulting_string(s):
    stack = []
    for c in s:
        if stack and abs(ord(stack[-1]) - ord(c)) in (1, 25):
            stack.pop()
        else:
            stack.append(c)
    return "".join(stack)


def fold_check(check, got):
    return (check * 131 + got % 1000000007 + 1) % 1000000007


def fold_str(check, got):
    check = fold_check(check, len(got))
    for c in got:
        check = fold_check(check, ord(c) - 96)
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


def random_string(seed):
    seed, draw = next_random(seed)
    n = 1 + draw % 20
    seed, draw = next_random(seed)
    alpha = [2, 3, 5, 26][draw % 4]
    seed, draw = next_random(seed)
    base = draw % 26
    out = []
    for _i in range(n):
        seed, draw = next_random(seed)
        out.append(chr(97 + (base + draw % alpha) % 26))
    return seed, "".join(out)


def main():
    cases = [
        'abc', 'adcb', 'zadb', 'a', 'az', 'za', 'aa', 'ab',
        'ba', 'abcd', 'abca', 'acb', 'zab', 'azb', 'ace', 'zyx',
        'abccba', 'aaaa', 'abcdefghijklmnopqrstuvwxyz', 'zyxwvutsrqponmlkjihgfedcba', 'bazzab', 'c',
    ]
    shown = [resulting_string(s) for s in cases]
    print(" ".join(f"[{x}]" for x in shown))
    big = 0
    for n in [1, 2, 3, 4, 5, 10, 26, 27, 52, 100, 500, 1000]:
        for kind in range(5):
            big = fold_str(big, resulting_string(make_pattern(kind, n)))
    print(f"big case: checksum {big}")
    seed = 3561
    check = 0
    for _case in range(1000):
        seed, s = random_string(seed)
        check = fold_str(check, resulting_string(s))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
