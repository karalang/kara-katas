# LeetCode #3111 -- the ★ arm's mirror: x sorted, the leftmost point
# not yet covered starts a rectangle reaching x + w.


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
    first = min_rectangles_to_cover_points([[2, 1], [1, 0], [1, 4], [1, 8], [3, 5], [4, 6]], 1)
    second = min_rectangles_to_cover_points([[0, 0], [1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6]], 2)
    third = min_rectangles_to_cover_points([[2, 3], [1, 2]], 0)
    print(f"{first} {second} {third}")
    wide = []
    for _ in range(100000):
        high = next_random()
        low = next_random()
        wide.append([(high * 32768 + low) % 1000000001, next_random()])
    counts = [min_rectangles_to_cover_points(wide, w) for w in (0, 10000, 10000000)]
    print(f"{counts[0]} {counts[1]} {counts[2]}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 30
        points = []
        for _ in range(n):
            x = next_random() % 50
            points.append([x, next_random() % 50])
        w = next_random() % 11
        count = min_rectangles_to_cover_points(points, w)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"20000 random point sets: rectangle sum {total}, checksum {check}")


main()
