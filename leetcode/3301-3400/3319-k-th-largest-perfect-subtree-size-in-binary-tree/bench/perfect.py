# LeetCode #3319 -- the bench, in Python, the same as perfect.kara: after the children, a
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


def main():
    # 1500 trees of 2000 nodes, the constraints' most, each child present
    # with chance 90 to 99 in 100, each asked for k from 1 to 1024, all
    # drawn before any is answered
    seed = [3319]
    cases = []
    for _ in range(1500):
        percent = 90 + next_random(seed) % 10
        tree = random_tree(seed, 2000, percent)
        cases.append((tree, 1 + next_random(seed) % 1024))
    total = 0
    check = 0
    for tree, k in cases:
        size = kth_largest_perfect_subtree(tree, k)
        total += size
        check = (check * 31 + size + 1) % 1000000007
    print(f"{len(cases)} trees of 2000 nodes: sum {total}, checksum {check}")


main()
