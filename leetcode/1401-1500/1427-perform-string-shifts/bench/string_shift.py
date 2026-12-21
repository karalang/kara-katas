#!/usr/bin/env python3
# LeetCode #1427 bench -- Python: the star arm (net rotation by slicing)
# on 50 rounds of a 100000-char string with 100000 shifts, LCG-drawn.

def string_shift(s, shift):
    n = len(s)
    if n == 0:
        return s
    net = sum(amount if direction == 0 else -amount
              for direction, amount in shift) % n
    return s[net:] + s[:net]


def main():
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    seed = 1427
    check = 0
    for _ in range(50):
        parts = []
        for _ in range(100000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            parts.append(alphabet[(seed // 65536) % 26])
        s = "".join(parts)
        shift = []
        for _ in range(100000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            direction = (seed // 65536) % 2
            seed = (seed * 1103515245 + 12345) % 2147483648
            shift.append([direction, (seed // 65536) % 1000])
        got = string_shift(s, shift)
        hash_ = 0
        for c in got:
            hash_ = (hash_ * 131 + ord(c)) % 1000000007
        check = (check * 131 + hash_) % 1000000007
    print(f"50 rounds of 100000 chars and 100000 shifts: checksum {check}")


if __name__ == "__main__":
    main()
