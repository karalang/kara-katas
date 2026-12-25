#!/usr/bin/env python3
# LeetCode #3544 bench -- Python: the
# star arm (memoized DFS over (node,
# since, parity)) on 12 random
# recursive trees generated in the
# loop from the LCG (seed 3544). Each
# case has n = 20000: for i >= 1 one
# draw for the parent in 0..i, then n
# values in -50000..=50000; the arm is
# asked k = 50, so its table is n * 51
# * 2 states. Generation is inside the
# timed region. The checksum folds in
# every answer as check = (check * 131
# + got + 1) % 1000000007.
#
# The Python mirror evaluates the same
# recurrence bottom-up with each
# node's since row as a list (only the
# since values its depth can be
# asked), so a child's contribution is
# one shifted list added elementwise
# instead of recursive calls per
# state.


def subtree_inversion_sum(edges, nums, k):
    n = len(nums)
    children = [[] for _ in range(n)]
    parent = [-1] * n
    depth = [0] * n
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    order = [0]
    for node in order:
        for nb in adj[node]:
            if nb != parent[node]:
                parent[nb] = node
                depth[nb] = depth[node] + 1
                children[node].append(nb)
                order.append(nb)
    # dp[node] = [row_parity0, row_parity1].
    # A node at depth d is only ever asked
    # since in 0..=min(d, k - 1) plus since
    # == k, so its row keeps those slots in
    # order, the k slot last; shallow nodes
    # (most of a random recursive tree) get
    # short rows.
    dp = [None] * n
    for node in reversed(order):
        d = depth[node]
        width = k + 1 if d >= k - 1 else d + 2
        rows = []
        for parity in (0, 1):
            own = -nums[node] if parity else nums[node]
            total = [own] * width
            flipped = -own
            for child in children[node]:
                crow = dp[child][parity]
                if d >= k - 1:
                    shifted = crow[1:] + [crow[-1]]
                else:
                    shifted = crow[1:-1] + [crow[-1]]
                total = [a + b for a, b
                         in zip(total, shifted)]
                flipped += dp[child][1 - parity][1]
            if flipped > total[-1]:
                total[-1] = flipped
            rows.append(total)
        dp[node] = rows
    return dp[0][0][-1]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    n = 20000
    seed = 3544
    check = 0
    for _case in range(12):
        edges = []
        for i in range(1, n):
            seed, draw = next_random(seed)
            edges.append([draw % i, i])
        nums = []
        for _i in range(n):
            seed, draw = next_random(seed)
            nums.append(draw % 100001 - 50000)
        got = subtree_inversion_sum(edges, nums, 50)
        check = (check * 131 + got + 1) % 1000000007
    print(f"12 cases: checksum {check}")


if __name__ == "__main__":
    main()
