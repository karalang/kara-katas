#!/usr/bin/env python3
# LeetCode #1903: Largest Odd Number in String --
# Python mirror of the star arm: rfind each odd digit, take the
# rightmost hit, and slice the prefix through it.


def largest_odd(num):
    at = max((num.rfind(d) for d in "13579"), default=-1)
    return num[:at + 1] if at >= 0 else ""


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_num(seed, n):
    chars = []
    for i in range(n):
        seed, r = next_random(seed)
        d = 1 + r % 9 if i == 0 and n > 1 else r % 10
        chars.append(chr(ord("0") + d))
    return seed, "".join(chars)


def digit_sum(s):
    return sum(ord(c) - ord("0") for c in s)


def main():
    shown = [
        largest_odd("52"),
        largest_odd("4206"),
        largest_odd("35427"),
        largest_odd("0"),
        largest_odd("1"),
        largest_odd("246812"),
        largest_odd("100"),
        largest_odd("222"),
    ]
    print(" ".join(f"[{r}]" for r in shown))
    seed = 1903
    seed, big = random_num(seed, 100000)
    got = largest_odd(big)
    print(f"100000 digits: length {len(got)}, digit sum {digit_sum(got)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, num = random_num(seed, n)
        got = largest_odd(num)
        total += len(got)
        check = (check * 131 + len(got) * 1000 + digit_sum(got)) % 1000000007
    print(f"2000 random cases: {total} digits in all, checksum {check}")


if __name__ == "__main__":
    main()
