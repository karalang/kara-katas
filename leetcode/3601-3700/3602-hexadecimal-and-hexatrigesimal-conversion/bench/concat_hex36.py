#!/usr/bin/env python3
# LeetCode #3602 bench -- Python: the
# star arm (iterative div/mod with a
# digit table: square in base 16, cube in
# base 36, uppercase, concatenated) on
# 1000000 random n in 1..=1000 from the
# LCG (seed 3602). Each case draws n,
# converts, and folds the answer into the
# checksum. Generation is inside the
# timed region. The checksum folds in
# each answer's length, then each
# character's byte value.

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
    seed = 3602
    check = 0
    for _case in range(1000000):
        seed, r = next_random(seed)
        n = r % 1000 + 1
        check = fold_check(check, concat_hex36(n))
    print(f"1000000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
