#!/usr/bin/env python3
# LeetCode #1973: Count Nodes Equal to Sum of Descendants --
# Python mirror of the star arm: build a Node tree from the
# level-order array (-1 = absent, children of slot i at
# 2i + 1 and 2i + 2) and walk it post-order returning
# (subtree sum, matching count).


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


def random_case(seed, max_slots):
    seed, r = next_random(seed)
    slots = 1 + r % max_slots
    a = [-1] * slots
    for i in range(slots):
        if i > 0 and a[(i - 1) // 2] == -1:
            continue
        seed, r = next_random(seed)
        if i > 0 and r % 4 == 0:
            a[i] = -1
        else:
            seed, r = next_random(seed)
            a[i] = r % 6
    return seed, a


def big_case(seed, n):
    a = [0] * n
    for i in range(n):
        seed, r = next_random(seed)
        a[i] = r % 6
    return seed, a


def main():
    shown = [
        count_nodes_descendant_sum([10, 3, 4, 2, 1]),
        count_nodes_descendant_sum([2, 3, -1, 2, -1]),
        count_nodes_descendant_sum([0]),
        count_nodes_descendant_sum([5]),
        count_nodes_descendant_sum([0, 0, 0]),
        count_nodes_descendant_sum([2, 1, 1]),
        count_nodes_descendant_sum([3, 1, 2, 0, 0]),
        count_nodes_descendant_sum([-1]),
        count_nodes_descendant_sum([1, -1, 1, -1, -1, -1, 0]),
        count_nodes_descendant_sum([4, 2, 2, 1, 1, 1, 1]),
        count_nodes_descendant_sum([6, 3, 3, 1, 2, 1, 2]),
        count_nodes_descendant_sum([0, -1, -1]),
    ]
    print(" ".join(str(v) for v in shown))
    seed = 1973
    seed, big = big_case(seed, 65535)
    print(f"big tree: {len(big)} slots, {count_nodes_descendant_sum(big)} matching")
    check = 0
    total = 0
    for _ in range(2000):
        seed, case = random_case(seed, 31)
        got = count_nodes_descendant_sum(case)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} matching, checksum {check}")


if __name__ == "__main__":
    main()
