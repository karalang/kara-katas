# LeetCode #1971: Find if Path Exists in Graph -- the ★ arm in Python


def find(parent, x):
    root = x
    while parent[root] != root:
        root = parent[root]
    y = x
    while parent[y] != root:
        nxt = parent[y]
        parent[y] = root
        y = nxt
    return root


def valid_path(n, edges, source, destination):
    parent = list(range(n))
    for e in edges:
        a = find(parent, e[0])
        b = find(parent, e[1])
        parent[a] = b
    return find(parent, source) == find(parent, destination)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_edges(n, m):
    seen = set()
    edges = []
    while len(edges) < m:
        a = (next_random() * 32768 + next_random()) % n
        b = (next_random() * 32768 + next_random()) % n
        k = min(a, b) * n + max(a, b)
        if a != b and k not in seen:
            seen.add(k)
            edges.append([a, b])
    return edges


def b(x):
    return "true" if x else "false"


def main():
    global seed
    one = valid_path(3, [[0, 1], [1, 2], [2, 0]], 0, 2)
    two = valid_path(6, [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5)
    print(f"{b(one)} {b(two)}")
    edges = [
        valid_path(1, [], 0, 0),
        valid_path(4, [], 2, 2),
        valid_path(2, [], 0, 1),
        valid_path(2, [[1, 0]], 0, 1),
        valid_path(6, [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 3]], 2, 3),
    ]
    print(" ".join(b(e) for e in edges))
    seed = 1971
    n = 200000
    path = [[i, i + 1] for i in range(n - 1)]
    for i in range(len(path) - 1, 0, -1):
        j = next_random() % (i + 1)
        path[i], path[j] = path[j], path[i]
    whole = valid_path(n, path, 0, n - 1)
    cut = [e for e in path if e[0] != n // 2]
    broken = valid_path(n, cut, 0, n - 1)
    random = random_edges(n, 200000)
    found = 0
    for q in range(4):
        if valid_path(n, random, q * 7, n - 1 - q * 11):
            found += 1
    print(f"the most: {b(whole)} {b(broken)} {found} of 4")
    check = 0
    yes = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        most = min(n * (n - 1) // 2, n)
        m = next_random() % (most + 1)
        es = random_edges(n, m)
        s = next_random() % n
        d = next_random() % n
        ok = valid_path(n, es, s, d)
        if ok:
            yes += 1
        check = (check * 31 + (1 if ok else 2)) % 1000000007
    print(f"3000 random cases: {yes} with a path, checksum {check}")


main()
