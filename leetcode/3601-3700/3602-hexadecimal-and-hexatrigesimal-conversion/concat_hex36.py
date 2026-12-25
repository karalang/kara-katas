#!/usr/bin/env python3
# LeetCode #3602: Hexadecimal and
# Hexatrigesimal Conversion -- Python
# mirror of the star arm: iterative
# div/mod with a digit table. The square
# is written in base 16 and the cube in
# base 36, both uppercase, concatenated.
# Each conversion peels the least
# significant digit with x % base, looks
# it up in the table, divides, repeats,
# and reverses the collected digits.

TABLE = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def to_base(x, base):
    if x == 0:
        return "0"
    digits = []
    while x > 0:
        digits.append(TABLE[x % base])
        x = x // base
    return "".join(reversed(digits))


def concat_hex36(n):
    if n <= 0:
        return "00"
    return to_base(n * n, 16) + to_base(n * n * n, 36)


def fold_check(check, got):
    check = (check * 131 + len(got)) % 1000000007
    for ch in got:
        check = (check * 131 + ord(ch)) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    cases = [
        13, 36, 1, 2, 3, 4, 5, 9, 10, 15, 16,
        35, 37, 100, 255, 256, 999, 1000,
    ]
    shown = [concat_hex36(n) for n in cases]
    print(" ".join(shown))
    # the big case: every n in the whole
    # constraint range 1..=1000, folded in
    # order.
    big = 0
    for n in range(1, 1001):
        big = fold_check(big, concat_hex36(n))
    print(f"big case: checksum {big}")
    # 1000 random cases from the LCG (seed
    # 3602): n = draw % 1000 + 1, so the
    # full constraint range is covered.
    seed = 3602
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = r % 1000 + 1
        check = fold_check(check, concat_hex36(n))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
