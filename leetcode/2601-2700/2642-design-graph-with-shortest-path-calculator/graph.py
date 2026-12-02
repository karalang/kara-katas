"""LeetCode #2642: Design Graph With Shortest Path Calculator -- the Python
mirror of the ★ arm: lists of outgoing edges, and each question answered
by Dijkstra's search with a heap, stopping when the target is settled."""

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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def wide(seed):
    hi = next_random(seed)
    return hi * 32768 + next_random(seed)


def answers(n, edges, steps):
    graph = Graph(n, edges)
    out = []
    for kind, a, b, cost in steps:
        if kind == 0:
            graph.add_edge([a, b, cost])
        else:
            out.append(graph.shortest_path(a, b))
    return out


def scenario(n, m, s, top, seed):
    free = [(u, v) for u in range(n) for v in range(n) if u != v]

    def take():
        i = wide(seed) % len(free)
        free[i], free[-1] = free[-1], free[i]
        return free.pop()

    edges = []
    for _ in range(m):
        if not free:
            break
        u, v = take()
        edges.append([u, v, next_random(seed) % top + 1])
    steps = []
    for _ in range(s):
        if free and next_random(seed) % 2 == 0:
            u, v = take()
            steps.append((0, u, v, next_random(seed) % top + 1))
        else:
            a = next_random(seed) % n
            steps.append((1, a, next_random(seed) % n, 0))
    return edges, steps


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    example_edges = [[0, 2, 5], [0, 1, 2], [1, 2, 1], [3, 0, 3]]
    print(f"example -> {show(answers(4, example_edges, [(1, 3, 2, 0), (1, 0, 3, 0), (0, 1, 3, 4), (1, 0, 3, 0)]))}")
    print(f"one node -> {show(answers(1, [], [(1, 0, 0, 0)]))}")
    chain = [[0, 1, 10], [1, 2, 10]]
    print(f"shortcut -> {show(answers(3, chain, [(1, 0, 2, 0), (1, 2, 0, 0), (0, 0, 2, 7), (1, 0, 2, 0)]))}")
    seed = [2642]
    for count, most, m, s, top in [(1000, 8, 12, 20, 9), (3, 100, 1000, 200, 1000000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = most if count == 3 else next_random(seed) % most + 1
            edges, steps = scenario(n, m, s, top, seed)
            for x in answers(n, edges, steps):
                total += x
                check = (check * 31 + x + 1) % 1000000007
        print(f"{count} graphs of up to {most} nodes: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
