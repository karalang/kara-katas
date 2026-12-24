#!/usr/bin/env python3
# LeetCode #1973 bench -- Python: the star arm (build a Node
# tree from the level-order array, then a post-order walk
# returning (subtree sum, matching count)) on 100 rounds of
# 32767-slot complete trees, values in 0..5 from the LCG.


class Node:
    __slots__ = ("val", "left", "right")

    def __init__(self, val, left, right):
        self.val = val
        self.left = left
        self.right = right


def build(level, i):
    if i >= len(level) or level[i] == -1:
        return None
    return Node(level[i], build(level, 2 * i + 1), build(level, 2 * i + 2))


def post(node):
    if node is None:
        return (0, 0)
    ls, lc = post(node.left)
    rs, rc = post(node.right)
    hit = 1 if node.val == ls + rs else 0
    return (node.val + ls + rs, lc + rc + hit)


def count_nodes_descendant_sum(level):
    return post(build(level, 0))[1]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def bench_case(seed, n):
    a = [0] * n
    for i in range(n):
        seed, r = next_random(seed)
        a[i] = r % 6
    return seed, a


def main():
    seed = 1973
    check = 0
    for _ in range(100):
        seed, case = bench_case(seed, 32767)
        got = count_nodes_descendant_sum(case)
        check = (check * 131 + got) % 1000000007
    print(f"100 rounds of 32767 complete-tree: checksum {check}")


if __name__ == "__main__":
    main()
