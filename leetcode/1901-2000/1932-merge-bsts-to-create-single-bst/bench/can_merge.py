# bench: LeetCode #1932 Merge BSTs to Create Single BST, the ★ arm in
# Python. The same workload as can_merge.kara.
import sys
from collections import deque

sys.setrecursionlimit(10000)


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def can_merge(trees):
    by_root = {}
    leaves = set()
    for t in trees:
        by_root[t.val] = t
        if t.left is not None:
            leaves.add(t.left.val)
        if t.right is not None:
            leaves.add(t.right.val)
    top = None
    for t in trees:
        if t.val not in leaves:
            if top is not None:
                return None
            top = t
    if top is None:
        return None
    del by_root[top.val]
    if grow(top, -(1 << 63), (1 << 63) - 1, by_root) and not by_root:
        return top
    return None


def grow(node, lo, hi, by_root):
    v = node.val
    if v <= lo or v >= hi:
        return False
    if node.left is None and node.right is None:
        t = by_root.pop(node.val, None)
        if t is not None:
            node.left = t.left
            node.right = t.right
    if node.left is not None and not grow(node.left, lo, v, by_root):
        return False
    if node.right is not None:
        return grow(node.right, v, hi, by_root)
    return True


def small_tree(spec):
    root = TreeNode(spec[0])
    if len(spec) > 1 and spec[1] != -1:
        root.left = TreeNode(spec[1])
    if len(spec) > 2 and spec[2] != -1:
        root.right = TreeNode(spec[2])
    return root


seed = 1932


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_pieces(n, top):
    values = []
    taken = [False] * (top + 1)
    while len(values) < n:
        a = next_random()
        b = next_random()
        v = 1 + (a * 32768 + b) % top
        if not taken[v]:
            taken[v] = True
            values.append(v)
    left = [-1] * n
    right = [-1] * n
    for i in range(1, n):
        at = 0
        while True:
            if values[i] < values[at]:
                if left[at] == -1:
                    left[at] = i
                    break
                at = left[at]
            else:
                if right[at] == -1:
                    right[at] = i
                    break
                at = right[at]
    pieces = []
    for i in range(n):
        if i == 0 or left[i] != -1 or right[i] != -1:
            l = -1 if left[i] == -1 else values[left[i]]
            r = -1 if right[i] == -1 else values[right[i]]
            if r != -1:
                pieces.append([values[i], l, r])
            else:
                pieces.append([values[i], l])
    for i in range(len(pieces) - 1, 0, -1):
        j = next_random() % (i + 1)
        pieces[i], pieces[j] = pieces[j], pieces[i]
    if next_random() % 6 == 1:
        p = next_random() % len(pieces)
        a = next_random()
        b = next_random()
        pieces[p][1] = 1 + (a * 32768 + b) % (pieces[p][0] - 1)
    return pieces


def fold_tree(root):
    h = 0
    queue = deque()
    if root is not None:
        queue.append(root)
    while queue:
        n = queue.popleft()
        h = (h * 31 + n.val) % 1000000007
        if n.left is not None:
            queue.append(n.left)
        if n.right is not None:
            queue.append(n.right)
    return h


def main():
    sets = [random_pieces(20000, 50000) for _ in range(10)]
    check = 0
    for _ in range(100):
        trees = [small_tree(p) for p in sets[check % 10]]
        check = (check * 31 + fold_tree(can_merge(trees)) + 1) % 1000000007
    print(f"100 calls: checksum {check}")


main()
