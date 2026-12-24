#!/usr/bin/env python3
# LeetCode #3498: Reverse Degree of a String --
# Python mirror of the star arm: one generator
# pipeline, each term the 1-based index times
# the reversed-alphabet position
# ord('z') - ord(c) + 1, summed.


def reverse_degree(s):
    return sum(
        (i + 1) * (ord("z") - ord(c) + 1)
        for i, c in enumerate(s)
    )


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n):
    letters = "abcdefghijklmnopqrstuvwxyz"
    chars = []
    for _i in range(n):
        seed, r = next_random(seed)
        chars.append(letters[r % 26])
    return seed, "".join(chars)


def main():
    shown = [
        reverse_degree("abc"),
        reverse_degree("zaza"),
        reverse_degree(""),
        reverse_degree("a"),
        reverse_degree("z"),
        reverse_degree("aa"),
        reverse_degree("zz"),
        reverse_degree("az"),
        reverse_degree("za"),
        reverse_degree("abcdefghijklmnopqrstuvwxyz"),
        reverse_degree("zyxwvutsrqponmlkjihgfedcba"),
        reverse_degree("aaa"),
        reverse_degree("mmm"),
        reverse_degree("q"),
        reverse_degree("yx"),
        reverse_degree("ab"),
        reverse_degree("ba"),
        reverse_degree("zyx"),
        reverse_degree("cba"),
        reverse_degree("hello"),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: a string of length 1000 (the
    # constraint maximum) over the full alphabet
    # from the LCG (seed 1234567). The checksum
    # folds in the answer.
    seed, big = random_string(1234567, 1000)
    print(f"big case: checksum {fold_check(0, reverse_degree(big))}")
    # 1000 random cases from the LCG (seed 3498),
    # within the constraints: length in 1..=20
    # drawn first, then letters over the full
    # alphabet.
    seed = 3498
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 20
        seed, s = random_string(seed, n)
        check = fold_check(check, reverse_degree(s))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
