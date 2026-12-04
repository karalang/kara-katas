# LeetCode #3382 bench -- mirrors rect.kara: the points swept column by
# column, a Fenwick tree over the y ranks counting the points passed, and
# a dict keeping each pair of points next to each other in a column, with
# the count between them when last seen.
import bisect


def add(tree, rank):
    i = rank + 1
    while i < len(tree):
        tree[i] += 1
        i += i & -i


def below(tree, rank):
    i = rank
    s = 0
    while i > 0:
        s += tree[i]
        i -= i & -i
    return s


def max_rectangle_area(x_coord, y_coord):
    n = len(x_coord)
    ys = sorted(set(y_coord))
    order = sorted(range(n), key=lambda i: (x_coord[i], y_coord[i]))
    tree = [0] * (len(ys) + 1)
    last = {}
    best = None
    start = 0
    while start < n:
        x = x_coord[order[start]]
        end = start
        while end < n and x_coord[order[end]] == x:
            end += 1
        column = [bisect.bisect_left(ys, y_coord[i]) for i in order[start:end]]
        for k in range(1, len(column)):
            lo, hi = column[k - 1], column[k]
            got = last.get((lo, hi))
            if got is not None:
                x0, seen = got
                if below(tree, hi + 1) - below(tree, lo) == seen:
                    area = (x - x0) * (ys[hi] - ys[lo])
                    best = area if best is None else max(best, area)
        for rank in column:
            add(tree, rank)
        for k in range(1, len(column)):
            lo, hi = column[k - 1], column[k]
            last[(lo, hi)] = (x, below(tree, hi + 1) - below(tree, lo))
        start = end
    return -1 if best is None else best



# ---- the bench --------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 2 * 10^5 points, the constraints' most, a fifth of the places on a
    # 1000 by 1000 lattice 80000 apart, drawn once; then 5 rounds, the
    # r-th moving one point off the lattice to a y of its own and
    # answering again
    seed = [3382]
    n = 200000
    seen = set()
    xs = []
    ys = []
    while len(xs) < n:
        a = next_random(seed) % 1000 * 80000
        b = next_random(seed) % 1000 * 80000
        if (a, b) not in seen:
            seen.add((a, b))
            xs.append(a)
            ys.append(b)
    total = 0
    check = 0
    for r in range(5):
        i = (7919 * r + total % 1000) % n
        ys[i] = ys[i] // 80000 * 80000 + 1 + r
        got = max_rectangle_area(xs, ys)
        total += got
        check = (check * 31 + got % 1000000007 + 1) % 1000000007
    print(f"5 rounds over 200000 points: sum {total}, checksum {check}")


main()
