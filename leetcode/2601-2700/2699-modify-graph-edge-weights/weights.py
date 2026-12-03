# LeetCode #2699: Modify Graph Edge Weights -- mirror of the ★ arm,
# weights.kara. With every -1 edge at 2 * 10^9 the shortest path must not
# be shorter than the target; then the -1 edges are set to 1 one at a
# time, and the first that brings the shortest path to the target or below
# is raised by the difference, the rest staying at 2 * 10^9.
import heapq

BIG = 2000000000


def shortest(n, edges, source, destination):
    adj = [[] for _ in range(n)]
    for a, b, w in edges:
        adj[a].append((b, w))
        adj[b].append((a, w))
    dist = [None] * n
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, v = heapq.heappop(heap)
        if d > dist[v]:
            continue
        for u, w in adj[v]:
            nd = d + w
            if dist[u] is None or nd < dist[u]:
                dist[u] = nd
                heapq.heappush(heap, (nd, u))
    return dist[destination] if dist[destination] is not None else BIG * 1000


def modified_graph_edges(n, edges, source, destination, target):
    out = [[a, b, w if w != -1 else BIG] for a, b, w in edges]
    d = shortest(n, out, source, destination)
    if d < target:
        return []
    if d == target:
        return out
    for k, (a, b, w) in enumerate(edges):
        if w != -1:
            continue
        out[k][2] = 1
        d = shortest(n, out, source, destination)
        if d <= target:
            out[k][2] += target - d
            return out
    return []


seed = 2699


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(most, extra, top, targets):
    n = most if most == 40 else next_random() % most + 2
    edges = []
    linked = set()
    for v in range(1, n):
        p = next_random() % v
        linked.add((p, v))
        edges.append((p, v))
    for a in range(n):
        for b in range(a + 1, n):
            if (a, b) not in linked and next_random() % extra == 0:
                edges.append((a, b))
    out = []
    for a, b in edges:
        w = -1 if next_random() % 3 == 0 else next_random() % top + 1
        out.append([a, b, w] if next_random() % 2 == 0 else [b, a, w])
    source = next_random() % n
    destination = (source + 1 + next_random() % (n - 1)) % n
    target = next_random() % targets + 1
    return n, out, source, destination, target


def valid(n, edges, got, source, destination, target):
    if len(got) != len(edges):
        return False
    for (a, b, w), (x, y, v) in zip(edges, got):
        if (a, b) != (x, y) or (w != -1 and v != w) or not 1 <= v <= BIG:
            return False
    return shortest(n, got, source, destination) == target


def main():
    fixed = [
        (5, [[4, 1, -1], [2, 0, -1], [0, 3, -1], [4, 3, -1]], 0, 1, 5),
        (3, [[0, 1, -1], [0, 2, 5]], 0, 2, 6),
        (4, [[1, 0, 4], [1, 2, 3], [2, 3, 5], [0, 3, -1]], 0, 2, 6),
        (2, [[0, 1, -1]], 0, 1, 7),
        (2, [[0, 1, 3]], 0, 1, 4),
        (3, [[0, 1, 2], [1, 2, -1], [0, 2, 9]], 0, 2, 9),
    ]
    for n, edges, s, d, t in fixed:
        got = modified_graph_edges(n, edges, s, d, t)
        if not got:
            print(f"{n} {edges} {s} -> {d} at {t}: impossible")
        else:
            print(f"{n} {edges} {s} -> {d} at {t}: possible, {'valid' if valid(n, edges, got, s, d, t) else 'INVALID'}")
    for count, most, extra, top, targets in [(2000, 6, 4, 10, 20), (3, 40, 40, 10, 200)]:
        possible = invalid = check = 0
        for _ in range(count):
            n, edges, s, d, t = draw(most, extra, top, targets)
            got = modified_graph_edges(n, edges, s, d, t)
            if got:
                possible += 1
                if not valid(n, edges, got, s, d, t):
                    invalid += 1
            check = (check * 1009 + (2 if got else 1) + t) % 1000000007
        print(f"{count} graphs of up to {most if most == 40 else most + 1} nodes: {possible} possible, {invalid} invalid, checksum {check}")


main()
