"""LeetCode #2642: Design Graph With Shortest Path Calculator -- the ★ arm
in Python, benched: lists of outgoing edges, each question answered by
Dijkstra's search with heapq, and the same workload as graph.kara."""

import heapq


class Graph:
    def __init__(self, n, edges):
        self.out = [[] for _ in range(n)]
        for e in edges:
            self.add_edge(e)

    def add_edge(self, edge):
        self.out[edge[0]].append((edge[1], edge[2]))

    def shortest_path(self, a, b):
        dist = [-1] * len(self.out)
        queue = [(0, a)]
        while queue:
            d, u = heapq.heappop(queue)
            if dist[u] >= 0:
                continue
            dist[u] = d
            if u == b:
                return d
            for v, cost in self.out[u]:
                if dist[v] < 0:
                    heapq.heappush(queue, (d + cost, v))
        return -1


def main():
    seed = 2642

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def wide():
        hi = next_random()
        return hi * 32768 + next_random()

    def take():
        i = wide() % len(free)
        free[i], free[-1] = free[-1], free[i]
        return free.pop()

    n = 100
    free = [(u, v) for u in range(n) for v in range(n) if u != v]
    edges = []
    for _ in range(1000):
        u, v = take()
        edges.append([u, v, wide() % 1000000 + 1])
    graph = Graph(n, edges)
    check = 0
    for q in range(60000):
        if q % 100 == 0:
            u, v = take()
            graph.add_edge([u, v, wide() % 1000000 + 1])
        a = next_random() % n
        b = next_random() % n
        check = (check * 31 + graph.shortest_path(a, b) + 1 + q) % 1000000007
    print(f"60000 questions over 100 nodes: checksum {check}")


if __name__ == "__main__":
    main()
