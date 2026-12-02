# LeetCode #3009: Maximum Number of Intersections on the Chart -- the
# bench twin of chart.kara: heights doubled, each segment a half-open
# coverage opening at +1 and closing at -1, the events sorted and swept.


def max_intersection_count(y):
    n = len(y)
    events = []
    for i in range(n - 1):
        a, b = 2 * y[i], 2 * y[i + 1]
        last = 1 if i == n - 2 else 0
        if a < b:
            events.append((a, 1))
            events.append((b + last, -1))
        else:
            events.append((b + 1 - last, 1))
            events.append((a + 1, -1))
    events.sort()
    running = 0
    best = 0
    for _, step in events:
        running += step
        best = max(best, running)
    return best


seed = 3009


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n, rounds = 20, 100000, 3
    charts = []
    for c in range(count):
        top = [10, 1000, 1000000000][c % 3]
        y = []
        while len(y) < n:
            h = 1 + (next_random() * 65536 + next_random()) % top
            if not y or y[-1] != h:
                y.append(h)
        charts.append(y)
    check = 0
    for rnd in range(rounds):
        for y in charts:
            check = (check * 31 + max_intersection_count(y) + rnd) % 1000000007
    print(f"{count} charts of {n} points, {rounds} rounds: checksum {check}")


main()
