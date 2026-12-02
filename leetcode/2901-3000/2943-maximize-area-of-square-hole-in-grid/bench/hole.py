# LeetCode #2943: Maximize Area of Square Hole in Grid -- bench mirror of
# hole.kara (★): each bar list sorted, the longest run found in one scan.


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


def random_bars():
    bars = []
    x = 2
    while len(bars) < 100:
        bars.append(x)
        x += 1 + next_random() % 2
    for i in range(len(bars) - 1, 0, -1):
        j = next_random() % (i + 1)
        bars[i], bars[j] = bars[j], bars[i]
    return bars


def main():
    count = 20000
    rounds = 20
    n = 1000000000
    cases = []
    for _ in range(count):
        h_bars = random_bars()
        v_bars = random_bars()
        cases.append((h_bars, v_bars))
    check = 0
    for rnd in range(rounds):
        for h_bars, v_bars in cases:
            check = (check * 31 + maximize_square_hole_area(n, n, h_bars, v_bars) + rnd) % 1000000007
    print(f"{count} grids of 100 bars each way, {rounds} rounds: checksum {check}")


main()
