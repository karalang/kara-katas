# LeetCode #3143 -- the ★ arm's mirror: each letter's nearest radius
# max(|x|, |y|) kept, the least second radius is the limit, and the
# answer is the points strictly inside it.


def max_points_inside_square(points, s):
    none = 1 << 63
    nearest = [none] * 26
    limit = none
    for i, point in enumerate(points):
        radius = max(abs(point[0]), abs(point[1]))
        tag = ord(s[i]) - ord('a')
        if radius < nearest[tag]:
            limit = min(limit, nearest[tag])
            nearest[tag] = radius
        else:
            limit = min(limit, radius)
    return sum(1 for p in points if max(abs(p[0]), abs(p[1])) < limit)



seed = 3143


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def coordinate(limit):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % (2 * limit + 1) - limit


def main():
    cases = []
    for _ in range(8):
        points = []
        s = []
        for _ in range(100000):
            x = coordinate(1000000000)
            y = coordinate(1000000000)
            points.append([x, y])
            s.append(chr(ord('a') + next_random() % 26))
        cases.append((points, ''.join(s)))
    check = 0
    for _ in range(8):
        for points, s in cases:
            check = (check * 31 + max_points_inside_square(points, s)) % 1000000007
    print(f"8 cases of 100000 points, 8 rounds: checksum {check}")


main()
