#!/usr/bin/env python3
# LeetCode #1903 bench -- Python: the star arm (five `rfind` probes
# and a slice) on 50 rounds of 100000 mostly-even digits with the
# only odd digit at index 9, so every probe scans nearly the whole
# string and the sliced answer is short.


def largest_odd(num):
    at = max((num.rfind(d) for d in "13579"), default=-1)
    return num[:at + 1] if at >= 0 else ""


def main():
    seed = 1903
    check = 0
    for _ in range(50):
        chars = []
        for i in range(100000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            r = seed // 65536
            if i == 9:
                d = 7
            elif i == 0:
                d = 2 + (r % 4) * 2
            else:
                d = (r % 5) * 2
            chars.append(chr(ord("0") + d))
        got = largest_odd("".join(chars))
        digit_sum = sum(ord(c) - ord("0") for c in got)
        check = (check * 131 + len(got) * 1000 + digit_sum) % 1000000007
    print(f"50 rounds of 100000 digits: checksum {check}")


if __name__ == "__main__":
    main()
