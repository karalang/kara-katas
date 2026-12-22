#!/usr/bin/env python3
# LeetCode #1490 bench -- Python: the star arm (nested [val,
# children] tree, recursive deep clone, level-order serialize) on
# 20 rounds of a 100000-node arity-3 heap-shaped tree, values from
# the LCG.


def build_node(i, val):
    return [val[i], [build_node(3 * i + k, val)
                     for k in (1, 2, 3) if 3 * i + k < len(val)]]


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


def main():
    seed = 1490
    check = 0
    for _ in range(20):
        val = []
        for _ in range(100000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            val.append((seed // 65536) % 1000)
        tokens = serialize_node(clone_node(build_node(0, val)))
        check = (check * 131 + len(tokens) + 2) % 1000000007
        for x in tokens:
            check = (check * 131 + x + 2) % 1000000007
    print(f"20 rounds of 100000 nodes: checksum {check}")


if __name__ == "__main__":
    main()
