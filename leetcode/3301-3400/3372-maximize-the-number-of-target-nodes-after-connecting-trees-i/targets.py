# LeetCode #3372 -- the ★ arm in Python: a breadth-first walk from every
# node of each tree counts the nodes within reach; a node of the first
# tree, joined by one new edge to the best node of the second, gains that
# node's count within k - 1, the same for every node of the first tree.


def adjacency(edges):
    n = len(edges) + 1
    near = [[] for _ in range(n)]
    for u, v in edges:
        near[u].append(v)
        near[v].append(u)
    return near


def within(near, start, reach):
    if reach < 0:
        return 0
    dist = [-1] * len(near)
    dist[start] = 0
    queue = [start]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        if dist[u] == reach:
            continue
        for v in near[u]:
            if dist[v] < 0:
                dist[v] = dist[u] + 1
                queue.append(v)
    return len(queue)


def max_target_nodes(edges1, edges2, k):
    first = adjacency(edges1)
    second = adjacency(edges2)
    best = max(within(second, v, k - 1) for v in range(len(second)))
    return [within(first, u, k) + best for u in range(len(first))]


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_tree(seed, n):
    return [[next_random(seed) % i, i] for i in range(1, n)]


def fold(answers):
    total = 0
    check = 0
    for a in answers:
        total += a
        check = (check * 31 + a) % 1000000007
    return total, check


def main():
    # LeetCode's two examples and three more: k of 0, two single edges,
    # and a path joined to a star with k of 2
    examples = [
        ([[0, 1], [0, 2], [2, 3], [2, 4]], [[0, 1], [0, 2], [0, 3], [2, 7], [1, 4], [4, 5], [4, 6]], 2),
        ([[0, 1], [0, 2], [0, 3], [0, 4]], [[0, 1], [1, 2], [2, 3]], 1),
        ([[0, 1], [1, 2]], [[0, 1]], 0),
        ([[0, 1]], [[0, 1]], 1),
        ([[0, 1], [1, 2], [2, 3], [3, 4]], [[0, 1], [0, 2], [0, 3]], 2),
    ]
    print([max_target_nodes(*e) for e in examples])
    # 1000 nodes in each tree, the constraints' most: random trees with k
    # of 3; paths with k of 1000; and stars with k of 1
    seed = [3372]
    n = 1000
    path = [[i - 1, i] for i in range(1, n)]
    star = [[0, i] for i in range(1, n)]
    big = [
        fold(max_target_nodes(random_tree(seed, n), random_tree(seed, n), 3)),
        fold(max_target_nodes(path, path, 1000)),
        fold(max_target_nodes(star, star, 1)),
    ]
    print(big)
    # 2000 random pairs of trees of 2 to 30 nodes, k from 0 to 6
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random(seed) % 29
        m = 2 + next_random(seed) % 29
        edges1 = random_tree(seed, n)
        edges2 = random_tree(seed, m)
        k = next_random(seed) % 7
        t, c = fold(max_target_nodes(edges1, edges2, k))
        total += t
        check = (check * 31 + c) % 1000000007
    print(f"2000 random pairs: sum {total}, checksum {check}")


main()
