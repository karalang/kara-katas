# LeetCode #2685: Count the Number of Complete Components -- benchmark.
# The ★ arm's union-find: each root counts its component's vertices and
# edges. The same workload as components.kara, components.rs,
# components.c and go-seq/main.go.


def find(parent, v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


def count_complete_components(n, edges):
    parent = list(range(n))
    for e in edges:
        a = find(parent, e[0])
        b = find(parent, e[1])
        if a != b:
            parent[a] = b
    vertices = [0] * n
    links = [0] * n
    for v in range(n):
        vertices[find(parent, v)] += 1
    for e in edges:
        links[find(parent, e[0])] += 1
    complete = 0
    for v in range(n):
        if vertices[v] > 0 and links[v] == vertices[v] * (vertices[v] - 1) // 2:
            complete += 1
    return complete


seed = 2685


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    n = 100000
    pairs = []
    start = 0
    while start < n:
        size = min(next_random() % 5 + 1, n - start)
        for a in range(start, start + size):
            for b in range(a + 1, start + size):
                pairs.append((a, b))
        start += size
    present = [next_random() % 10 < 9 for _ in pairs]
    check = 0
    for p in range(60):
        for _ in range(2000):
            k = next_random() % len(pairs)
            present[k] = not present[k]
        edges = [[a, b] for k, (a, b) in enumerate(pairs) if present[k]]
        check = (check * 1009 + count_complete_components(n, edges) + p) % 1000000007
    print(f"60 passes over {n} vertices in {len(pairs)} possible edges: checksum {check}")


main()
