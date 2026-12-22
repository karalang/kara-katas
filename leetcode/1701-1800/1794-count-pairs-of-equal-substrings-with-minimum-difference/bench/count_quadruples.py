#!/usr/bin/env python3
# LeetCode #1794 bench -- Python: the star arm (first/last-occurrence
# tables of 26 slots) on 50 rounds of two 200000-char lowercase
# strings drawn from the LCG. String generation is inside the
# timed program, as in every mirror.


def count_quadruples(first, second):
    first_at = [-1] * 26
    for i, b in enumerate(first):
        slot = b - 97
        if first_at[slot] < 0:
            first_at[slot] = i
    last_at = [-1] * 26
    for i, b in enumerate(second):
        last_at[b - 97] = i
    best = 0
    count = 0
    for slot in range(26):
        if first_at[slot] >= 0 and last_at[slot] >= 0:
            diff = first_at[slot] - last_at[slot]
            if count == 0 or diff < best:
                best = diff
                count = 1
            elif diff == best:
                count += 1
    return count


def random_string(length, seed):
    s = bytearray()
    for _ in range(length):
        seed = (seed * 1103515245 + 12345) % 2147483648
        s.append(97 + (seed // 65536) % 26)
    return seed, s


def main():
    seed = 1794
    check = 0
    for _ in range(50):
        seed, first = random_string(200000, seed)
        seed, second = random_string(200000, seed)
        check = (check * 131 + count_quadruples(first, second) + 2) % 1000000007
    print(f"50 rounds of 200000 chars each: checksum {check}")


if __name__ == "__main__":
    main()
