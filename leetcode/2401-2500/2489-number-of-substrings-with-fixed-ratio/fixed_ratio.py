#!/usr/bin/env python3
# LeetCode #2489: Number of Substrings With Fixed Ratio --
# Python mirror of the star arm: prefix balance counted in a
# dict. A '0' steps the balance by +num2 and a '1' by -num1
# (num1 counts zeros, num2 ones), so a substring is a ratio
# substring exactly when the prefix balances at its ends
# agree; each balance adds its earlier occurrences.


def fixed_ratio(s, num1, num2):
    seen = {0: 1}
    balance = 0
    count = 0
    for ch in s:
        balance += num2 if ch == "0" else -num1
        count += seen.get(balance, 0)
        seen[balance] = seen.get(balance, 0) + 1
    return count


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def ratio_of(idx):
    return [(1, 1), (1, 2), (2, 1), (2, 3), (3, 2)][idx]


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append(str(r % 2))
    seed, r = next_random(seed)
    num1, num2 = ratio_of(r % 5)
    return seed, "".join(chars), num1, num2


def main():
    shown = [
        fixed_ratio("0110011", 1, 2),
        fixed_ratio("10101", 3, 1),
        fixed_ratio("", 1, 1),
        fixed_ratio("0", 1, 1),
        fixed_ratio("1", 1, 1),
        fixed_ratio("01", 1, 1),
        fixed_ratio("10", 1, 1),
        fixed_ratio("0011", 1, 1),
        fixed_ratio("0101", 1, 1),
        fixed_ratio("011", 1, 2),
        fixed_ratio("110", 2, 1),
        fixed_ratio("001", 2, 1),
        fixed_ratio("01011", 2, 3),
        fixed_ratio("1110000111", 2, 3),
        fixed_ratio("000111", 1, 1),
        fixed_ratio("0101010101", 1, 1),
        fixed_ratio("0110011", 2, 4),
        fixed_ratio("00000000001", 10, 1),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every binary string of length 0..9 (bit i
    # of the code is character i) under every ratio in the
    # table -- 5115 combos
    check = 0
    total = 0
    for n in range(0, 10):
        for code in range(2 ** n):
            s = "".join("1" if code // (1 << i) % 2 == 1 else "0" for i in range(n))
            for idx in range(5):
                num1, num2 = ratio_of(idx)
                got = fixed_ratio(s, num1, num2)
                total += got
                check = (check * 131 + got) % 1000000007
    print(f"big sweep: 5115 combos, {total} substrings in all, checksum {check}")
    seed = 2489
    check = 0
    total = 0
    for _ in range(2000):
        seed, s, num1, num2 = random_case(seed)
        got = fixed_ratio(s, num1, num2)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} substrings in all, checksum {check}")


if __name__ == "__main__":
    main()
