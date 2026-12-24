# LeetCode #2689 bench -- Python: the star arm (iterative
# descent on the stored lengths) on one balanced rope of
# 8192 leaves of 8 lowercase letters each from the LCG at
# seed 2689 (65536 characters), built once, then 500000
# random k queries from the same LCG stream; each query
# folds k and the answer's character code into the checksum.
# Generation and tree building are inside the timed region.


class RopeTreeNode:
    __slots__ = ("len", "val", "left", "right")

    def __init__(self, length, val, left=None, right=None):
        self.len = length
        self.val = val
        self.left = left
        self.right = right


def leaf(s):
    return RopeTreeNode(0, s)


def subtree_len(node):
    return node.len if node.len > 0 else len(node.val)


def internal(left, right):
    total = 0
    if left is not None:
        total += subtree_len(left)
    if right is not None:
        total += subtree_len(right)
    return RopeTreeNode(total, "", left, right)


def build_balanced(leaves, lo, hi):
    if hi - lo == 1:
        return leaf(leaves[lo])
    mid = (lo + hi) // 2
    return internal(build_balanced(leaves, lo, mid),
                    build_balanced(leaves, mid, hi))


def get_kth_character(root, k):
    node = root
    while True:
        if node.len == 0:
            return node.val[k - 1]
        left_len = subtree_len(node.left) if node.left else 0
        if k <= left_len:
            node = node.left
        else:
            k -= left_len
            node = node.right


seed = 2689


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fold(check, got):
    return (check * 131 + got) % 1000000007


def main():
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    leaves = []
    for _ in range(8192):
        leaves.append("".join(
            alphabet[next_random() % 26] for _ in range(8)))
    root = build_balanced(leaves, 0, 8192)
    check = 0
    for _ in range(500000):
        k = 1 + next_random() % 65536
        check = fold(fold(check, k),
                     ord(get_kth_character(root, k)))
    print(f"8192 leaves, 500000 queries: checksum {check}")


main()
