# LeetCode #3382 -- mirrors rect.kara: the points swept column by column,
# a Fenwick tree over the y ranks counting the points passed, and a dict
# keeping each pair of points next to each other in a column, with the
# count between them when last seen.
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


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def split(pairs):
    return [x for x, _ in pairs], [y for _, y in pairs]


def scatter(seed, n, top):
    # n distinct points with coordinates from 0 to top
    taken = []
    while len(taken) < n:
        a = next_random(seed) % (top + 1)
        b = next_random(seed) % (top + 1)
        p = (a, b)
        if p not in taken:
            taken.append(p)
    return taken


def answer(pairs):
    xs, ys = split(pairs)
    return max_rectangle_area(xs, ys)


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [
        [(1, 1), (1, 3), (3, 1), (3, 3)],
        [(1, 1), (1, 3), (3, 1), (3, 3), (2, 2)],
        [(1, 1), (1, 3), (3, 1), (3, 3), (1, 2), (3, 2)],
        [(0, 0), (5, 5)],
        [(0, 0), (0, 4), (4, 0), (4, 4), (2, 0)],
        [(0, 0), (0, 2), (3, 0), (3, 2), (7, 0), (7, 2)],
    ]
    print(show([answer(p) for p in examples]))
    seed = [3382]
    gx = [0]
    for _ in range(1, 400):
        gx.append(gx[-1] + 1 + (next_random(seed) * 32768 + next_random(seed)) % 200000)
    gy = [0]
    for _ in range(1, 500):
        gy.append(gy[-1] + 1 + (next_random(seed) * 32768 + next_random(seed)) % 160000)
    grid = [(x, y) for x in gx for y in gy]
    seen = set()
    lattice = []
    while len(lattice) < 200000:
        a = next_random(seed) % 1000 * 80000
        b = next_random(seed) % 1000 * 80000
        p = (a, b)
        if p not in seen:
            seen.add(p)
            lattice.append(p)
    columns = []
    y = 0
    for _ in range(100000):
        columns.append((0, y))
        columns.append((80000000, y))
        y += 1 + next_random(seed) % 799
    print(show([answer(grid), answer(lattice), answer(columns)]))
    total = 0
    check = 0
    for _ in range(2000):
        top = 1 + next_random(seed) % 6
        n = 1 + next_random(seed) % min(12, (top + 1) * (top + 1))
        got = answer(scatter(seed, n, top))
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"2000 random sets: sum {total}, checksum {check}")


main()
