# LeetCode #2583: Kth Largest Sum in a Binary Tree -- Python mirror of the
# ★ arm (sums.kara): the tree walked level by level, the sums sorted from
# largest, and the k-th taken, or -1 when the tree has fewer than k levels.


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


# ---- test harness ---------------------------------------------------------

seed = 2583


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    high = next_random()
    return high * 32768 + next_random()


def parse(text):
    items = [None if s == "null" else int(s) for s in text[1:-1].split(",")]
    root = TreeNode(items[0])
    queue = [root]
    head = 0
    i = 1
    while i < len(items):
        node = queue[head]
        head += 1
        if items[i] is not None:
            node.left = TreeNode(items[i])
            queue.append(node.left)
        i += 1
        if i < len(items):
            if items[i] is not None:
                node.right = TreeNode(items[i])
                queue.append(node.right)
            i += 1
    return root


def random_tree(n, top):
    nodes = [TreeNode(wide() % top + 1) for _ in range(n)]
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
    return nodes[0]


def main():
    texts = ["[5,8,9,2,1,3,7,4,6]", "[1,2,null,3]", "[1]", "[1]", "[1,2,3,4,5,6,7]", "[1,null,2,null,3]", "[5,2,3]"]
    ks = [2, 1, 1, 2, 3, 2, 2]
    for text, k in zip(texts, ks):
        print(f"{text}, k = {k} -> {kth_largest_level_sum(parse(text), k)}")
    for count, most, top, most_k in [(2000, 60, 100, 8), (20, 2000, 1000000, 30)]:
        total = check = 0
        for _ in range(count):
            n = next_random() % most + 1
            tree = random_tree(n, top)
            k = next_random() % most_k + 1
            s = kth_largest_level_sum(tree, k)
            total += s
            check = (check * 31 + s + 1) % 1000000007
        print(f"{count} trees of up to {most} nodes: total {total}, checksum {check}")
    chain = [TreeNode(i + 1) for i in range(1000)]
    for i in range(1, 1000):
        chain[i - 1].left = chain[i]
    check = 0
    for k in range(1, 1002, 50):
        check = (check * 31 + kth_largest_level_sum(chain[0], k) + 1) % 1000000007
    print(f"chain of 1000, every 50th k: checksum {check}")


if __name__ == "__main__":
    main()
