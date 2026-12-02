# LeetCode #3027: Find the Number of Ways to Place People II -- the
# bench twin of people.kara: the points sorted by x rising and y
# falling, and walking on from each A, a point no higher than A counted
# when it stands above every such point already passed.


def number_of_pairs(points):
    pts = sorted(points, key=lambda p: (p[0], -p[1]))
    n = len(pts)
    pairs = 0
    for i in range(n):
        top = pts[i][1]
        highest = -(1 << 63)
        for j in range(i + 1, n):
            y = pts[j][1]
            if y <= top and y > highest:
                pairs += 1
                highest = y
    return pairs


def main():
    count, n, rounds = 20, 1000, 5
    seed = 3027

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        seen = set()
        points = []
        while len(points) < n:
            hi = nr()
            lo = nr()
            x = (hi << 15 | lo) % 2000000001 - 1000000000
            hi = nr()
            lo = nr()
            y = (hi << 15 | lo) % 2000000001 - 1000000000
            if (x, y) not in seen:
                seen.add((x, y))
                points.append([x, y])
        cases.append(points)
    check = 0
    for rnd in range(rounds):
        for points in cases:
            check = (check * 31 + number_of_pairs(points) + rnd) % 1000000007
    print(f"{count} sets of {n} points, {rounds} rounds: checksum {check}")


main()
