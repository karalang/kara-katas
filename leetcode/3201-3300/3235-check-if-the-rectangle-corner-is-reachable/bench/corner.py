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


def wide(seed):
    return next_random(seed) * 32768 + next_random(seed)


def main():
    # 40 rectangles of 5 * 10^8 to 10^9 a side, each holding 1000
    # circles, the constraints' most, of radius up to a 40th of the
    # shorter side; a circle over a corner is drawn again. All are drawn
    # before any is answered
    seed = [3235]
    cases = []
    for _ in range(40):
        x_corner = 500000000 + wide(seed) % 500000001
        y_corner = 500000000 + wide(seed) % 500000001
        circles = []
        while len(circles) < 1000:
            x = 1 + wide(seed) % x_corner
            y = 1 + wide(seed) % y_corner
            r = 1 + wide(seed) % (min(x_corner, y_corner) // 40)
            if not covers(x, y, r, 0, 0) and not covers(x, y, r, x_corner, y_corner):
                circles.append([x, y, r])
        cases.append((x_corner, y_corner, circles))
    reachable = 0
    check = 0
    for x_corner, y_corner, circles in cases:
        found = can_reach_corner(x_corner, y_corner, circles)
        if found:
            reachable += 1
        check = (check * 31 + (x_corner % 1000003 if found else y_corner % 1000003)) % 1000000007
    print(f"40 rectangles of 1000 circles: reachable {reachable}, checksum {check}")


main()
