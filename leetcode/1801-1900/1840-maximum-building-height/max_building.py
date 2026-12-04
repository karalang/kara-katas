# LeetCode #1840: Maximum Building Height -- the ★ arm in Python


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


seed = 1840


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    f = max_building
    print(f"{f(5, [[2, 1], [4, 1]])} {f(6, [])} {f(10, [[5, 3], [2, 5], [7, 4], [10, 3]])}")
    print(f"{f(2, [])} {f(10, [[2, 0]])} {f(5, [[3, 100]])} {f(10, [[10, 0]])} {f(10, [[8, 1], [3, 5]])} {f(1000000000, [])}")
    loose = []
    tight = []
    for k in range(100000):
        slot = k * 7919 % 100000
        i = 2 + slot * 9999 + next_random() % 9999
        loose.append([i, (next_random() * 32768 + next_random()) % 1000000001])
        tight.append([i, next_random() % 11])
    print(f"the most: {f(1000000000, loose)} {f(1000000000, tight)}")
    check = 0
    for _ in range(3000):
        n = 2 + next_random() % 19
        picked = []
        for i in range(n, 1, -1):
            if next_random() % 3 == 0:
                picked.append([i, next_random() % 12])
        check = (check * 31 + f(n, picked)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
