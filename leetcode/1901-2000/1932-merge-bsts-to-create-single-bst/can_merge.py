# LeetCode #1932: Merge BSTs to Create Single BST -- the ★ arm in Python: the merged tree grown from the one root
# that is no tree's leaf, every leaf that is a root taking that tree's
# children, every value inside the bounds its ancestors set.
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


def merged(specs):
    return level_order(can_merge([small_tree(s) for s in specs]))


def level_order(root):
    out = []
    queue = deque([root])
    while queue:
        item = queue.popleft()
        if item is not None:
            out.append(str(item.val))
            queue.append(item.left)
            queue.append(item.right)
        else:
            out.append("null")
    while out and out[-1] == "null":
        out.pop()
    return "[" + ",".join(out) + "]"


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
            elif l != -1:
                pieces.append([values[i], l])
            else:
                pieces.append([values[i]])
    for i in range(len(pieces) - 1, 0, -1):
        j = next_random() % (i + 1)
        pieces[i], pieces[j] = pieces[j], pieces[i]
    spoil = next_random() % 6
    k = len(pieces)
    if spoil == 1:
        p = next_random() % k
        if len(pieces[p]) > 1:
            at = 1 + next_random() % (len(pieces[p]) - 1)
            root = pieces[p][0]
            if at == 1 and pieces[p][1] != -1 and root > 1:
                pieces[p][1] = 1 + next_random() % (root - 1)
            elif at == 2 and root < top:
                pieces[p][2] = root + 1 + next_random() % (top - root)
    elif spoil == 2 and k > 1:
        pieces.pop(next_random() % k)
    elif spoil == 3:
        v = 1 + next_random() % top
        if not any(p[0] == v for p in pieces):
            pieces.append([v])
    return pieces


def digest(s):
    h = len(s)
    for b in s.encode():
        h = (h * 131 + b) % 1000000007
    return h


def main():
    print(merged([[2, 1], [3, 2, 5], [5, 4]]), merged([[5, 3, 8], [3, 2, 6]]), merged([[5, 4], [3]]))
    edges = [
        [[7]],
        [[2, 1, 3]],
        [[1, -1, 3], [3, 2]],
        [[1, -1, 2], [2, 1]],
        [[5, 3, 8], [3, 2, 4], [8, 6, 9]],
    ]
    print(" ".join(merged(e) for e in edges))
    size = 32767
    label = [0] * size
    nxt = 1
    stack = [(0, False)]
    while stack:
        i, seen = stack.pop()
        if i >= size:
            continue
        if seen:
            label[i] = nxt
            nxt += 1
        else:
            stack.append((2 * i + 2, False))
            stack.append((i, True))
            stack.append((2 * i + 1, False))
    heap = []
    for i in range(size):
        if 2 * i + 1 < size:
            heap.append([label[i], label[2 * i + 1], label[2 * i + 2]])
    for i in range(len(heap) - 1, 0, -1):
        j = next_random() % (i + 1)
        heap[i], heap[j] = heap[j], heap[i]
    heap_answer = merged(heap)
    wide = random_pieces(45000, 50000)
    wide_answer = merged(wide)
    print(f"the most: {len(heap)} trees to {digest(heap_answer)}, {len(wide)} trees to {digest(wide_answer)}")
    none = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        answer = merged(random_pieces(n, 12))
        if answer == "[]":
            none += 1
        check = (check * 31 + digest(answer)) % 1000000007
    print(f"3000 random cases: {none} with no merge, checksum {check}")


main()
