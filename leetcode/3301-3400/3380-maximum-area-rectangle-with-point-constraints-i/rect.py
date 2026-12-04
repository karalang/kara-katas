# LeetCode #3380 -- the Python mirror of the ★ arm: a rectangle is fixed by
# its lower-left and upper-right corners; for each such pair of points,
# the other two corners must be points too, and no other point may lie
# inside the rectangle or on its edges. The largest area kept.


def max_rectangle_area(points):
    at = set((p[0], p[1]) for p in points)
    best = None
    for a in points:
        for b in points:
            x1, y1, x2, y2 = a[0], a[1], b[0], b[1]
            if x1 >= x2 or y1 >= y2:
                continue
            if (x1, y2) not in at or (x2, y1) not in at:
                continue
            within = sum(1 for p in points if x1 <= p[0] <= x2 and y1 <= p[1] <= y2)
            if within == 4:
                area = (x2 - x1) * (y2 - y1)
                best = area if best is None else max(best, area)
    return -1 if best is None else best


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def pts(pairs):
    return [[x, y] for x, y in pairs]


def scatter(seed, n, top):
    # n distinct points with coordinates from 0 to top
    taken = []
    while len(taken) < n:
        a = next_random(seed) % (top + 1)
        b = next_random(seed) % (top + 1)
        p = [a, b]
        if p not in taken:
            taken.append(p)
    return taken


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [
        pts([(1, 1), (1, 3), (3, 1), (3, 3)]),
        pts([(1, 1), (1, 3), (3, 1), (3, 3), (2, 2)]),
        pts([(1, 1), (1, 3), (3, 1), (3, 3), (1, 2), (3, 2)]),
        pts([(0, 0), (5, 5)]),
        pts([(0, 0), (0, 4), (4, 0), (4, 4), (2, 0)]),
        pts([(0, 0), (0, 2), (3, 0), (3, 2), (7, 0), (7, 2)]),
    ]
    print(show([max_rectangle_area(p) for p in examples]))
    seed = [3380]
    square = pts([(0, 0), (0, 100), (100, 0), (100, 100), (50, 0), (0, 50), (100, 50), (50, 100), (50, 50), (25, 75)])
    grid = [[i % 2 * 100, i // 2 * 25] for i in range(10)]
    random = scatter(seed, 10, 100)
    print(show([max_rectangle_area(square), max_rectangle_area(grid), max_rectangle_area(random)]))
    total = 0
    check = 0
    for _ in range(2000):
        top = 1 + next_random(seed) % 6
        n = 1 + next_random(seed) % min(10, (top + 1) * (top + 1))
        points = scatter(seed, n, top)
        got = max_rectangle_area(points)
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"2000 random sets: sum {total}, checksum {check}")


main()
