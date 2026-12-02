# LeetCode #3123 -- the ★ arm's mirror: Dijkstra from node 0 and from node
# n - 1 with a heap of (distance, node); an edge lies on a shortest path
# when the distance to one end, its weight and the distance from the
# other end add up to the shortest.

import heapq

NONE = 2**63 - 1


def distances(n, around, start):
    dist = [NONE] * n
    dist[start] = 0
    queue = [(0, start)]
    while queue:
        d, u = heapq.heappop(queue)
        if d > dist[u]:
            continue
        for v, w in around[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(queue, (d + w, v))
    return dist


def find_answer(n, edges):
    around = [[] for _ in range(n)]
    for a, b, w in edges:
        around[a].append((b, w))
        around[b].append((a, w))
    start = distances(n, around, 0)
    end = distances(n, around, n - 1)
    shortest = start[n - 1]

    def through(x, y, w):
        return start[x] != NONE and end[y] != NONE and start[x] + w + end[y] == shortest

    return [shortest != NONE and (through(a, b, w) or through(b, a, w)) for a, b, w in edges]


seed = 3123


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n, m = 6, 30000, 150000
    graphs = []
    for _ in range(count):
        edges = []
        while len(edges) < m:
            a = next_random() % n
            b = next_random() % n
            if a != b:
                edges.append([a, b, 1 + next_random() % 4])
        graphs.append(edges)
    check = 0
    for edges in graphs:
        on = find_answer(n, edges)
        for i, x in enumerate(on):
            if x:
                check = (check * 31 + i + 1) % 1000000007
    print(f"{count} graphs of {n} nodes and {m} edges: checksum {check}")


main()
