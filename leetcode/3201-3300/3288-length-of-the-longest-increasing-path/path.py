# LeetCode #3288 -- Python mirror of path.kara: the points below and left
# of point k and those above and right of it, each reduced to its
# longest increasing subsequence by patience sorting on y after a sort
# by x with ties by y falling; the answer is the two plus one.
from bisect import bisect_left


def longest_chain(points):
    points.sort(key=lambda p: (p[0], -p[1]))
    tails = []
    for _, y in points:
        place = bisect_left(tails, y)
        if place == len(tails):
            tails.append(y)
        else:
            tails[place] = y
    return len(tails)


def max_path_length(coordinates, k):
    kx, ky = coordinates[k]
    before = []
    after = []
    for x, y in coordinates:
        if x < kx and y < ky:
            before.append((x, y))
        elif x > kx and y > ky:
            after.append((x, y))
    return longest_chain(before) + 1 + longest_chain(after)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def points_of(count, span):
    seen = set()
    points = []
    while len(points) < count:
        x = (next_random() * 32768 + next_random()) % span
        y = (next_random() * 32768 + next_random()) % span
        if (x, y) not in seen:
            seen.add((x, y))
            points.append([x, y])
    return points


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    global seed
    examples = [
        ([[3, 1], [2, 2], [4, 1], [0, 0], [5, 3]], 1),
        ([[2, 1], [7, 0], [5, 6]], 2),
        ([[0, 0]], 0),
        ([[9 - i, 9 - i] for i in range(10)], 4),
        ([[1, 0], [1, 1], [1, 2], [0, 0], [2, 3]], 1),
    ]
    print(show([max_path_length(p, k) for p, k in examples]))
    seed = 3288
    wide = points_of(100000, 1000000000)
    band = []
    for i in range(100000):
        bx = i * 10 + next_random() % 25
        by = i * 10 + next_random() % 25
        band.append([bx, by])
    band_seen = set()
    kept = []
    for p in band:
        if (p[0], p[1]) not in band_seen:
            band_seen.add((p[0], p[1]))
            kept.append(p)
    band = kept
    print(show([max_path_length(wide, 0), max_path_length(wide, 77777), max_path_length(band, 50000)]))
    total = 0
    check = 0
    for _ in range(2000):
        count = 1 + next_random() % 12
        points = points_of(count, 10)
        k = next_random() % count
        length = max_path_length(points, k)
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"2000 random sets: length sum {total}, checksum {check}")


main()
