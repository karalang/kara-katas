# LeetCode #1483: Kth Ancestor of a Tree Node -- Python mirror of the
# star arm: binary lifting. up[j][i] is the 2^j-th ancestor of i (or
# -1), built level by level; a query walks the bits of k.


class TreeAncestor:
    def __init__(self, n, parent):
        self.log = 1
        while (1 << self.log) <= n:
            self.log += 1
        self.up = [parent]
        for _ in range(1, self.log):
            prev = self.up[-1]
            self.up.append([prev[prev[i]] if prev[i] != -1 else -1
                            for i in range(n)])

    def get_kth_ancestor(self, node, k):
        cur, bit = node, 0
        while k > 0 and cur != -1:
            if k & 1:
                cur = self.up[bit][cur] if bit < self.log else -1
            k >>= 1
            bit += 1
        return cur


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def skewed_parent(n):
    parent = [-1]
    for i in range(1, n):
        parent.append(max(0, i - 1 - next_random() % 3))
    return parent


def main():
    global seed
    ex = TreeAncestor(7, [-1, 0, 0, 1, 1, 2, 2])
    shown = [
        ex.get_kth_ancestor(3, 1),
        ex.get_kth_ancestor(5, 2),
        ex.get_kth_ancestor(6, 3),
        ex.get_kth_ancestor(6, 2),
        ex.get_kth_ancestor(0, 1),
        ex.get_kth_ancestor(4, 2),
    ]
    print(" ".join(str(v) for v in shown))

    seed = 42
    anc = TreeAncestor(100000, skewed_parent(100000))
    check = 0
    for _ in range(100000):
        node = next_random() % 100000
        k = next_random() % 100000
        check = (check * 131 + anc.get_kth_ancestor(node, k) + 1) % 1000000007
    print(f"100000 nodes, 100000 queries: checksum {check}")

    seed = 1483
    check = 0
    total = 0
    for _ in range(500):
        n = 1 + next_random() % 30
        parent = [-1] + [next_random() % i for i in range(1, n)]
        anc = TreeAncestor(n, parent)
        for _ in range(20):
            node = next_random() % n
            k = next_random() % 35
            got = anc.get_kth_ancestor(node, k)
            total += got
            check = (check * 131 + got + 1) % 1000000007
    print(f"500 random trees, 10000 queries: total {total}, checksum {check}")


main()
