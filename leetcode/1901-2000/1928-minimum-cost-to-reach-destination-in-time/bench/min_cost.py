# LeetCode #1928: Minimum Cost to Reach Destination in Time -- bench: the ★
# arm over 20 maps of 1000 cities and 1000 roads built once, 100 calls


def min_cost(max_time, edges, passing_fees):
    n = len(passing_fees)
    none = 1 << 62
    cost = [[none] * n for _ in range(max_time + 1)]
    cost[0][0] = passing_fees[0]
    for t in range(1, max_time + 1):
        row = cost[t]
        for x, y, time in edges:
            if time <= t:
                back = cost[t - time]
                if back[x] != none and back[x] + passing_fees[y] < row[y]:
                    row[y] = back[x] + passing_fees[y]
                if back[y] != none and back[y] + passing_fees[x] < row[x]:
                    row[x] = back[y] + passing_fees[x]
    best = min(cost[t][n - 1] for t in range(max_time + 1))
    return -1 if best == none else best


seed = [1928]


def next_random():
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def map_of():
    out = []
    for v in range(1, 1000):
        u = next_random() % v
        out.append((v, u, 1 + next_random() % 10))
    x = next_random() % 1000
    y = (x + 1 + next_random() % 999) % 1000
    out.append((x, y, 1 + next_random() % 10))
    return out


def main():
    maps = []
    fees = []
    for _ in range(20):
        maps.append(map_of())
        fees.append([1 + next_random() % 1000 for _ in range(1000)])
    check = 0
    for i in range(100):
        k = (check + i) % 20
        max_time = 500 + (check + 7 * i) % 501
        got = min_cost(max_time, maps[k], fees[k])
        check = (check * 31 + got + 2) % 1000000007
    print(f"100 calls: checksum {check}")


main()
