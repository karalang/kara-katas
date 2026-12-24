#!/usr/bin/env python3
# LeetCode #2573: Find the String with LCP --
# Python mirror of the star arm: greedy assignment (a
# position not forced by an earlier positive entry takes
# the smallest unused letter, propagated to every later
# position joined by a positive entry), then verification
# by recomputing the LCP matrix with the suffix DP and
# comparing entry by entry; "" when no lowercase string
# fits, and for the empty or a non-square matrix.


def _verify(codes, lcp):
    n = len(lcp)
    next_row = [0] * (n + 1)
    cur_row = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            cur_row[j] = 1 + next_row[j + 1] \
                if codes[i] == codes[j] else 0
            if cur_row[j] != lcp[i][j]:
                return False
        next_row, cur_row = cur_row, next_row
    return True


def find_the_string(lcp):
    n = len(lcp)
    if n == 0 or any(len(row) != n for row in lcp):
        return ""
    codes = [-1] * n
    next_letter = 0
    for i in range(n):
        if codes[i] < 0:
            if next_letter >= 26:
                return ""
            codes[i] = next_letter
            next_letter += 1
        for j in range(i + 1, n):
            if lcp[i][j] > 0:
                if codes[j] >= 0 and codes[j] != codes[i]:
                    return ""
                codes[j] = codes[i]
    if not _verify(codes, lcp):
        return ""
    return "".join(chr(ord("a") + c) for c in codes)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold_answer(check, s):
    h = (check * 131 + len(s) + 1) % 1000000007
    for ch in s:
        h = (h * 131 + ord(ch) - ord("a") + 1) % 1000000007
    return h


def lcp_matrix(codes):
    n = len(codes)
    m = [[0] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if codes[i] == codes[j]:
                diag = m[i + 1][j + 1] \
                    if i + 1 < n and j + 1 < n else 0
                m[i][j] = diag + 1
    return m


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 8
    seed, r = next_random(seed)
    mode = r % 4
    if mode == 2:
        m = []
        for _ in range(n):
            row = []
            for _ in range(n):
                seed, r = next_random(seed)
                row.append(r % (n + 1))
            m.append(row)
        return seed, m
    seed, r = next_random(seed)
    letters = 1 + r % 8 if mode == 3 else 1 + r % 4
    codes = []
    for _ in range(n):
        seed, r = next_random(seed)
        codes.append(r % letters)
    m = lcp_matrix(codes)
    if mode == 1:
        seed, r = next_random(seed)
        i = r % n
        seed, r = next_random(seed)
        j = r % n
        seed, r = next_random(seed)
        m[i][j] = r % (n + 1)
    return seed, m


def main():
    shown = [
        find_the_string([[4, 0, 2, 0], [0, 3, 0, 1],
                         [2, 0, 2, 0], [0, 1, 0, 1]]),
        find_the_string([[4, 3, 2, 1], [3, 3, 2, 1],
                         [2, 2, 2, 1], [1, 1, 1, 1]]),
        find_the_string([[4, 3, 2, 1], [3, 3, 2, 1],
                         [2, 2, 2, 1], [1, 1, 1, 3]]),
        find_the_string([[1]]),
        find_the_string([[0]]),
        find_the_string([[2]]),
        find_the_string([[2, 1], [1, 1]]),
        find_the_string([[2, 0], [0, 1]]),
        find_the_string([[3, 2, 1], [2, 2, 1], [1, 1, 1]]),
        find_the_string([[3, 0, 0], [0, 2, 0], [0, 0, 1]]),
        find_the_string([[3, 0, 1], [0, 2, 0], [1, 0, 1]]),
        find_the_string([[2, 1], [0, 1]]),
        find_the_string([[2, 2], [2, 1]]),
        find_the_string([[3, 1, 0], [1, 2, 1], [0, 1, 1]]),
        find_the_string([]),
        find_the_string([[1, 0]]),
        find_the_string([[2, 0], [0]]),
        find_the_string([[1, -1], [-1, 1]]),
        find_the_string([[4, 0, 0, 0], [0, 3, 0, 0],
                         [0, 0, 2, 0], [0, 0, 0, 1]]),
        find_the_string([[6, 0, 0, 3, 0, 0],
                         [0, 5, 0, 0, 2, 0],
                         [0, 0, 4, 0, 0, 1],
                         [3, 0, 0, 3, 0, 0],
                         [0, 2, 0, 0, 2, 0],
                         [0, 0, 1, 0, 0, 1]]),
        find_the_string([[6, 1, 0, 3, 1, 0],
                         [1, 5, 0, 1, 2, 0],
                         [0, 0, 4, 0, 0, 1],
                         [3, 1, 0, 3, 1, 0],
                         [1, 2, 0, 1, 2, 0],
                         [0, 0, 1, 0, 0, 1]]),
    ]
    print(" ".join(s if s else "-" for s in shown))
    # the big line: every matrix of size 1..3 with entries
    # in 0..n (base-(n+1) codes over the cells, row-major)
    check = 0
    nonempty = 0
    letters = 0
    for n in range(1, 4):
        base = n + 1
        for code in range(base ** (n * n)):
            m = []
            rest = code
            for _ in range(n):
                row = []
                for _ in range(n):
                    row.append(rest % base)
                    rest //= base
                m.append(row)
            got = find_the_string(m)
            nonempty += bool(got)
            letters += len(got)
            check = fold_answer(check, got)
    print(f"big sweep: 262227 combos, {nonempty} nonempty, "
          f"{letters} letters in all, checksum {check}")
    seed = 2573
    check = 0
    nonempty = 0
    letters = 0
    for _ in range(2000):
        seed, m = random_case(seed)
        got = find_the_string(m)
        nonempty += bool(got)
        letters += len(got)
        check = fold_answer(check, got)
    print(f"2000 random cases: {nonempty} nonempty, "
          f"{letters} letters in all, checksum {check}")


if __name__ == "__main__":
    main()
