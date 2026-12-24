#!/usr/bin/env python3
# LeetCode #2573 bench -- Python: the star arm (greedy
# assignment by positive entries, verified by recomputing
# the LCP matrix) on 40 random cases from the LCG: a
# string of length 128..512 over 4 letters, its LCP
# matrix built inside the timed region, then solved.
# 4926905 matrix entries in all.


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


def main():
    seed = 2573
    check = 0
    for _ in range(40):
        seed, r = next_random(seed)
        n = 128 + r % 385
        codes = []
        for _ in range(n):
            seed, r = next_random(seed)
            codes.append(r % 4)
        got = find_the_string(lcp_matrix(codes))
        check = fold_answer(check, got)
    print(f"40 random cases: checksum {check}")


if __name__ == "__main__":
    main()
