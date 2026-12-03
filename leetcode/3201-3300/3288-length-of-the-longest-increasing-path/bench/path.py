# LeetCode #3288 -- the bench, in Python, the same as path.kara: the
# points below and left of point k and those above and right of it, each
# reduced to its longest increasing subsequence by patience sorting on y
# after a sort by x with ties by y falling; the answer is the two plus
# one.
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


def main():
    global seed
    # 10 sets of 100000 points, the constraints' most: x distinct by
    # construction and out of order, y up to 10^9, each asked for 8 k
    # drawn among them, all drawn before any is answered
    seed = 3288
    sets = []
    for _ in range(10):
        points = []
        for i in range(100000):
            x = (i * 7919) % 100000 * 10000 + next_random() % 10000
            y = (next_random() * 32768 + next_random()) % 1000000000
            points.append([x, y])
        sets.append((points, [next_random() % 100000 for _ in range(8)]))
    total = 0
    check = 0
    for points, ks in sets:
        for k in ks:
            length = max_path_length(points, k)
            total += length
            check = (check * 31 + length) % 1000000007
    print(f"10 sets of 100000 points, 8 k each: length sum {total}, checksum {check}")


main()
