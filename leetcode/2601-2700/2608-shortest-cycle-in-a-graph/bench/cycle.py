"""LeetCode #2608: Shortest Cycle in a Graph -- the ★ arm in Python,
benched: the same breadth-first search from every vertex, and the same
workload as cycle.kara."""

from collections import deque


def find_shortest_cycle(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    best = n + 1
    for start in range(n):
        dist = [-1] * n
        parent = [-1] * n
        queue = deque([start])
        dist[start] = 0
        while queue:
            u = queue.popleft()
            for v in adj[u]:
                if dist[v] < 0:
                    dist[v] = dist[u] + 1
                    parent[v] = u
                    queue.append(v)
                elif v != parent[u]:
                    best = min(best, dist[u] + dist[v] + 1)
    return -1 if best > n else best


def main():
    seed = 2608

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    n = 1000
    has = [False] * (n * n)

    def fresh_edge():
        while True:
            u = next_random() % n
            v = next_random() % n
            if u != v and not has[u * n + v]:
                has[u * n + v] = True
                has[v * n + u] = True
                return (u, v)

    edges = [fresh_edge() for _ in range(1000)]
    check = 0
    for p in range(20):
        for _ in range(5):
            i = next_random() % 1000
            u, v = edges[i]
            has[u * n + v] = False
            has[v * n + u] = False
            edges[i] = fresh_edge()
        check = (check * 31 + find_shortest_cycle(n, edges) + 1 + p) % 1000000007
    print(f"20 passes over 1000 vertices and 1000 edges: checksum {check}")


if __name__ == "__main__":
    main()
