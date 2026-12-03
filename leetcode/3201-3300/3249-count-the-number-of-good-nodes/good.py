# LeetCode #3249 -- breadth-first order from node 0, sizes added back to
# front, as in good.kara.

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
    examples = [
        [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]],
        [[0, 1], [1, 2], [2, 3], [3, 4], [0, 5], [1, 6], [2, 7], [3, 8]],
        [[0, 1], [1, 2], [1, 3], [1, 4], [0, 5], [5, 6], [6, 7], [7, 8], [0, 9], [9, 10], [9, 12], [10, 11]],
        [[0, 1], [1, 2], [1, 3], [0, 4], [4, 5], [5, 6]],
    ]
    for e in examples:
        print(count_good_nodes(e))
    random = random_tree(100000)
    path = [[i, i + 1] for i in range(99999)]
    star = [[0, i] for i in range(1, 100000)]
    legs = [[0, i] if i <= 316 else [i - 316, i] for i in range(1, 99857)]
    binary = [[(i - 1) // 2, i] for i in range(1, 65535)]
    print(f"{count_good_nodes(random)} {count_good_nodes(path)} {count_good_nodes(star)} {count_good_nodes(legs)} {count_good_nodes(binary)}")
    total = check = 0
    for _ in range(3000):
        n = 2 + next_random() % 39
        good = count_good_nodes(random_tree(n))
        total += good
        check = (check * 31 + good) % 1000000007
    print(f"3000 random trees: good sum {total}, checksum {check}")


main()
