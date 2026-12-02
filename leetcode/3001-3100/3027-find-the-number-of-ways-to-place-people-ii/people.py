# LeetCode #3027: Find the Number of Ways to Place People II -- the
# Python mirror of people.kara: the points sorted by x rising and y
# falling, and walking on from each A, a point no higher than A counted
# when it stands above every such point already passed.


def number_of_pairs(points):
    pts = sorted(points, key=lambda p: (p[0], -p[1]))
    n = len(pts)
    pairs = 0
    for i in range(n):
        top = pts[i][1]
        highest = None
        for j in range(i + 1, n):
            y = pts[j][1]
            if y <= top and (highest is None or y > highest):
                pairs += 1
                highest = y
    return pairs


def main():
    seed = 3027

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def random_points(n, side):
        seen = set()
        points = []
        while len(points) < n:
            hi = nr()
            lo = nr()
            x = (hi << 15 | lo) % side - side // 2
            hi = nr()
            lo = nr()
            y = (hi << 15 | lo) % side - side // 2
            if (x, y) not in seen:
                seen.add((x, y))
                points.append([x, y])
        return points

    first = number_of_pairs([[1, 1], [2, 2], [3, 3]])
    second = number_of_pairs([[6, 2], [4, 4], [2, 6]])
    third = number_of_pairs([[3, 1], [1, 3], [1, 1]])
    print(f"{first} {second} {third}")
    stairs = [[i * 1000000 - 500000000, 500000000 - i * 1000000] for i in range(1000)]
    line = [[-7, (i * 617) % 1000 * 1000000] for i in range(1000)]
    scattered = random_points(1000, 2000000001)
    print(f"{number_of_pairs(stairs)} {number_of_pairs(line)} {number_of_pairs(scattered)}")
    total = 0
    check = 0
    for _ in range(20000):
        side = [3, 8, 2000000001][nr() % 3]
        n = 2 + nr() % min(side * side - 1, 29)
        pairs = number_of_pairs(random_points(n, side))
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"20000 random sets: {total} pairs, checksum {check}")


main()
