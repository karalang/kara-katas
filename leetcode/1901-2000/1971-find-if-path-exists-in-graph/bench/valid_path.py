# LeetCode #1971 bench: five graphs of 2 * 10^5 nodes and 2 * 10^5
# random edges drawn once; then 60 calls of the ★ arm, each on the graph,
# source and destination the checksum so far picks.


def find(parent, x):
    # the root of `x`'s set, every node on the way pointed at it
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
    # every edge joins its ends' sets in a union-find; a path exists when
    # the source and the destination end in one set
    parent = list(range(n))
    for e in edges:
        a = find(parent, e[0])
        b = find(parent, e[1])
        parent[a] = b
    return find(parent, source) == find(parent, destination)


seed = 1971


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


n = 200000
graphs = []
for _ in range(5):
    edges = []
    while len(edges) < 200000:
        a = (next_random() * 32768 + next_random()) % n
        b = (next_random() * 32768 + next_random()) % n
        if a != b:
            edges.append([a, b])
    graphs.append(edges)
check = 0
for _ in range(60):
    s = check % n
    d = (check // 7) % n
    ok = valid_path(n, graphs[check % 5], s, d)
    check = (check * 31 + (7 if ok else 3)) % 1000000007
print(f"60 calls: checksum {check}")
