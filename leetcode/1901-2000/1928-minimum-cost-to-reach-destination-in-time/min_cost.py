# LeetCode #1928: Minimum Cost to Reach Destination in Time --
# the ★ arm in Python


def min_cost(max_time, edges, passing_fees):
    n = len(passing_fees)
    none = None
    cost = [[none] * n for _ in range(max_time + 1)]
    cost[0][0] = passing_fees[0]
    for t in range(1, max_time + 1):
        row = cost[t]
        for x, y, time in edges:
            if time <= t:
                back = cost[t - time]
                if back[x] is not None:
                    c = back[x] + passing_fees[y]
                    if row[y] is None or c < row[y]:
                        row[y] = c
                if back[y] is not None:
                    c = back[y] + passing_fees[x]
                    if row[x] is None or c < row[x]:
                        row[x] = c
    found = [cost[t][n - 1] for t in range(max_time + 1) if cost[t][n - 1] is not None]
    return min(found) if found else -1


seed = [1928]


def next_random():
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_map(n, extra, slowest):
    out = []
    for v in range(1, n):
        u = next_random() % v
        out.append([v, u, 1 + next_random() % slowest])
    for _ in range(extra):
        x = next_random() % n
        y = (x + 1 + next_random() % (n - 1)) % n
        out.append([x, y, 1 + next_random() % slowest])
    return out


def main():
    example = [[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]]
    fees = [5, 1, 2, 20, 20, 3]
    print(f"{min_cost(30, example, fees)} {min_cost(29, example, fees)} {min_cost(25, example, fees)}")
    one = [[0, 1, 5]]
    two = [[0, 1, 7], [1, 0, 3]]
    ways = [[0, 1, 5], [1, 3, 5], [0, 2, 1], [2, 3, 1]]
    ways_fees = [1, 1, 100, 1]
    print(f"{min_cost(5, one, [1, 1])} {min_cost(4, one, [1, 1])} {min_cost(5, two, [1, 1])} {min_cost(10, ways, ways_fees)} {min_cost(9, ways, ways_fees)}")
    line = [[v, v + 1, 1] for v in range(999)]
    line.append([0, 999, 1000])
    line_fees = [1 + next_random() % 1000 for _ in range(1000)]
    wide = random_map(1000, 1, 10)
    wide_fees = [1 + next_random() % 1000 for _ in range(1000)]
    ladder = []
    for i in range(499):
        ladder.append([i, i + 1, 1 + next_random() % 2])
        ladder.append([500 + i, 501 + i, 1 + next_random() % 2])
    ladder.append([0, 500, 1])
    ladder.append([499, 999, 1])
    ladder_fees = [1 + next_random() % 1000 for _ in range(1000)]
    print(f"the most: {min_cost(1000, line, line_fees)} {min_cost(1000, wide, wide_fees)} {min_cost(1000, ladder, ladder_fees)}")
    none = 0
    check = 0
    for _ in range(3000):
        n = 2 + next_random() % 6
        extra = next_random() % 5
        m = random_map(n, extra, 6)
        f = [1 + next_random() % 20 for _ in range(n)]
        max_time = 1 + next_random() % 20
        got = min_cost(max_time, m, f)
        if got == -1:
            none += 1
        check = (check * 31 + got + 2) % 1000000007
    print(f"3000 random cases: {none} with no way in time, checksum {check}")


main()
