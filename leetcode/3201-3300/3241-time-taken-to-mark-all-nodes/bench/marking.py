# LeetCode #3241 -- a node is marked 1 after an odd neighbour reaches
# it, 2 after an even one, so the time to mark everything from a start
# is its longest path out, each node on it weighing 1 if odd and 2 if
# even, the start itself free. Rerooting: a sweep up the tree keeps
# each node's two best paths down through different children, and a
# sweep down hands every child the best path that leaves through its
# parent. O(n)


def weight(v):
    return 1 if v % 2 == 1 else 2


def time_taken(edges):
    n = len(edges) + 1
    next_to = [[] for _ in range(n)]
    for a, b in edges:
        next_to[a].append(b)
        next_to[b].append(a)
    parent = [-1] * n
    order = [0]
    head = 0
    while head < len(order):
        u = order[head]
        head += 1
        for v in next_to[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)
    best = [0] * n
    second = [0] * n
    through = [-1] * n
    for k in range(n - 1, 0, -1):
        v = order[k]
        p = parent[v]
        path = weight(v) + best[v]
        if path > best[p]:
            second[p] = best[p]
            best[p] = path
            through[p] = v
        elif path > second[p]:
            second[p] = path
    up = [0] * n
    for k in range(1, n):
        v = order[k]
        p = parent[v]
        sideways = second[p] if through[p] == v else best[p]
        up[v] = weight(p) + max(up[p], sideways)
    return [max(best[v], up[v]) for v in range(n)]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_tree(n, reach, seed):
    return [[v, v - 1 - next_random(seed) % min(v, reach)] for v in range(1, n)]


def fold(times):
    check = 0
    for t in times:
        check = (check * 31 + t) % 1000000007
    return (max(times), check)


def main():
    # 16 random trees of 100000 nodes, the constraints' most, each node
    # joined to one of the 1 to 1000 nodes before it; all drawn before
    # any is answered
    seed = [3241]
    trees = []
    for _ in range(16):
        reach = 1 + next_random(seed) % 1000
        trees.append(random_tree(100000, reach, seed))
    total = 0
    check = 0
    for edges in trees:
        largest, folded = fold(time_taken(edges))
        total += largest
        check = (check * 31 + folded) % 1000000007
    print(f"16 trees of 100000 nodes: largest-time sum {total}, checksum {check}")


main()
