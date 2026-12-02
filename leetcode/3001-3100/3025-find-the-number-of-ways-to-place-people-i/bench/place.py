# LeetCode #3025: Find the Number of Ways to Place People I -- the bench
# twin of place.kara: the points sorted by x rising and y falling, and
# walking on from each A, a point no higher than A counted when it
# stands above every such point already passed.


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
    count, n, rounds = 20000, 50, 5
    seed = 3025

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        seen = [False] * (51 * 51)
        points = []
        while len(points) < n:
            x = nr() % 51
            y = nr() % 51
            if not seen[x * 51 + y]:
                seen[x * 51 + y] = True
                points.append([x, y])
        cases.append(points)
    check = 0
    for rnd in range(rounds):
        for points in cases:
            check = (check * 31 + number_of_pairs(points) + rnd) % 1000000007
    print(f"{count} sets of {n} points, {rounds} rounds: checksum {check}")


main()
