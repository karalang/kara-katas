# LeetCode #3372 -- the bench in Python, the ★ arm: a breadth-first walk from every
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


# ---- the bench ---------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # two random trees of 1000 nodes, the constraints' most, drawn once;
    # then 20 rounds, the r-th answering with k = 2 + r
    seed = [3372]
    n = 1000
    edges1 = [[next_random(seed) % i, i] for i in range(1, n)]
    edges2 = [[next_random(seed) % i, i] for i in range(1, n)]
    total = 0
    check = 0
    for r in range(20):
        for a in max_target_nodes(edges1, edges2, 2 + r):
            total += a
            check = (check * 31 + a) % 1000000007
    print(f"20 rounds over 1000 and 1000 nodes: sum {total}, checksum {check}")


main()
