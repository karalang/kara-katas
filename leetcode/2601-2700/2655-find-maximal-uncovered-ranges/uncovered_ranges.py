# LeetCode #2655: Find Maximal Uncovered Ranges -- the mirror of
# uncovered_ranges.kara. Sort the ranges by left end, then sweep
# once keeping the rightmost covered cell so far: a range starting
# past last + 1 leaves the maximal uncovered block before it, and
# a tail block remains if coverage ends before n - 1.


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


def fold_answer(check, n, m, ans):
    c = fold(fold(fold(check, n), m), len(ans))
    for l, r in ans:
        c = fold(fold(c, l), r)
    return c


def show_ranges(rs):
    return "[" + ", ".join(f"[{l}, {r}]" for l, r in rs) + "]"


def show(n, ranges):
    ans = find_maximal_uncovered_ranges(n, ranges)
    print(f"n={n} {show_ranges(ranges)} -> {show_ranges(ans)}")


def main():
    show(10, [[3, 5], [7, 8]])
    show(3, [[0, 2]])
    show(7, [[2, 4], [0, 3]])
    show(1, [])
    show(1, [[0, 0]])
    show(5, [[0, 1], [2, 3]])
    show(10, [[0, 2], [6, 8]])
    show(6, [[5, 5], [0, 0], [2, 3]])
    total = check = 0
    for _ in range(12):
        ranges = []
        for _ in range(400):
            l = next_random() % 2000
            r = min(l + next_random() % 200, 1999)
            ranges.append([l, r])
        ans = find_maximal_uncovered_ranges(2000, ranges)
        total += sum(r - l + 1 for l, r in ans)
        check = fold_answer(check, 2000, 400, ans)
    print(f"big sweep: 12 cases of n=2000, 400 ranges: total {total}, checksum {check}")
    total = check = 0
    for _ in range(2000):
        n = next_random() % 12 + 1
        m = next_random() % 7
        ranges = []
        for _ in range(m):
            l = next_random() % n
            r = l + next_random() % (n - l)
            ranges.append([l, r])
        ans = find_maximal_uncovered_ranges(n, ranges)
        total += sum(r - l + 1 for l, r in ans)
        check = fold_answer(check, n, m, ans)
    print(f"2000 random cases: total {total}, checksum {check}")


main()
