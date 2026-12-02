# LeetCode #2583: Kth Largest Sum in a Binary Tree -- the ★ arm in
# Python, benched: the same level walk and the same workload as sums.kara.


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def kth_largest_level_sum(root, k):
    sums = []
    level = [] if root is None else [root]
    while level:
        total = 0
        nxt = []
        for node in level:
            total += node.val
            if node.left is not None:
                nxt.append(node.left)
            if node.right is not None:
                nxt.append(node.right)
        sums.append(total)
        level = nxt
    if len(sums) < k:
        return -1
    sums.sort(reverse=True)
    return sums[k - 1]


seed = 2583


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = next_random()
    return hi * 32768 + next_random()


def random_nodes(n):
    nodes = [TreeNode(wide() % 1000000 + 1) for _ in range(n)]
    for k in range(1, n):
        at = nodes[wide() % k]
        while True:
            if next_random() % 2 == 0:
                if at.left is not None:
                    at = at.left
                else:
                    at.left = nodes[k]
                    break
            else:
                if at.right is not None:
                    at = at.right
                else:
                    at.right = nodes[k]
                    break
    return nodes


def main():
    trees = [random_nodes(100000) for _ in range(4)]
    count = len(trees)
    check = 0
    for p in range(40):
        for t in range(count):
            node = trees[t][wide() % 100000]
            node.val = wide() % 1000000 + 1
        start = check % count
        for i in range(count):
            k = next_random() % 20 + 1
            s = kth_largest_level_sum(trees[(start + i) % count][0], k)
            check = (check * 31 + s + 1 + p) % 1000000007
    print(f"40 passes over 4 trees of 100000 nodes: checksum {check}")


main()
