# LeetCode #3235 -- the corners are cut off from each other exactly
# when a chain of touching circles joins the left or top side to the
# right or bottom side, or a circle covers a corner. Union-find over
# the circles with two extra nodes for the two pairs of sides; two
# circles join when they meet at a point inside the rectangle, tested
# at the point on the segment between their centres weighted by the
# radii. O(n^2 a(n))


def covers(x, y, r, px, py):
    return (x - px) * (x - px) + (y - py) * (y - py) <= r * r


def find(parent, a):
    while parent[a] != a:
        parent[a] = parent[parent[a]]
        a = parent[a]
    return a


def join(parent, a, b):
    ra = find(parent, a)
    rb = find(parent, b)
    parent[ra] = rb


def can_reach_corner(x_corner, y_corner, circles):
    n = len(circles)
    # n stands for the left and top sides, n + 1 for the right and bottom
    parent = list(range(n + 2))
    for i in range(n):
        x, y, r = circles[i]
        if covers(x, y, r, 0, 0) or covers(x, y, r, x_corner, y_corner):
            return False
        if (x <= x_corner and abs(y - y_corner) <= r) or (y <= y_corner and x <= r) or (y > y_corner and covers(x, y, r, 0, y_corner)):
            join(parent, i, n)
        if (y <= y_corner and abs(x - x_corner) <= r) or (x <= x_corner and y <= r) or (x > x_corner and covers(x, y, r, x_corner, 0)):
            join(parent, i, n + 1)
        for j in range(i):
            a, b, s = circles[j]
            meet = (x - a) * (x - a) + (y - b) * (y - b) <= (r + s) * (r + s)
            if meet and x * s + a * r < (r + s) * x_corner and y * s + b * r < (r + s) * y_corner:
                join(parent, i, j)
    return find(parent, n) != find(parent, n + 1)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def chain(side, shrink):
    r = side // 2000
    return [[side // 2, r + 2 * r * i, r - shrink if i == 500 else r] for i in range(1000)]


def show(values):
    return "[" + ", ".join("true" if v else "false" for v in values) + "]"


def main():
    cases = [
        (3, 4, [[2, 1, 1]]),
        (3, 3, [[1, 1, 2]]),
        (3, 3, [[2, 1, 1], [1, 2, 1]]),
        (4, 4, [[5, 5, 1]]),
        (4, 4, [[2, 2, 1]]),
        (10, 10, [[2, 8, 2], [5, 5, 2], [8, 2, 2]]),
        (10, 10, [[2, 8, 3], [5, 5, 3], [8, 2, 3]]),
        (10, 10, [[9, 13, 3], [13, 9, 3]]),
    ]
    print(show(can_reach_corner(x, y, c) for x, y, c in cases))
    side = 1000000000
    seed = [3235]
    scattered = []
    for _ in range(1000):
        x = 1 + (next_random(seed) * 32768 + next_random(seed)) % side
        y = 1 + (next_random(seed) * 32768 + next_random(seed)) % side
        scattered.append([x, y, 1 + next_random(seed) % 1000000])
    print(show([can_reach_corner(side, side, chain(side, 0)), can_reach_corner(side, side, chain(side, 1)), can_reach_corner(side, side, scattered)]))
    reachable = 0
    check = 0
    for _ in range(3000):
        x_corner = 3 + next_random(seed) % 18
        y_corner = 3 + next_random(seed) % 18
        count = 1 + next_random(seed) % 8
        circles = []
        for _ in range(count):
            x = 1 + next_random(seed) % (x_corner + 4)
            y = 1 + next_random(seed) % (y_corner + 4)
            circles.append([x, y, 1 + next_random(seed) % 6])
        found = can_reach_corner(x_corner, y_corner, circles)
        if found:
            reachable += 1
        check = (check * 31 + (x_corner * 100 + y_corner if found else count)) % 1000000007
    print(f"3000 random rectangles: reachable {reachable}, checksum {check}")


main()
