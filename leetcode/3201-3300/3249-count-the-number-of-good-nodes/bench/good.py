# LeetCode #3249 benchmark -- breadth-first order from node 0, sizes
# added back to front, as in good.kara.

seed = 3249


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def count_good_nodes(edges):
    n = len(edges) + 1
    adjacent = [[] for _ in range(n)]
    for a, b in edges:
        adjacent[a].append(b)
        adjacent[b].append(a)
    parent = [-1] * n
    order = [0]
    head = 0
    while head < len(order):
        u = order[head]
        head += 1
        for v in adjacent[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)
    size = [1] * n
    first = [0] * n
    good = [True] * n
    for u in reversed(order):
        p = parent[u]
        if p >= 0:
            size[p] += size[u]
            if first[p] == 0:
                first[p] = size[u]
            elif first[p] != size[u]:
                good[p] = False
    return sum(1 for g in good if g)


def random_tree(n):
    edges = []
    for i in range(1, n):
        p = next_random() % i
        if next_random() % 2 == 0:
            edges.append([p, i])
        else:
            edges.append([i, p])
    for i in range(len(edges) - 1, 0, -1):
        j = next_random() % (i + 1)
        edges[i], edges[j] = edges[j], edges[i]
    return edges


def main():
    # 12 random trees of 100000 nodes, the constraints' most, each node
    # hung from a random earlier one, all drawn before any is counted
    trees = [random_tree(100000) for _ in range(12)]
    total = check = 0
    for edges in trees:
        good = count_good_nodes(edges)
        total += good
        check = (check * 31 + good) % 1000000007
    print(f"12 random trees of 100000 nodes: good sum {total}, checksum {check}")


main()
