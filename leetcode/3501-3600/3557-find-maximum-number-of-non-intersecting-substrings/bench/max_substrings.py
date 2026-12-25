#!/usr/bin/env python3
# LeetCode #3557 bench -- Python: the
# star arm (greedy by earliest finish,
# first occurrence since the last cut,
# reset on taking a substring) on 3000
# lowercase strings of length 2000
# generated in the loop from the LCG
# (seed 3557), each letter uniform in
# a..z. Generation is inside the timed
# region: 6000000 letters per run. The
# checksum folds in every answer as
# check = (check * 131 + got %
# 1000000007 + 1) % 1000000007.


def max_substrings(word):
    first = [-1] * 26
    count = 0
    for i, b in enumerate(word):
        c = b - 97
        if first[c] != -1 and first[c] <= i - 3:
            count += 1
            first = [-1] * 26
        elif first[c] == -1:
            first[c] = i
    return count


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3557
    check = 0
    for _case in range(3000):
        buf = bytearray()
        for _i in range(2000):
            seed, draw = next_random(seed)
            buf.append(97 + draw % 26)
        got = max_substrings(bytes(buf))
        check = (check * 131 + got % 1000000007 + 1) % 1000000007
    print(f"3000 cases: checksum {check}")


if __name__ == "__main__":
    main()
