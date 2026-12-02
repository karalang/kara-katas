# LeetCode #2646: Minimize the Total Price of the Trips -- the ★ arm in
# Python, benched: each trip's path counted by a depth-first search that
# reports whether it reached the end, the cheapest cost of every subtree
# with its root at full price or halved, and the same workload as
# price.kara.
import sys

sys.setrecursionlimit(100000)

seed = 2646


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def walk(adj, v, parent, end, count):
    if v == end:
        count[v] += 1
        return True
    for u in adj[v]:
        if u != parent and walk(adj, u, v, end, count):
            count[v] += 1
            return True
    return False


def cheapest(adj, v, parent, cost):
    full = cost[v]
    half = cost[v] // 2
    for u in adj[v]:
        if u != parent:
            f, h = cheapest(adj, u, v, cost)
            full += min(f, h)
            half += f
    return full, half


def minimum_total_price(n, edges, price, trips):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    count = [0] * n
    for a, b in trips:
        walk(adj, a, -1, b, count)
    cost = [count[v] * price[v] for v in range(n)]
    return min(cheapest(adj, 0, -1, cost))


def main():
    n = 5000
    edges = []
    for v in range(1, n):
        hi = next_random()
        edges.append([(hi * 32768 + next_random()) % v, v])
    price = [2 * (next_random() % 500 + 1) for _ in range(n)]
    check = 0
    for p in range(200):
        for _ in range(10):
            v = next_random() % n
            price[v] = 2 * (next_random() % 500 + 1)
        trips = []
        for _ in range(100):
            a = next_random() % n
            trips.append([a, next_random() % n])
        check = (check * 1009 + minimum_total_price(n, edges, price, trips) + p) % 1000000007
    print(f"200 passes over a tree of 5000 nodes: checksum {check}")


main()
