# LeetCode #2581: Count Number of Possible Root Nodes -- the ★ arm in
# Python, benched: the same rerooting and the same workload as roots.kara.


def root_count(edges, guesses, k):
    n = len(edges) + 1
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    guessed = set(guesses)
    parent = [-1] * n
    order = [0]
    i = 0
    while i < len(order):
        u = order[i]
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)
        i += 1
    right = [0] * n
    for v in order[1:]:
        if (parent[v], v) in guessed:
            right[0] += 1
    roots = 0
    for u in order:
        if u != 0:
            p = parent[u]
            right[u] = right[p]
            if (p, u) in guessed:
                right[u] -= 1
            if (u, p) in guessed:
                right[u] += 1
        if right[u] >= k:
            roots += 1
    return roots


seed = 2581


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = next_random()
    return hi * 32768 + next_random()


def main():
    trees = []
    picks = []
    for _ in range(4):
        edges = []
        pick = []
        for v in range(1, 50000):
            edges.append((wide() % v, v))
            pick.append(next_random() % 4)
        trees.append(edges)
        picks.append(pick)
    count = len(trees)
    check = 0
    for p_ in range(10):
        for t in range(count):
            at = wide() % 49999
            picks[t][at] = next_random() % 4
        start = check % count
        for i in range(count):
            t = (start + i) % count
            guesses = []
            down = 0
            for e in range(len(trees[t])):
                a, b = trees[t][e]
                p = picks[t][e]
                if p == 1 or p == 3:
                    guesses.append((a, b))
                    down += 1
                if p == 2 or p == 3:
                    guesses.append((b, a))
            k = down + next_random() % 21 - 10
            check = (check * 31 + root_count(trees[t], guesses, k) + p_) % 1000000007
    print(f"10 passes over 4 trees of 50000 nodes: checksum {check}")


main()
