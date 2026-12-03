# LeetCode #2699: Modify Graph Edge Weights -- the ★ arm in Python, benched:
# every -1 edge first at 2 * 10^9, then set to 1 one at a time until the
# shortest path reaches the target, the same workload as weights.kara.
import heapq

BIG = 2000000000


def shortest(n, edges, source, destination):
    adj = [[] for _ in range(n)]
    for a, b, w in edges:
        adj[a].append((b, w))
        adj[b].append((a, w))
    dist = [BIG * 1000] * n
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, v = heapq.heappop(heap)
        if d > dist[v]:
            continue
        for u, w in adj[v]:
            if d + w < dist[u]:
                dist[u] = d + w
                heapq.heappush(heap, (d + w, u))
    return dist[destination]


def modified_graph_edges(n, edges, source, destination, target):
    out = [[a, b, BIG if w == -1 else w] for a, b, w in edges]
    d = shortest(n, out, source, destination)
    if d < target:
        return []
    if d == target:
        return out
    for k in range(len(edges)):
        if edges[k][2] != -1:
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


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def main():
    # a graph of 150 nodes and up to 600 edges, one in six of them -1,
    # built once; then 1000 passes, each asking for a random source,
    # destination and target, the weights of every answer and the pass
    # folded into the checksum
    n = 150
    used = [False] * (n * n)
    edges = []
    for _ in range(600):
        a = place(n)
        b = place(n)
        if a == b or used[a * n + b]:
            continue
        used[a * n + b] = True
        used[b * n + a] = True
        w = -1 if place(6) == 0 else 1 + place(1000)
        edges.append([a, b, w])
    check = 0
    for p in range(1000):
        source = place(n)
        destination = (source + 1 + place(n - 1)) % n
        target = 1 + place(800)
        out = modified_graph_edges(n, edges, source, destination, target)
        s = len(out)
        for e in out:
            s += e[2]
        check = (check * 1009 + s % 1000000007 + p) % 1000000007
    print(f"1000 passes over {len(edges)} edges: checksum {check}")


main()
