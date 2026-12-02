# LeetCode #3009: Maximum Number of Intersections on the Chart -- mirrors
# chart.kara: heights doubled, each segment a half-open coverage opening
# at +1 and closing at -1, the events sorted and swept.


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


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    first = max_intersection_count([1, 2, 1, 2, 1, 3, 2])
    second = max_intersection_count([2, 1, 3, 4, 5])
    print(f"{first} {second}")
    n = 100000
    zigzag = [1 + i % 2 for i in range(n)]
    climb = list(range(1, n + 1))
    peak = [i + 1 if i < n // 2 else n - i for i in range(n)]
    print(f"{max_intersection_count(zigzag)} {max_intersection_count(climb)} {max_intersection_count(peak)}")
    seed = [3009]
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random(seed) % 99
        top = [3, 10, 1000000000][next_random(seed) % 3]
        y = []
        while len(y) < n:
            h = 1 + (next_random(seed) * 65536 + next_random(seed)) % top
            if not y or y[-1] != h:
                y.append(h)
        most = max_intersection_count(y)
        total += most
        check = (check * 31 + most) % 1000000007
    print(f"2000 random charts: {total} points, checksum {check}")


main()
