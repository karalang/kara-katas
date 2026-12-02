# LeetCode #3112 -- the ★ arm's mirror: Dijkstra with a heap of
# (time, node), an arrival kept only while it is earlier than the
# node's deadline.

import heapq


def minimum_time(n, edges, disappear):
    adjacent = [[] for _ in range(n)]
    for u, v, length in edges:
        adjacent[u].append((v, length))
        adjacent[v].append((u, length))
    time = [-1] * n
    time[0] = 0
    queue = [(0, 0)]
    while queue:
        t, u = heapq.heappop(queue)
        if t > time[u]:
            continue
        for v, length in adjacent[u]:
            arrive = t + length
            if arrive < disappear[v] and (time[v] == -1 or arrive < time[v]):
                time[v] = arrive
                heapq.heappush(queue, (arrive, v))
    return time


seed = 3112


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fold(answers):
    check = 0
    for a in answers:
        check = (check * 31 + a + 1) % 1000000007
    return sum(answers), check


def show(times):
    return "[" + ", ".join(str(t) for t in times) + "]"


def main():
    edges = [[0, 1, 2], [1, 2, 1], [0, 2, 4]]
    first = minimum_time(3, edges, [1, 1, 5])
    second = minimum_time(3, edges, [1, 3, 5])
    third = minimum_time(2, [[0, 1, 1]], [1, 1])
    print(f"{show(first)} {show(second)} {show(third)}")
    n = 3000
    wide = []
    for _ in range(6000):
        u = next_random() % n
        v = next_random() % n
        wide.append([u, v, 1 + next_random() % 1000])
    deadlines = [1 + next_random() % 20000 for _ in range(n)]
    wide_sum, wide_check = fold(minimum_time(n, wide, deadlines))
    print(f"{n} nodes: time sum {wide_sum}, checksum {wide_check}")
    total = 0
    check = 0
    for _ in range(5000):
        n = 1 + next_random() % 12
        m = next_random() % 21
        edges = []
        for _ in range(m):
            u = next_random() % n
            v = next_random() % n
            edges.append([u, v, 1 + next_random() % 10])
        disappear = [1 + next_random() % 30 for _ in range(n)]
        s, c = fold(minimum_time(n, edges, disappear))
        total += s
        check = (check * 31 + c) % 1000000007
    print(f"5000 random graphs: time sum {total}, checksum {check}")


main()
