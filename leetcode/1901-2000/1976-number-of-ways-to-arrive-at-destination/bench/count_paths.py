# LeetCode #1976 bench: ten road maps of 200 intersections and 4000 roads
# of times from 1 to 3 drawn once; then 2000 calls of the ★ arm, each on
# the map the checksum so far picks.
import heapq

MOD = 1000000007


def count_paths(n, roads):
    # Dijkstra from 0 over a smallest-first heap of (time, node); each
    # node's ways are the sum of the ways of the nodes it is reached from at
    # its shortest time, settled before it, as a road has a positive time
    adj = [[] for _ in range(n)]
    for a, b, t in roads:
        adj[a].append((b, t))
        adj[b].append((a, t))
    dist = [1 << 63] * n
    ways = [0] * n
    dist[0] = 0
    ways[0] = 1
    queue = [(0, 0)]
    while queue:
        d, u = heapq.heappop(queue)
        if d > dist[u]:
            continue
        for v, t in adj[u]:
            reach = d + t
            if reach < dist[v]:
                dist[v] = reach
                ways[v] = ways[u]
                heapq.heappush(queue, (reach, v))
            elif reach == dist[v]:
                ways[v] = (ways[v] + ways[u]) % MOD
    return ways[n - 1]


seed = 1976


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


# a connected road map: each node from 1 up joined to a random one before
# it, then `extra` more roads between pairs not yet joined
def random_roads(n, extra, most):
    seen = set()
    roads = []
    for v in range(1, n):
        u = next_random() % v
        seen.add(u * n + v)
        roads.append([v, u, 1 + next_random() % most])
    left = extra
    while left > 0:
        a = next_random() % n
        b = next_random() % n
        key = min(a, b) * n + max(a, b)
        if a != b and key not in seen:
            seen.add(key)
            roads.append([a, b, 1 + next_random() % most])
            left -= 1
    return roads


maps = [random_roads(200, 3801, 3) for _ in range(10)]
check = 0
for _ in range(2000):
    check = (check * 31 + count_paths(200, maps[check % 10])) % MOD
print(f"2000 calls: checksum {check}")
