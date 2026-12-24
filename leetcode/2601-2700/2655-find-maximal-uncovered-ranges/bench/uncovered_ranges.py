# LeetCode #2655 bench -- Python: the star arm (sort the ranges,
# sweep once keeping the rightmost covered cell) on 24 random
# cases from the LCG at seed 2655, each with n = 1000000 and
# 100000 ranges whose left end is drawn over the whole line and
# whose length is 0..999, clamped at n - 1; each case folds n,
# the range count, the answer's length and every answer endpoint
# into the checksum.


def find_maximal_uncovered_ranges(n, ranges):
    out = []
    last = -1
    for l, r in sorted(ranges):
        if last + 1 < l:
            out.append([last + 1, l - 1])
        last = max(last, r)
    if last + 1 < n:
        out.append([last + 1, n - 1])
    return out


seed = 2655


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fold(check, got):
    return (check * 131 + got) % 1000000007


def main():
    check = 0
    for _ in range(24):
        ranges = []
        for _ in range(100000):
            l = next_random() % 1000000
            r = min(l + next_random() % 1000, 999999)
            ranges.append([l, r])
        ans = find_maximal_uncovered_ranges(1000000, ranges)
        check = fold(fold(fold(check, 1000000), 100000), len(ans))
        for l, r in ans:
            check = fold(fold(check, l), r)
    print(f"24 random cases: checksum {check}")


main()
