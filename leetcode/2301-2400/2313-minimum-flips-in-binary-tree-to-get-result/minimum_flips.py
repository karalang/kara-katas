#!/usr/bin/env python3
# LeetCode #2313: Minimum Flips in Binary Tree to Get Result --
# Python mirror of the star arm: build a Node tree from the
# level-order array (-1 = absent, children of slot i at
# 2i + 1 and 2i + 2; a NOT node has exactly one child, on
# either side) and walk it post-order returning (cost0, cost1),
# the fewest leaf flips making the subtree false, and true.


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
        # an absent child of a NOT node: unreachable in a valid
        # tree, priced out of every minimum below
        return (1000000, 1000000)
    if node.val == 0:
        return (0, 1)
    if node.val == 1:
        return (1, 0)
    if node.val == 5:
        c0, c1 = post(node.left if node.left is not None else node.right)
        return (c1, c0)
    l0, l1 = post(node.left)
    r0, r1 = post(node.right)
    if node.val == 2:
        return (l0 + r0, min(l1 + r0, l0 + r1, l1 + r1))
    if node.val == 3:
        return (min(l0 + r0, l0 + r1, l1 + r0), l1 + r1)
    return (min(l0 + r0, l1 + r1), min(l0 + r1, l1 + r0))


def minimum_flips(level, result):
    cost0, cost1 = post(build(level, 0))
    return cost1 if result else cost0


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fill(seed, a, i, depth, budget):
    if depth == 0 or budget == 1:
        seed, r = next_random(seed)
        a[i] = r % 2
        return seed
    seed, r = next_random(seed)
    k = r % 8
    if k == 0:
        seed, r = next_random(seed)
        a[i] = r % 2
    elif k == 1:
        a[i] = 5
        seed, r = next_random(seed)
        seed = fill(seed, a, 2 * i + 1 + r % 2, depth - 1, budget)
    else:
        a[i] = 2 + (k - 2) % 3
        seed, r = next_random(seed)
        left_budget = 1 + r % (budget - 1)
        seed = fill(seed, a, 2 * i + 1, depth - 1, left_budget)
        seed = fill(seed, a, 2 * i + 2, depth - 1, budget - left_budget)
    return seed


def random_case(seed):
    seed, r = next_random(seed)
    depth = 2 + r % 5
    seed, r = next_random(seed)
    budget = 2 + r % 11
    a = [-1] * (2 ** (depth + 1) - 1)
    seed = fill(seed, a, 0, depth, budget)
    seed, r = next_random(seed)
    return seed, a, r % 2 == 1


def main():
    shown = [
        minimum_flips([3, 5, 4, 2, -1, 1, 1, 1, 0], True),
        minimum_flips([0], False),
        minimum_flips([0], True),
        minimum_flips([5, -1, 1], False),
        minimum_flips([5, 5, -1, 0], False),
        minimum_flips([2, 0, 0], True),
        minimum_flips([3, 1, 0], True),
        minimum_flips([4, 1, 1], True),
        minimum_flips([4, 1, 0], False),
        minimum_flips([3, 2, 2, 0, 0, 0, 0], True),
        minimum_flips([2, 3, 3, 1, 0, 0, 1], True),
        minimum_flips([5, 4, -1, 1, 1], True),
    ]
    print(" ".join(str(v) for v in shown))
    check = 0
    total = 0
    for shift in range(6):
        for mask in range(256):
            a = [-1] * 15
            for i in range(7):
                a[i] = 2 + (i + shift) % 3
            for j in range(8):
                a[7 + j] = (mask >> j) & 1
            got = minimum_flips(a, shift % 2 == 1)
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 1536 combos, {total} flips, checksum {check}")
    seed = 2313
    check = 0
    total = 0
    for _ in range(2000):
        seed, level, result = random_case(seed)
        got = minimum_flips(level, result)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} flips, checksum {check}")


if __name__ == "__main__":
    main()
