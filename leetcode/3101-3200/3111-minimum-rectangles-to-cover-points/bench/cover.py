# LeetCode #3111 bench -- the ★ arm's mirror: x sorted, the leftmost
# point not yet covered starts a rectangle reaching x + w.


def min_rectangles_to_cover_points(points, w):
    xs = sorted(p[0] for p in points)
    count = 0
    reach = -1
    for x in xs:
        if x > reach:
            count += 1
            reach = x + w
    return count


seed = 3111


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n = 12, 200000
    cases = []
    for _ in range(count):
        points = []
        for _ in range(n):
            high = next_random()
            low = next_random()
            points.append([(high * 32768 + low) % 1000000001, next_random()])
        cases.append(points)
    check = 0
    for r, points in enumerate(cases):
        # w = 0, every distinct x its own rectangle, and w = 5000 (r + 1)
        for w in (0, 5000 * (r + 1)):
            check = (check * 31 + min_rectangles_to_cover_points(points, w)) % 1000000007
    print(f"{count} sets of {n} points, 2 widths each: checksum {check}")


main()
