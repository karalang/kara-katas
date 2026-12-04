# LeetCode #3319 -- Python mirror of perfect.kara: after the children, a
# node heads a perfect subtree when both children do with the same
# height; each perfect subtree of height h has 2^h - 1 nodes, and the
# sizes are sorted falling and the k-th read off, or -1.
import sys

sys.setrecursionlimit(10000)


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def perfect_height(node, sizes):
    if node is None:
        return 0
    left = perfect_height(node.left, sizes)
    right = perfect_height(node.right, sizes)
    if left < 0 or left != right:
        return -1
    sizes.append((1 << (left + 1)) - 1)
    return left + 1


def kth_largest_perfect_subtree(root, k):
    sizes = []
    perfect_height(root, sizes)
    sizes.sort(reverse=True)
    return sizes[k - 1] if k <= len(sizes) else -1


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def parse(text):
    inner = text[1:-1]
    if not inner:
        return None
    items = [None if s == "null" else int(s) for s in inner.split(",")]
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


def random_tree(seed, count, percent):
    root = TreeNode(1 + next_random(seed) % 2000)
    queue = [root]
    head = 0
    while head < len(queue) and len(queue) < count:
        node = queue[head]
        head += 1
        if next_random(seed) % 100 < percent:
            node.left = TreeNode(1 + next_random(seed) % 2000)
            queue.append(node.left)
        if len(queue) < count and next_random(seed) % 100 < percent:
            node.right = TreeNode(1 + next_random(seed) % 2000)
            queue.append(node.right)
    return root


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    cases = [
        ("[5,3,6,5,2,5,7,1,8,null,null,6,8]", 2),
        ("[1,2,3,4,5,6,7]", 1),
        ("[1,2,3,null,4]", 3),
        ("[7]", 1),
        ("[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]", 5),
        ("[1,2,null,3,null,4]", 2),
    ]
    print(show([kth_largest_perfect_subtree(parse(t), k) for t, k in cases]))
    seed = [3319]
    lines = []
    for percent in [100, 90]:
        tree = random_tree(seed, 2000, percent)
        lines.append(show([kth_largest_perfect_subtree(tree, k) for k in [1, 2, 100, 1024]]))
    print("; ".join(lines))
    total = 0
    check = 0
    for _ in range(2000):
        count = 1 + next_random(seed) % 200
        percent = 70 + next_random(seed) % 30
        tree = random_tree(seed, count, percent)
        k = 1 + next_random(seed) % 40
        size = kth_largest_perfect_subtree(tree, k)
        total += size
        check = (check * 31 + size + 1) % 1000000007
    print(f"2000 random trees: sum {total}, checksum {check}")


main()
