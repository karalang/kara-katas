#!/usr/bin/env python3
# LeetCode #3499: Maximize Active Section with
# Trade I -- Python mirror of the star arm:
# split on "1" to get the zero-run lengths, take
# the largest adjacent pair as the trade gain,
# and add the count of ones.


def max_active_sections(s):
    zeros = [len(p) for p in s.split("1") if p]
    best = max(
        (a + b for a, b in zip(zeros, zeros[1:])),
        default=0,
    )
    return s.count("1") + best


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n):
    digits = "01"
    chars = []
    for _i in range(n):
        seed, r = next_random(seed)
        chars.append(digits[r % 2])
    return seed, "".join(chars)


def main():
    shown = [
        max_active_sections("01"),
        max_active_sections("0100"),
        max_active_sections("1000100"),
        max_active_sections("01010"),
        max_active_sections(""),
        max_active_sections("0"),
        max_active_sections("1"),
        max_active_sections("00"),
        max_active_sections("11"),
        max_active_sections("10"),
        max_active_sections("010"),
        max_active_sections("101"),
        max_active_sections("00100"),
        max_active_sections("1001"),
        max_active_sections("0110"),
        max_active_sections("00100100"),
        max_active_sections("010010"),
        max_active_sections("0001000"),
        max_active_sections("10101"),
        max_active_sections("000"),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: a string of length 100000 (the
    # constraint maximum) over the binary alphabet
    # from the LCG (seed 1234567). The checksum
    # folds in the answer.
    seed, big = random_string(1234567, 100000)
    print(f"big case: checksum {fold_check(0, max_active_sections(big))}")
    # 1000 random cases from the LCG (seed 3499),
    # within the constraints: length in 1..=20
    # drawn first, then binary digits.
    seed = 3499
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 20
        seed, s = random_string(seed, n)
        check = fold_check(check, max_active_sections(s))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
