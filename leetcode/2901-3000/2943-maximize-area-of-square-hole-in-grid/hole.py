# LeetCode #2943: Maximize Area of Square Hole in Grid -- mirror of
# hole.kara (★): each bar list sorted, the longest run of consecutive
# bars found in one scan, the side the shorter run plus one.


def longest_gap(bars):
    s = sorted(bars)
    best = 1
    run = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1] + 1:
            run += 1
        else:
            run = 1
        best = max(best, run)
    return best + 1


def maximize_square_hole_area(n, m, h_bars, v_bars):
    side = min(longest_gap(h_bars), longest_gap(v_bars))
    return side * side


seed = 2943


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_bars(n, most, gap):
    bars = []
    x = 2 + (next_random() * 32768 + next_random()) % n
    while len(bars) < most and x <= n + 1:
        bars.append(x)
        x += 1 + next_random() % gap
    for i in range(len(bars) - 1, 0, -1):
        j = next_random() % (i + 1)
        bars[i], bars[j] = bars[j], bars[i]
    return bars


def main():
    print(f"{maximize_square_hole_area(2, 1, [2, 3], [2])} {maximize_square_hole_area(1, 1, [2], [2])} {maximize_square_hole_area(2, 3, [2, 3], [2, 4])}")
    run = list(range(500, 600))
    spaced = [2 + 2 * i for i in range(100)]
    print(f"{maximize_square_hole_area(10**9, 10**9, run, run)} {maximize_square_hole_area(10**9, 10**9, run, spaced)}")
    total = 0
    check = 0
    for _ in range(20000):
        top = [6, 60, 1000000000][next_random() % 3]
        n = 1 + next_random() % top
        m = 1 + next_random() % top
        gap = [1, 2, 4][next_random() % 3]
        h_bars = random_bars(n, 1 + next_random() % 100, gap)
        v_bars = random_bars(m, 1 + next_random() % 100, gap)
        area = maximize_square_hole_area(n, m, h_bars, v_bars)
        total += area
        check = (check * 31 + area) % 1000000007
    print(f"20000 random grids: area total {total}, checksum {check}")


main()
