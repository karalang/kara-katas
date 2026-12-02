# LeetCode #2662: Minimum Cost of a Path With Special Roads -- the ★ arm
# in Python: Dijkstra over the road ends, the nearest unsettled one picked
# by a scan. Prints the same lines as roads.kara.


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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def between(lo, hi):
    a = next_random()
    b = next_random()
    return lo + (a * 32768 + b) % (hi - lo + 1)


def show(v):
    if isinstance(v, list):
        return "[" + ", ".join(show(x) for x in v) + "]"
    return str(v)


def main():
    global seed
    fixed = [
        ([1, 1], [4, 5], [[1, 2, 3, 3, 2], [3, 4, 4, 5, 1]]),
        ([3, 2], [5, 7], [[5, 7, 3, 2, 1], [3, 2, 3, 4, 4], [3, 3, 5, 5, 5], [3, 4, 5, 6, 6]]),
        ([1, 1], [10, 4], [[4, 2, 1, 1, 3], [1, 2, 7, 4, 4], [10, 3, 6, 1, 2], [6, 1, 1, 2, 3]]),
        ([2, 3], [2, 3], [[2, 3, 2, 3, 1]]),
        ([1, 1], [5, 5], [[1, 1, 5, 5, 9]]),
        ([1, 1], [20, 20], [[1, 2, 10, 10, 1], [10, 11, 20, 19, 1]]),
        ([1, 1], [9, 9], [[1, 2, 9, 1, 1], [9, 2, 1, 9, 1], [1, 8, 9, 9, 1]]),
    ]
    for start, target, roads in fixed:
        print(f"{show(start)} {show(target)} {show(roads)} -> {minimum_cost(start, target, roads)}")
    seed = 2662
    for count, most, span, dearest in [(2000, 8, 20, 30), (3, 80, 100000, 100000)]:
        total = 0
        check = 0
        for _ in range(count):
            k = most if count == 3 else between(1, most)
            sx = between(1, span)
            sy = between(1, span)
            tx = between(sx, span)
            ty = between(sy, span)
            roads = []
            for _ in range(k):
                x1 = between(sx, tx)
                y1 = between(sy, ty)
                x2 = between(sx, tx)
                y2 = between(sy, ty)
                cost = between(1, dearest)
                roads.append([x1, y1, x2, y2, cost])
            answer = minimum_cost([sx, sy], [tx, ty], roads)
            total += answer
            check = (check * 1009 + answer) % 1000000007
        print(f"{count} cases of up to {most} roads: total {total}, checksum {check}")


main()
