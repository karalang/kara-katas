#!/usr/bin/env python3
# LeetCode #2378: Choose Edges to Maximize Score in a Tree --
# Python mirror of the star arm: a recursive tree DP returning
# (blocked, free) per node. Blocked (already matched to the
# parent) takes no child edge, so the children are free; free
# adds the best positive gain w + blocked[child] - free[child]
# for taking one child edge. The answer is the root's free score.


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


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 9
    edges = [[-1, -1]]
    for i in range(1, n):
        seed, r = next_random(seed)
        parent = r % i
        seed, r = next_random(seed)
        weight = r % 21 - 10
        edges.append([parent, weight])
    return seed, edges


def main():
    shown = [
        max_score([[-1, -1], [0, 5], [0, 10], [2, 6], [2, 4]]),
        max_score([[-1, -1], [0, 5], [0, -6], [0, 7]]),
        max_score([[-1, -1]]),
        max_score([[-1, -1], [0, -5]]),
        max_score([[-1, -1], [0, 5]]),
        max_score([[-1, -1], [0, 5], [1, 6], [2, 4]]),
        max_score([[-1, -1], [0, 5], [0, 10], [0, 6]]),
        max_score([[-1, -1], [0, 9], [1, 10], [2, 9]]),
        max_score([[-1, -1], [0, 8], [0, 8], [1, 7], [2, 7]]),
        max_score([[-1, -1], [0, -1], [0, -2], [1, -3]]),
        max_score([[-1, -1], [0, 0], [1, 0]]),
        max_score([[-1, -1], [0, 3], [1, 3], [2, 3], [3, 3], [4, 3]]),
        max_score([[-1, -1], [0, 10], [0, 1], [1, 9], [2, 9]]),
        max_score([[-1, -1], [3, 4], [0, 1], [2, 9]]),
        max_score([]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every tree on 1..5 nodes whose parents come
    # before their children, every weight assignment from
    # {-2, 1, 5} -- 2128 combos
    check = 0
    total = 0
    weights = [-2, 1, 5]
    for n in range(1, 6):
        parent_combos = 1
        for i in range(1, n):
            parent_combos *= i
        for parent_code in range(parent_combos):
            for weight_code in range(3 ** (n - 1)):
                edges = [[-1, -1]]
                parent_rest = parent_code
                weight_rest = weight_code
                for i in range(1, n):
                    parent = parent_rest % i
                    parent_rest //= i
                    weight = weights[weight_rest % 3]
                    weight_rest //= 3
                    edges.append([parent, weight])
                got = max_score(edges)
                total += got
                check = (check * 131 + got) % 1000000007
    print(f"big sweep: 2128 combos, {total} score in all, checksum {check}")
    seed = 2378
    check = 0
    total = 0
    for _ in range(2000):
        seed, edges = random_case(seed)
        got = max_score(edges)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} score in all, checksum {check}")


if __name__ == "__main__":
    main()
