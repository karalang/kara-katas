# LeetCode #3112 bench -- the ★ arm's mirror: Dijkstra with a heap of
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


def main():
    count, n, m = 4, 100000, 200000
    cases = []
    for _ in range(count):
        edges = []
        for _ in range(m):
            u = (next_random() * 32768 + next_random()) % n
            v = (next_random() * 32768 + next_random()) % n
            edges.append([u, v, 1 + next_random() % 1000])
        disappear = [1 + next_random() % 10000 for _ in range(n)]
        cases.append((edges, disappear))
    check = 0
    for edges, disappear in cases:
        for t in minimum_time(n, edges, disappear):
            check = (check * 31 + t + 1) % 1000000007
    print(f"{count} graphs of {n} nodes and {m} edges: checksum {check}")


main()
