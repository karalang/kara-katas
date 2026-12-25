#!/usr/bin/env python3
# LeetCode #3593: Minimum Increments to
# Equalize Leaf Paths -- Python mirror of
# the star arm (min_increase.kara), with
# byte-identical output. The answer is the
# sum over all nodes of (children - children
# attaining the largest downward path sum),
# computed iteratively: root the tree with
# an explicit order list, then walk it
# backwards. See the Kara file for why one
# increased node per short child is both
# necessary and sufficient.


def min_increase(n, edges, cost):
    if n <= 1:
        return 0
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    parent = [-1] * n
    order = [0]
    idx = 0
    while idx < len(order):
        u = order[idx]
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)
        idx += 1
    down = [0] * n
    ans = 0
    for u in reversed(order):
        best = 0
        for v in adj[u]:
            if parent[v] == u and down[v] > best:
                best = down[v]
        for v in adj[u]:
            if parent[v] == u and down[v] < best:
                ans += 1
        down[u] = cost[u] + best
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 2 + rng.next() % 7
    edges = []
    cost = [1 + rng.next() % 5]
    for i in range(1, n):
        edges.append([rng.next() % i, i])
        cost.append(1 + rng.next() % 5)
    return edges, cost


def big_case(code):
    edges = []
    cost = []
    rest = code
    for _ in range(6):
        cost.append(1 + rest % 2)
        rest //= 2
    for i in range(1, 6):
        edges.append([rest % i, i])
        rest //= i
    return edges, cost


def main():
    all_edges = [
        [[0, 1], [0, 2]],
        [[0, 1], [1, 2]],
        [[0, 4], [0, 1], [1, 2], [1, 3]],
        [[0, 1]],
        [[0, 1]],
        [[0, 1], [0, 2], [0, 3]],
        [[0, 1], [0, 2], [0, 3]],
        [[0, 1], [0, 2], [0, 3]],
        [[0, 1], [1, 2], [2, 3], [3, 4]],
        [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]],
        [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]],
        [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]],
        [[0, 1], [1, 2], [0, 3]],
        [[0, 1], [1, 2], [0, 3]],
        [[0, 1], [0, 2], [1, 3], [1, 4], [3, 5], [3, 6], [2, 7]],
        [[0, 1], [0, 2], [0, 3]],
        [],
        [[0, 1], [0, 2], [0, 3], [0, 4], [1, 5], [2, 6], [3, 7], [4, 8]],
        [[0, 1], [1, 2], [1, 3], [0, 4], [4, 5], [4, 6], [4, 7]],
        [[0, 1], [0, 2], [2, 3]],
    ]
    all_costs = [
        [2, 1, 3],
        [5, 1, 4],
        [3, 4, 1, 1, 7],
        [5, 5],
        [1, 100],
        [1, 2, 2, 2],
        [1, 2, 3, 4],
        [1, 4, 4, 1],
        [3, 1, 4, 1, 5],
        [1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 5, 1, 1, 1],
        [1, 1, 1, 2, 1, 1, 1],
        [1, 2, 3, 6],
        [1, 2, 4, 6],
        [1, 1, 1, 1, 1, 1, 1, 4],
        [1, 1000000000, 999999999, 1],
        [7],
        [1, 1, 1, 1, 1, 3, 3, 1, 2],
        [2, 3, 1, 4, 1, 5, 5, 5],
        [1, 5, 2, 3],
    ]
    print(" ".join(
        str(min_increase(len(c), e, c))
        for e, c in zip(all_edges, all_costs)))
    big = 0
    for code in range(7680):
        edges, cost = big_case(code)
        ans = min_increase(len(cost), edges, cost)
        big = (big * 131 + ans + 1) % 1000000007
    print(f"big case: 7680 cases, checksum {big}")
    rng = Lcg(3593)
    check = 0
    for _ in range(1000):
        edges, cost = random_case(rng)
        ans = min_increase(len(cost), edges, cost)
        check = (check * 131 + ans + 1) % 1000000007
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
