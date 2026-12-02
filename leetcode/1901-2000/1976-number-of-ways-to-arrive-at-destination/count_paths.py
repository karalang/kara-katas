# LeetCode #1976: Number of Ways to Arrive at Destination -- the ★ arm in Python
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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_roads(n, extra, most):
    seen = set()
    roads = []
    for v in range(1, n):
        u = next_random() % v
        seen.add(u * n + v)
        roads.append([v, u, 1 + next_random() % most])
    room = n * (n - 1) // 2 - (n - 1)
    left = min(extra, room)
    while left > 0:
        a = next_random() % n
        b = next_random() % n
        if a != b and min(a, b) * n + max(a, b) not in seen:
            seen.add(min(a, b) * n + max(a, b))
            roads.append([a, b, 1 + next_random() % most])
            left -= 1
    for i in range(len(roads) - 1, 0, -1):
        j = next_random() % (i + 1)
        roads[i], roads[j] = roads[j], roads[i]
        if next_random() % 2 == 0:
            r = roads[i]
            roads[i] = [r[1], r[0], r[2]]
    return roads


def diamonds(k):
    roads = []
    for i in range(k):
        s = 3 * i
        roads += [[s, s + 1, 1], [s, s + 2, 1], [s + 1, s + 3, 1], [s + 2, s + 3, 1]]
    return roads


def main():
    global seed
    one = count_paths(7, [[0, 6, 7], [0, 1, 2], [1, 2, 3], [1, 3, 3], [6, 3, 3], [3, 5, 1], [6, 5, 1], [2, 5, 1], [0, 4, 5], [4, 6, 2]])
    two = count_paths(2, [[1, 0, 10]])
    print(f"{one} {two}")
    long = [[i, i + 1, 1000000000] for i in range(199)]
    edges = [
        count_paths(1, []),
        count_paths(3, [[0, 1, 1], [1, 2, 1], [0, 2, 2]]),
        count_paths(3, [[0, 1, 1], [1, 2, 1], [0, 2, 3]]),
        count_paths(4, [[2, 3, 5], [1, 2, 5], [0, 1, 5]]),
        count_paths(10, diamonds(3)),
        count_paths(200, long),
    ]
    print(" ".join(str(e) for e in edges))
    seed = 1976
    ladder = diamonds(66) + [[198, 199, 1]]
    full = [[j, i, j - i] for i in range(200) for j in range(i + 1, 200)]
    random = random_roads(200, 2801, 3)
    print(f"the most: {count_paths(200, ladder)} {count_paths(200, full)} {count_paths(200, random)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        extra = next_random() % 9
        roads = random_roads(n, extra, 3)
        check = (check * 31 + count_paths(n, roads)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
