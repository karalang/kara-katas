#!/usr/bin/env python3
# LeetCode #2378 bench -- Python: the star arm (recursive
# blocked/free tree DP, best positive child-edge gain) on 2000
# random cases from the LCG: 1..100 nodes, each node hanging off
# an earlier one, weights -10..10.


def max_score(edges):
    n = len(edges)
    if n == 0:
        return 0
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[edges[i][0]].append((i, edges[i][1]))

    def dfs(node):
        blocked = 0
        gain = 0
        for child, w in children[node]:
            child_blocked, child_free = dfs(child)
            blocked += child_free
            gain = max(gain, w + child_blocked - child_free)
        return blocked, blocked + gain

    return dfs(0)[1]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2378
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 100
        edges = [[-1, -1]]
        for i in range(1, n):
            seed, r = next_random(seed)
            parent = r % i
            seed, r = next_random(seed)
            weight = r % 21 - 10
            edges.append([parent, weight])
        got = max_score(edges)
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
