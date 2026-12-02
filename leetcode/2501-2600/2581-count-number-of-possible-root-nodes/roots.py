# LeetCode #2581: Count Number of Possible Root Nodes -- the ★ arm's
# rerooting over a walk from node 0, mirrored; prints what roots.kara
# prints.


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


def show(pairs):
    return "[" + ", ".join(f"({a}, {b})" for a, b in pairs) + "]"


def main():
    fixed = [
        ([(0, 1), (1, 2), (1, 3), (4, 2)], [(1, 3), (0, 1), (1, 0), (2, 4)], 3),
        ([(0, 1), (1, 2), (2, 3), (3, 4)], [(1, 0), (3, 4), (2, 1), (3, 2)], 1),
        ([(0, 1)], [(0, 1)], 0),
        ([(0, 1)], [(0, 1), (1, 0)], 2),
        ([(0, 1), (0, 2), (0, 3)], [(0, 1), (0, 2), (0, 3)], 3),
    ]
    for edges, guesses, k in fixed:
        print(f"{show(edges)}, {show(guesses)}, k = {k} -> {root_count(edges, guesses, k)}")
    for count, most in [(2000, 10), (20, 500)]:
        total = check = 0
        for _ in range(count):
            n = next_random() % (most - 1) + 2
            edges, guesses = [], []
            for v in range(1, n):
                u = next_random() % v
                edges.append((u, v) if next_random() % 2 == 0 else (v, u))
                pick = next_random() % 4
                if pick in (1, 3):
                    guesses.append((u, v))
                if pick in (2, 3):
                    guesses.append((v, u))
            k = next_random() % (len(guesses) + 1)
            roots = root_count(edges, guesses, k)
            total += roots
            check = (check * 31 + roots) % 1000000007
        print(f"{count} trees of up to {most} nodes: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
