#!/usr/bin/env python3
# LeetCode #1427: Perform String Shifts -- Python mirror of the star
# arm: net left rotation by slicing.

def string_shift(s, shift):
    n = len(s)
    if n == 0:
        return s
    net = sum(amount if direction == 0 else -amount
              for direction, amount in shift) % n
    return s[net:] + s[:net]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def drawn_string(n, seed):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    parts = []
    for _ in range(n):
        seed, r = next_random(seed)
        parts.append(alphabet[r % 26])
    return "".join(parts), seed


def drawn_shifts(m, amount_hi, seed):
    shift = []
    for _ in range(m):
        seed, r = next_random(seed)
        direction = r % 2
        seed, r = next_random(seed)
        shift.append([direction, r % amount_hi])
    return shift, seed


def hash_string(s):
    check = 0
    for c in s:
        check = (check * 131 + ord(c)) % 1000000007
    return check


def main():
    shown = [
        string_shift("abc", [[0, 1], [1, 2]]),
        string_shift("abcdefg", [[1, 1], [1, 1], [0, 2], [1, 3]]),
        string_shift("abc", []),
        string_shift("abc", [[0, 3]]),
        string_shift("a", [[1, 100]]),
    ]
    print(" ".join(shown))
    seed = 1427
    big_s, seed = drawn_string(100000, seed)
    big_shift, seed = drawn_shifts(100000, 1000, seed)
    print(f"100000 chars, 100000 shifts: checksum "
          f"{hash_string(string_shift(big_s, big_shift))}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 20
        s, seed = drawn_string(n, seed)
        seed, r = next_random(seed)
        m = r % 11
        shift, seed = drawn_shifts(m, 31, seed)
        got = string_shift(s, shift)
        total += len(got)
        check = (check * 131 + hash_string(got)) % 1000000007
    print(f"2000 random cases: {total} chars in all, checksum {check}")


if __name__ == "__main__":
    main()
