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


def draw_case(n, limit, letters):
    points = []
    s = []
    for _ in range(n):
        x = coordinate(limit)
        y = coordinate(limit)
        points.append([x, y])
        s.append(chr(ord('a') + next_random() % letters))
    return points, ''.join(s)


def main():
    first = max_points_inside_square([[2, 2], [-1, -2], [-4, 4], [-3, 1], [3, -3]], "abdca")
    second = max_points_inside_square([[1, 1], [-2, -2], [-2, 2]], "abb")
    third = max_points_inside_square([[1, 1], [-1, -1], [2, -2]], "ccd")
    print(f"{first} {second} {third}")
    points, s = draw_case(100000, 1000000000, 26)
    print(f"100000 points: {max_points_inside_square(points, s)}")
    check = 0
    total = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        letters = 1 + next_random() % 6
        points, s = draw_case(n, 5, letters)
        got = max_points_inside_square(points, s)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: {total} points in all, checksum {check}")


main()
