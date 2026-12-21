# LeetCode #1483 bench -- Python: the star arm, binary lifting.
# up[j][i] is the 2^j-th ancestor of i (or -1), built level by level;
# a query walks the bits of k.
class TreeAncestor:
    def __init__(self, n, parent):
        self.log = 1
        while (1 << self.log) <= n: self.log += 1
        self.up = [parent]
        for _ in range(1, self.log):
            prev = self.up[-1]
            self.up.append([prev[prev[i]] if prev[i] != -1 else -1 for i in range(n)])
    def get_kth_ancestor(self, node, k):
        cur, bit = node, 0
        while k > 0 and cur != -1:
            if k & 1: cur = self.up[bit][cur] if bit < self.log else -1
            k >>= 1; bit += 1
        return cur

seed = 1483
def nxt():
    global seed
    seed = (seed*1103515245+12345) % 2147483648
    return seed//65536
parent = [-1] + [max(0, i-1-nxt() % 3) for i in range(1, 200000)]
anc = TreeAncestor(200000, parent)
check = 0
for _ in range(1000000):
    node = nxt() % 200000; k = nxt() % 200000
    check = (check*131 + anc.get_kth_ancestor(node, k) + 1) % 1000000007
print(f"200000 nodes, 1000000 queries: checksum {check}")
