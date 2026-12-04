# LeetCode #1840: Maximum Building Height -- the bench in Python: the ★ arm over
# 100 calls on the first 50000 to 99999 of one list of 10^5 restrictions on
# 10^9 buildings, built once out of order, with limits up to 10^9, each
# run's length drawn from the checksum so far. Each call copies its run, a
# list of two-number lists, as the arm takes its list by value.


def max_building(n, restrictions):
    limits = sorted([(r[0], r[1]) for r in restrictions] + [(1, 0)])
    limits = [list(l) for l in limits]
    m = len(limits)
    for i in range(1, m):
        gap = limits[i][0] - limits[i - 1][0]
        limits[i][1] = min(limits[i][1], limits[i - 1][1] + gap)
    for i in range(m - 2, -1, -1):
        gap = limits[i + 1][0] - limits[i][0]
        limits[i][1] = min(limits[i][1], limits[i + 1][1] + gap)
    best = 0
    for i in range(1, m):
        left, low = limits[i - 1]
        right, high = limits[i]
        gap = right - left
        peak = max(low, high) + (gap - abs(low - high)) // 2
        best = max(best, peak)
    last, height = limits[m - 1]
    return max(best, height + n - last)


def main():
    seed = 1840

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    base = []
    for k in range(100000):
        slot = k * 7919 % 100000
        i = 2 + slot * 9999 + next_random() % 9999
        hi = next_random()
        base.append([i, (hi * 32768 + next_random()) % 1000000001])
    check = 0
    for call in range(100):
        n = 50000 + (check + call) % 50000
        check = (check * 31 + max_building(1000000000, [r[:] for r in base[:n]])) % 1000000007
    print(f"100 calls: checksum {check}")


main()
