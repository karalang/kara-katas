#!/usr/bin/env python3
# LeetCode #1766 bench -- Python: the star arm (per-value
# ancestor stacks over a DFS, coprime value lists precomputed
# once from the gcd) on 10 rounds of a 100000-node binary
# heap-shaped tree, values 1..50 from the LCG. Children are
# implicit in the heap shape (2i+1, 2i+2).

import sys

sys.setrecursionlimit(1000000)


def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)


def main():
    coprimes = [[b for b in range(1, 51) if gcd(a, b) == 1] for a in range(51)]
    seed = 1766
    check = 0
    for _ in range(10):
        nums = []
        for _ in range(100000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            nums.append(1 + (seed // 65536) % 50)
        ans = [-1] * 100000
        stacks = [[] for _ in range(51)]

        def dfs(node, depth):
            v = nums[node]
            best_depth = -1
            best = -1
            for u in coprimes[v]:
                stack = stacks[u]
                if stack and stack[-1][0] > best_depth:
                    best_depth, best = stack[-1]
            ans[node] = best
            stacks[v].append((depth, node))
            child = 2 * node + 1
            if child < 100000:
                dfs(child, depth + 1)
                if child + 1 < 100000:
                    dfs(child + 1, depth + 1)
            stacks[v].pop()

        dfs(0, 0)
        check = (check * 131 + len(ans) + 2) % 1000000007
        for x in ans:
            check = (check * 131 + x + 2) % 1000000007
    print(f"10 rounds of 100000 nodes: checksum {check}")


if __name__ == "__main__":
    main()
