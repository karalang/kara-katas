# LeetCode #1489: Find Critical and Pseudo-Critical Edges in Minimum
# Spanning Tree -- the Python mirror of the ★ arm: Kruskal's weight once,
# then once for each edge left out and once for each edge taken first.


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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def answer(n, edges):
    return [sorted(x) for x in find_critical_and_pseudo_critical_edges(n, edges)]


def graph(n, extra, top):
    edges = []
    joined = set()
    for v in range(1, n):
        u = next_random() % v
        joined.add((u, v))
        edges.append([u, v, 1 + next_random() % top])
    for _ in range(extra):
        a = next_random() % n
        b = next_random() % n
        pair = (a, b) if a < b else (b, a)
        if a != b and len(edges) < 200 and pair not in joined:
            joined.add(pair)
            edges.append([pair[0], pair[1], 1 + next_random() % top])
    return edges


def fold(check, ans):
    for lst in ans:
        check = (check * 31 + len(lst) + 1) % 1000000007
        for e in lst:
            check = (check * 31 + e + 1) % 1000000007
    return check


def show(ans):
    return "[" + ", ".join("[" + ", ".join(map(str, x)) + "]" for x in ans) + "]"


def main():
    global seed
    print(show(answer(5, [[0, 1, 1], [1, 2, 1], [2, 3, 2], [0, 3, 2], [0, 4, 3], [3, 4, 3], [1, 4, 6]])))
    print(show(answer(4, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 3, 1]])))
    print(show(answer(2, [[0, 1, 5]])))
    print(show(answer(4, [[0, 1, 3], [1, 2, 1], [1, 3, 2]])))
    print(show(answer(3, [[0, 1, 1], [1, 2, 1], [0, 2, 1]])))
    print(show(answer(3, [[0, 1, 1], [1, 2, 1], [0, 2, 9]])))
    print(show(answer(3, [[0, 1, 4], [1, 2, 4], [0, 2, 1]])))
    print(show(answer(4, [[0, 1, 1], [1, 3, 1], [0, 2, 1], [2, 3, 1], [0, 3, 3]])))
    seed = 1489
    for top in [1000, 3]:
        edges = graph(100, 400, top)
        ans = answer(100, edges)
        print(f"{len(edges)} edges to {top}: {len(ans[0])} critical, {len(ans[1])} pseudo-critical, checksum {fold(0, ans)}")
    check = 0
    counts = [0, 0]
    for _ in range(2000):
        n = 2 + next_random() % 7
        extra = next_random() % (2 * n)
        edges = graph(n, extra, 4)
        ans = answer(n, edges)
        counts[0] += len(ans[0])
        counts[1] += len(ans[1])
        check = fold(check, ans)
    print(f"2000 random graphs: {counts[0]} critical, {counts[1]} pseudo-critical, checksum {check}")


main()
