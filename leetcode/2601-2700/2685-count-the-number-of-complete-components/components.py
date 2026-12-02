# LeetCode #2685: Count the Number of Complete Components -- mirror of
# the ★ arm, components.kara. Union-find joins the ends of every edge;
# a component of k vertices is complete when it holds k (k - 1) / 2 edges.


def find(parent, v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


def count_complete_components(n, edges):
    parent = list(range(n))
    for a, b in edges:
        ra, rb = find(parent, a), find(parent, b)
        if ra != rb:
            parent[ra] = rb
    vertices = [0] * n
    links = [0] * n
    for v in range(n):
        vertices[find(parent, v)] += 1
    for a, _ in edges:
        links[find(parent, a)] += 1
    return sum(1 for v in range(n) if vertices[v] > 0 and links[v] == vertices[v] * (vertices[v] - 1) // 2)


seed = 2685


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    fixed = [
        (6, [(0, 1), (0, 2), (1, 2), (3, 4)]),
        (6, [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5)]),
        (4, [(0, 1), (1, 2), (2, 3)]),
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        (5, [(1, 3)]),
        (6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (2, 3)]),
    ]
    for n, pairs in fixed:
        print(f"{n} {pairs} -> {count_complete_components(n, pairs)}")
    for count, most in [(2000, 8), (3, 60)]:
        total = check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            groups = next_random() % (n // 2 + 1) + 1
            group = [next_random() % groups for _ in range(n)]
            edges = []
            for a in range(n):
                for b in range(a + 1, n):
                    if group[a] == group[b]:
                        linked = next_random() % 10 < 8
                    else:
                        linked = next_random() % (4 * n) == 0
                    if linked:
                        edges.append((a, b) if next_random() % 2 == 0 else (b, a))
            a = count_complete_components(n, edges)
            total += a
            check = (check * 1009 + a + 1) % 1000000007
        print(f"{count} graphs of up to {most} vertices: total {total}, checksum {check}")


main()
