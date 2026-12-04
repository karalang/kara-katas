# LeetCode #3380 -- the bench in Python, the ★ arm: a rectangle is fixed by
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


# ---- the bench ---------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def fresh(seed, points, top):
    # a point from 0 to top in each coordinate, not yet among the points
    while True:
        p = [next_random(seed) % (top + 1), next_random(seed) % (top + 1)]
        if p not in points:
            return p


def main():
    # 10 points, the constraints' most, on a grid from 0 to 4 so that
    # rectangles are common, drawn once; then 300000 rounds, the r-th moving
    # one point to a place no point holds and answering again
    seed = [3380]
    points = []
    while len(points) < 10:
        points.append(fresh(seed, points, 4))
    total = 0
    check = 0
    for r in range(300000):
        points[r % 10] = fresh(seed, points, 4)
        got = max_rectangle_area(points)
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"300000 rounds over 10 points: sum {total}, checksum {check}")


main()
