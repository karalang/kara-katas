#!/usr/bin/env python3
# LeetCode #1490: Clone N-ary Tree -- Python mirror of the star
# arm: build a nested [val, children] tree from the val/children
# index arrays, deep-clone it recursively, serialize the clone
# level-order with -1 as the null separator, trailing separators
# trimmed.


def build_node(i, val, children):
    return [val[i], [build_node(c, val, children) for c in children[i]]]


def clone_node(node):
    return [node[0], [clone_node(c) for c in node[1]]]


def serialize_node(root):
    out = [root[0], -1]
    level = [root]
    while level:
        nxt = []
        for node in level:
            for c in node[1]:
                out.append(c[0])
                nxt.append(c)
            out.append(-1)
        level = nxt
    while out and out[-1] == -1:
        out.pop()
    return out


def clone_tree(val, children):
    if not val:
        return []
    return serialize_node(clone_node(build_node(0, val, children)))


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def show(xs):
    return "[" + ",".join("null" if x < 0 else str(x) for x in xs) + "]"


def fold(xs, check):
    check = (check * 131 + len(xs) + 2) % 1000000007
    for x in xs:
        check = (check * 131 + x + 2) % 1000000007
    return check


def heap_children(n):
    return [[3 * i + k for k in (1, 2, 3) if 3 * i + k < n] for i in range(n)]


def main():
    shown = [
        show(clone_tree([1, 3, 2, 4, 5, 6], [[1, 2, 3], [4, 5], [], [], [], []])),
        show(clone_tree(
            [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],
            [[1, 2, 3, 4], [], [5, 6], [7], [8, 9], [], [10], [11], [12], [], [13], [], [], []],
        )),
        show(clone_tree([], [])),
        show(clone_tree([7], [[]])),
    ]
    print(" | ".join(shown))
    seed = 1490
    n = 100000
    val = []
    for _ in range(n):
        seed, r = next_random(seed)
        val.append(r % 1000)
    print(f"100000 nodes: checksum {fold(clone_tree(val, heap_children(n)), 0)}")
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        m = r % 31
        val = []
        for _ in range(m):
            seed, r = next_random(seed)
            val.append(r % 100)
        children = [[] for _ in range(m)]
        for i in range(1, m):
            seed, r = next_random(seed)
            children[r % i].append(i)
        check = fold(clone_tree(val, children), check)
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
