#!/usr/bin/env python3
# Bench for LeetCode #3630: the star
# arm on 6 queries, each a
# 100000-character lowercase string
# (the constraint ceiling) with a
# nums array whose entries are
# uniform in 1..25 and a t just
# below 10^9 (the constraint
# ceiling), all generated in the
# loop from the LCG seeded 3630 --
# state = (state * 1103515245 +
# 12345) % 2147483648, draw = state
# / 65536 -- continuing across
# queries. Per query the draws are
# the 100000 characters ('a' + draw
# % 26), then the 26 nums entries
# (1 + draw % 25), then t
# (1000000000 - draw % 1000000), so
# every query runs the full binary
# exponentiation at about thirty
# matrix multiplications.
# Generation is inside the timed
# region for every implementation.
# The sink folds every answer as
# check = (check * 131 + got) %
# 1000000007 and prints "6 cases:
# checksum N".
#


def mat_mul(a, b):
    c = []
    for i in range(26):
        row = [0] * 26
        since = 0
        for j in range(26):
            aij = a[i][j]
            if aij != 0:
                bj = b[j]
                for k in range(26):
                    row[k] += aij * bj[k]
                since += 1
                if since == 8:
                    for k in range(26):
                        row[k] %= 1000000007
                    since = 0
        for k in range(26):
            row[k] %= 1000000007
        c.append(row)
    return c


def length_after_transformations(s, t, nums):
    base = []
    result = []
    for c in range(26):
        row = [0] * 26
        for j in range(1, nums[c] + 1):
            row[(c + j) % 26] = 1
        base.append(row)
        id_row = [0] * 26
        id_row[c] = 1
        result.append(id_row)
    e = t
    while e > 0:
        if e & 1 == 1:
            result = mat_mul(result, base)
        e >>= 1
        if e > 0:
            base = mat_mul(base, base)
    cnt = [0] * 26
    for c in s:
        cnt[ord(c) - 97] += 1
    ans = 0
    for c in range(26):
        if cnt[c] != 0:
            row_sum = 0
            for d in range(26):
                row_sum = (row_sum
                           + result[c][d]) \
                    % 1000000007
            ans = (ans + cnt[c] * row_sum) \
                % 1000000007
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3630)
    check = 0
    for _q in range(6):
        cs = []
        for _i in range(100000):
            cs.append(chr(97 + rng.next() % 26))
        s = "".join(cs)
        nums = [rng.next() % 25 + 1
                for _i in range(26)]
        t = 1000000000 - rng.next() % 1000000
        check = (check * 131
                 + length_after_transformations(
                     s, t, nums)) % 1000000007
    print(f"6 cases: checksum {check}")


if __name__ == "__main__":
    main()
