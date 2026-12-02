# LeetCode #2662: Minimum Cost of a Path With Special Roads -- the ★ arm
# in Python, benched: Dijkstra over the road ends, the nearest unsettled
# one picked by a scan, the same workload as roads.kara.


def walk(ax, ay, bx, by):
    return abs(ax - bx) + abs(ay - by)


def minimum_cost(start, target, roads):
    k = len(roads)
    dist = [walk(start[0], start[1], r[0], r[1]) + r[4] for r in roads]
    settled = [False] * k
    best = walk(start[0], start[1], target[0], target[1])
    for _ in range(k):
        u = -1
        for i in range(k):
            if not settled[i] and (u == -1 or dist[i] < dist[u]):
                u = i
        settled[u] = True
        ux, uy = roads[u][2], roads[u][3]
        best = min(best, dist[u] + walk(ux, uy, target[0], target[1]))
        for j in range(k):
            if not settled[j]:
                through = dist[u] + walk(ux, uy, roads[j][0], roads[j][1]) + roads[j][4]
                if through < dist[j]:
                    dist[j] = through
    return best


seed = 2662


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def between(lo, hi):
    a = next_random()
    b = next_random()
    return lo + (a * 32768 + b) % (hi - lo + 1)


def draw(span):
    x1 = between(1, span)
    y1 = between(1, span)
    x2 = between(1, span)
    y2 = between(1, span)
    cost = between(1, span)
    return [x1, y1, x2, y2, cost]


def main():
    span = 100000
    k = 1000
    roads = [draw(span) for _ in range(k)]
    start = [1, 1]
    target = [span, span]
    check = 0
    for pass_ in range(100):
        for _ in range(20):
            i = between(0, k - 1)
            roads[i] = draw(span)
        answer = minimum_cost(start, target, roads)
        check = (check * 1009 + answer + pass_) % 1000000007
    print(f"100 passes over 1000 roads: checksum {check}")


main()
