# LeetCode #3025: Find the Number of Ways to Place People I -- the
# Python mirror of place.kara: the points sorted by x rising and y
# falling, and walking on from each A, a point no higher than A counted
# when it stands above every such point already passed.


def number_of_pairs(points):
    pts = sorted(points, key=lambda p: (p[0], -p[1]))
    n = len(pts)
    pairs = 0
    for i in range(n):
        top = pts[i][1]
        highest = -1
        for j in range(i + 1, n):
            y = pts[j][1]
            if y <= top and y > highest:
                pairs += 1
                highest = y
    return pairs


def main():
    first = number_of_pairs([[1, 1], [2, 2], [3, 3]])
    second = number_of_pairs([[6, 2], [4, 4], [2, 6]])
    third = number_of_pairs([[3, 1], [1, 3], [1, 1]])
    print(f"{first} {second} {third}")
    stairs = [[i, 49 - i] for i in range(50)]
    line = [[7, (i * 17) % 50] for i in range(50)]
    print(f"{number_of_pairs(stairs)} {number_of_pairs(line)}")
    seed = 3025

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        side = [3, 8, 51][nr() % 3]
        n = 2 + nr() % min(side * side - 1, 29)
        seen = [False] * (side * side)
        points = []
        while len(points) < n:
            x = nr() % side
            y = nr() % side
            if not seen[x * side + y]:
                seen[x * side + y] = True
                points.append([x, y])
        pairs = number_of_pairs(points)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"20000 random sets: {total} pairs, checksum {check}")


main()
