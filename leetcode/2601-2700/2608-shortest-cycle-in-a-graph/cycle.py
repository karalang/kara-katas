"""LeetCode #2608: Shortest Cycle in a Graph -- the Python mirror of the
★ arm: a breadth-first search from every vertex, an edge to a vertex
already reached (other than the parent) closing a cycle of at most
dist[u] + dist[v] + 1."""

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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_edges(n, m, seed):
    seen = set()
    edges = []
    while len(edges) < m:
        u = next_random(seed) % n
        v = next_random(seed) % n
        if u != v and u * n + v not in seen:
            seen.add(u * n + v)
            seen.add(v * n + u)
            edges.append((u, v))
    return edges


def show(edges):
    return "[" + ", ".join(f"({u}, {v})" for u, v in edges) + "]"


def main():
    fixed = [
        (7, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 6), (6, 3)]),
        (4, [(0, 1), (0, 2)]),
        (3, [(0, 1), (1, 2), (2, 0)]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)]),
    ]
    for n, edges in fixed:
        print(f"n {n}, {show(edges)} -> {find_shortest_cycle(n, edges)}")
    ring = [(i, (i + 1) % 200) for i in range(200)]
    print(f"a ring of 200 -> {find_shortest_cycle(200, ring)}")
    seed = [2608]
    for count, most in [(2000, 8), (3, 1000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = most if count == 3 else next_random(seed) % (most - 1) + 2
            m = 1000 if count == 3 else next_random(seed) % min(n * (n - 1) // 2, 2 * n) + 1
            edges = random_edges(n, m, seed)
            answer = find_shortest_cycle(n, edges)
            total += answer
            check = (check * 31 + answer + 1) % 1000000007
        print(f"{count} graphs of up to {most} vertices: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
