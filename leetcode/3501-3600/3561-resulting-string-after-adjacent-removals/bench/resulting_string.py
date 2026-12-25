#!/usr/bin/env python3
# LeetCode #3561 bench -- Python: the
# star arm (one left-to-right stack
# pass, popping on a consecutive pair)
# on 100000 strings generated in the
# loop from the LCG (seed 3561): length
# 48..80, an alphabet size in {3, 5, 26}
# and a base letter, letters drawn as
# base plus an offset modulo the
# alphabet size (mod 26), so
# cancellations and cascades are
# frequent and the circular pair occurs.
# Generation is inside the timed region
# for every implementation. The checksum
# folds in every result as its length,
# then each letter's value 1..26, every
# step folding as check = (check * 131 +
# got % 1000000007 + 1) % 1000000007.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3561
    check = 0
    for _case in range(100000):
        seed, draw = next_random(seed)
        n = 48 + draw % 33
        seed, draw = next_random(seed)
        alpha = [3, 5, 26][draw % 3]
        seed, draw = next_random(seed)
        base = draw % 26
        chars = []
        for _i in range(n):
            seed, draw = next_random(seed)
            chars.append(chr(97 + (base + draw % alpha) % 26))
        check = fold_str(check, resulting_string("".join(chars)))
    print(f"100000 cases: checksum {check}")


if __name__ == "__main__":
    main()
