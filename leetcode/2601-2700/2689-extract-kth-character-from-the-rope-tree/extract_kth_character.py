#!/usr/bin/env python3
# LeetCode #2689: Extract Kth Character From the Rope Tree --
# Python mirror of the star arm: iterative descent on the
# stored lengths. A leaf (len == 0) answers from its own val;
# an internal node compares k with the left subtree's
# represented length (the child's len when internal, its val
# length when a leaf, 0 with no left child) and descends into
# exactly one child, subtracting the left length going right.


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


def fold(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def example_one():
    return internal(internal(leaf("g"), leaf("rta")),
                    leaf("abcpoe"))


def example_two():
    return internal(internal(leaf("abc"), leaf("efg")),
                    internal(leaf("hij"), leaf("klm")))


def main():
    shown = [
        get_kth_character(example_one(), 6),
        get_kth_character(example_two(), 3),
        get_kth_character(leaf("ropetree"), 8),
        get_kth_character(leaf("x"), 1),
        get_kth_character(internal(leaf("abc"), leaf("def")), 3),
        get_kth_character(internal(leaf("abc"), leaf("def")), 4),
        get_kth_character(internal(None, leaf("xy")), 2),
        get_kth_character(internal(leaf("pq"), None), 1),
    ]
    print(" ".join(shown))
    # the big case: 128 leaves of 20 characters each (leaf i is
    # the alphabet rotated by i), balanced, every k queried.
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    big_leaves = []
    for i in range(128):
        big_leaves.append(
            "".join(alphabet[(i + j) % 26] for j in range(20)))
    big = build_balanced(big_leaves, 0, 128)
    big_check = 0
    for k in range(1, 2561):
        big_check = fold(fold(big_check, k),
                         ord(get_kth_character(big, k)))
    print(f"big case: 128 leaves, 2560 characters, "
          f"checksum {big_check}")
    # 2000 random ropes: 1..12 leaves of 1..5 lowercase
    # letters, balanced, k uniform over the represented string.
    seed = 2689
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        leaves = []
        total = 0
        for _leaf in range(n):
            seed, r = next_random(seed)
            m = 1 + r % 5
            chars = []
            for _ch in range(m):
                seed, r = next_random(seed)
                chars.append(alphabet[r % 26])
            total += m
            leaves.append("".join(chars))
        seed, r = next_random(seed)
        k = 1 + r % total
        root = build_balanced(leaves, 0, n)
        check = fold(fold(fold(fold(check, n), total), k),
                     ord(get_kth_character(root, k)))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
