#!/usr/bin/env python3
# LeetCode #3563 bench -- Kara: the
# star arm (deletable-interval table
# plus suffix DP) on 40 random
# strings of length 250 (the
# constraint maximum) over 'a'..'z'
# generated in the loop from the LCG
# (seed 3563): 250 letters per case,
# each draw % 26. Generation is
# inside the timed region; per case
# the deletable table scans a partner
# for each of ~31k even-length
# intervals, so the table dominates.
# The checksum folds in every answer
# as check = (check * 131 + length)
# % 1000000007, then per letter
# check = (check * 131 + (letter -
# 'a' + 1)) % 1000000007.


def consecutive(x, y):
    d = abs(x - y)
    return d == 1 or d == 25


def lexicographically_smallest_string(s):
    b = s.encode()
    n = len(b)
    vals = [c - 97 for c in b]
    w = n + 1
    dele = [False] * (w * w)
    for i in range(w):
        dele[i * w + i] = True
    length = 2
    while length <= n:
        for i in range(n - length + 1):
            j = i + length
            k = i + 1
            while k < j:
                if (dele[(i + 1) * w + k]
                        and dele[(k + 1) * w + j]
                        and consecutive(
                            vals[i], vals[k])):
                    dele[i * w + j] = True
                    break
                k += 2
        length += 2
    best = [""] * w
    for i in range(n - 1, -1, -1):
        cur = s[i] + best[i + 1]
        j = i + 2
        while j <= n:
            if dele[i * w + j] and best[j] < cur:
                cur = best[j]
            j += 2
        best[i] = cur
    return best[0]


def fold_check(check, got):
    check = (check * 131 + len(got)) % 1000000007
    for c in got:
        check = (check * 131
                 + (ord(c) - 97 + 1)) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3563
    check = 0
    for _case in range(40):
        out = []
        for _i in range(250):
            seed, draw = next_random(seed)
            out.append(chr(97 + draw % 26))
        s = "".join(out)
        check = fold_check(
            check, lexicographically_smallest_string(s))
    print(f"40 cases: checksum {check}")


if __name__ == "__main__":
    main()
