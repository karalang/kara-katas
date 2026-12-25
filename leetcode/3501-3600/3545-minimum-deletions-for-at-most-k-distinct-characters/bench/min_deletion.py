#!/usr/bin/env python3
# LeetCode #3545 bench -- Python: the
# star arm (26-slot frequency array,
# nonzero frequencies sorted, smallest
# distinct - k summed) on 30000
# strings of length 1000 generated in
# the loop from the LCG (seed 3545):
# each character advances seed =
# (seed * 1103515245 + 12345) %
# 2147483648 and takes the letter
# (seed / 65536) % 26; case i is asked
# k = 1 + i % 26, so every k from 1 to
# 26 is exercised. Generation is
# inside the timed region. The
# checksum folds in every answer as
# check = (check * 131 + got + 1) %
# 1000000007.
# The string is kept as a bytearray
# and counted by byte value; the
# generated letters and the answers
# are the same as the other mirrors.


def min_deletion(s, k):
    counts = [0] * 26
    for b in s:
        counts[b - 97] += 1
    freqs = sorted(f for f in counts if f > 0)
    excess = len(freqs) - k
    if excess <= 0:
        return 0
    return sum(freqs[:excess])


def main():
    seed = 3545
    check = 0
    for case in range(30000):
        s = bytearray()
        for _pos in range(1000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            s.append(97 + (seed // 65536) % 26)
        got = min_deletion(s, 1 + case % 26)
        check = (check * 131 + got + 1) % 1000000007
    print(f"30000 strings: checksum {check}")


if __name__ == "__main__":
    main()
