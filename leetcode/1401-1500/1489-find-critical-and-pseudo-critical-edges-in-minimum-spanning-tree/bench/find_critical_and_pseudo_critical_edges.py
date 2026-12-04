# LeetCode #1489: Find Critical and Pseudo-Critical Edges in Minimum
# Spanning Tree -- the bench in Python, mirroring the ★ arm: Kruskal's weight
# once, then once for each edge left out and once for each edge taken first.


class Dsu:
    def __init__(self, n):
        self.parent = list(range(n))
        self.parts = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        self.parent[ra] = rb
        self.parts -= 1
        return True


def tree_weight(n, edges, order, skip, force):
    dsu = Dsu(n)
    total = 0
    if force >= 0:
        dsu.union(edges[force][0], edges[force][1])
        total += edges[force][2]
    for i in order:
        if i != skip and dsu.union(edges[i][0], edges[i][1]):
            total += edges[i][2]
    return total if dsu.parts == 1 else None


def find_critical_and_pseudo_critical_edges(n, edges):
    order = sorted(range(len(edges)), key=lambda i: edges[i][2])
    best = tree_weight(n, edges, order, -1, -1)
    critical, pseudo = [], []
    for i in range(len(edges)):
        if tree_weight(n, edges, order, i, -1) != best:
            critical.append(i)
        elif tree_weight(n, edges, order, -1, i) == best:
            pseudo.append(i)
    return [critical, pseudo]


def main():
    seed = 1489

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    n = 100
    edges = []
    joined = set()
    for v in range(1, n):
        u = next_random() % v
        joined.add((u, v))
        edges.append([u, v, 1 + next_random() % 50])
    while len(edges) < 200:
        a = next_random() % n
        b = next_random() % n
        pair = (a, b) if a < b else (b, a)
        if a != b and pair not in joined:
            joined.add(pair)
            edges.append([pair[0], pair[1], 1 + next_random() % 50])
    check = 0
    for p in range(2000):
        edges[(check + p * 37) % 200][2] = 1 + (check + p) % 50
        for lst in find_critical_and_pseudo_critical_edges(n, edges):
            check = (check * 31 + len(lst) + 1) % 1000000007
            for e in lst:
                check = (check * 31 + e + 1) % 1000000007
    print(f"2000 passes over 200 edges: checksum {check}")


main()
