# LeetCode #3102 bench -- the ★ arm's mirror: turned 45 degrees, only the four
# extremes of x + y and x - y are worth removing; each such removal's
# spreads measured again over the rest.


def spread_without(points, skip):
    sum_low = None
    for i, p in enumerate(points):
        if i == skip:
            continue
        s, d = p[0] + p[1], p[0] - p[1]
        if sum_low is None:
            sum_low = sum_high = s
            diff_low = diff_high = d
        else:
            sum_low = min(sum_low, s)
            sum_high = max(sum_high, s)
            diff_low = min(diff_low, d)
            diff_high = max(diff_high, d)
    return max(sum_high - sum_low, diff_high - diff_low)


def first_by(n, key, pick):
    best = 0
    for i in range(1, n):
        if pick(key(i), key(best)):
            best = i
    return best


def minimum_distance(points):
    n = len(points)

    def total(i):
        return points[i][0] + points[i][1]

    def diff(i):
        return points[i][0] - points[i][1]

    # Kāra's min_by_key keeps the first least, max_by_key the last greatest
    candidates = [
        first_by(n, total, lambda a, b: a < b),
        first_by(n, total, lambda a, b: a >= b),
        first_by(n, diff, lambda a, b: a < b),
        first_by(n, diff, lambda a, b: a >= b),
    ]
    return min(spread_without(points, c) for c in candidates)


seed = 3102


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def coordinate(limit):
    high = next_random()
    low = next_random()
    return 1 + (high * 32768 + low) % limit


def main():
    count, size = 20, 100000
    cases = []
    for _ in range(count):
        points = []
        for _ in range(size):
            x = coordinate(100000000)
            y = coordinate(100000000)
            points.append([x, y])
        cases.append(points)
    check = 0
    for points in cases:
        check = (check * 31 + minimum_distance(points)) % 1000000007
    print(f"{count} sets of {size} points: checksum {check}")


main()
