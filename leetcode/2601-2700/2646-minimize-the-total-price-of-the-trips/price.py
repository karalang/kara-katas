# LeetCode #2646: Minimize the Total Price of the Trips -- Python mirror
# of the ★ arm. Each trip's path is found by a depth-first search from its
# start that reports whether it reached the end, counting every node on
# the way back; then a depth-first search over the tree gives, for each
# node, the cheapest cost of its subtree with the node at full price or
# halved, a halved node's children all at full price.
import sys

sys.setrecursionlimit(10000)


def minimum_total_price(n, edges, price, trips):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    count = [0] * n

    def walk(v, parent, end):
        if v == end:
            count[v] += 1
            return True
        for u in adj[v]:
            if u != parent and walk(u, v, end):
                count[v] += 1
                return True
        return False

    for a, b in trips:
        walk(a, -1, b)

    def cheapest(v, parent):
        full = count[v] * price[v]
        half = count[v] * price[v] // 2
        for u in adj[v]:
            if u != parent:
                f, h = cheapest(u, v)
                full += min(f, h)
                half += f
        return full, half

    return min(cheapest(0, -1))


def show(v):
    return "[" + ", ".join(show(x) if isinstance(x, list) else str(x) for x in v) + "]"


class Rng:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def main():
    fixed = [
        (4, [[0, 1], [1, 2], [1, 3]], [2, 2, 10, 6], [[0, 3], [2, 1], [2, 3]]),
        (2, [[0, 1]], [2, 2], [[0, 0]]),
        (1, [], [4], [[0, 0], [0, 0]]),
        (3, [[0, 1], [1, 2]], [10, 2, 10], [[0, 2]]),
        (4, [[0, 1], [0, 2], [0, 3]], [4, 8, 8, 8], [[1, 2], [2, 3], [3, 1]]),
        (3, [[0, 1], [0, 2]], [2, 100, 2], [[1, 1], [0, 2]]),
    ]
    for n, edges, price, trips in fixed:
        print(f"{n} {show(edges)} {show(price)} {show(trips)} -> {minimum_total_price(n, edges, price, trips)}")
    rng = Rng(2646)
    for count, most in [(2000, 8), (3, 50)]:
        total = check = 0
        for _ in range(count):
            n = most if count == 3 else rng.next() % most + 1
            edges = []
            for v in range(1, n):
                edges.append([rng.next() % v, v])
            top = 500 if count == 3 else 10
            price = [2 * (rng.next() % top + 1) for _ in range(n)]
            trip_count = 100 if count == 3 else rng.next() % 6 + 1
            trips = []
            for _ in range(trip_count):
                a = rng.next() % n
                trips.append([a, rng.next() % n])
            ans = minimum_total_price(n, edges, price, trips)
            total += ans
            check = (check * 1009 + ans) % 1000000007
        print(f"{count} trees of up to {most} nodes: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
