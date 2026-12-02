# LeetCode #3157 -- the ★ arm in Python: level by level, each level's
# values summed while the next is gathered, a level taking the lead only
# with a strictly smaller sum. Four random trees of 10^5 nodes built
# once; each of 50 rounds hangs one more node on every tree and solves it.


class TreeNode:
    __slots__ = ("val", "left", "right")

    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def minimum_level(root):
    level = [root] if root is not None else []
    best = 0
    best_sum = 0
    depth = 0
    while level:
        depth += 1
        total = 0
        nxt = []
        for node in level:
            total += node.val
            if node.left is not None:
                nxt.append(node.left)
            if node.right is not None:
                nxt.append(node.right)
        if best == 0 or total < best_sum:
            best = depth
            best_sum = total
        level = nxt
    return best


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(seed, top):
    a = next_random(seed)
    b = next_random(seed)
    return (a * 32768 + b) % top


def grow(nodes, top, seed):
    c = TreeNode(1 + draw(seed, top))
    while True:
        at = nodes[draw(seed, len(nodes))]
        if next_random(seed) % 2 == 0:
            if at.left is None:
                at.left = c
                break
        elif at.right is None:
            at.right = c
            break
    nodes.append(c)


def main():
    seed = [3157]
    tops = [1000000000, 1000, 10, 2]
    trees = []
    for top in tops:
        nodes = [TreeNode(1 + draw(seed, top))]
        for _ in range(1, 100000):
            grow(nodes, top, seed)
        trees.append(nodes)
    total = 0
    check = 0
    for _ in range(50):
        for j in range(len(trees)):
            grow(trees[j], tops[j], seed)
            level = minimum_level(trees[j][0])
            total += level
            check = (check * 31 + level) % 1000000007
    print(f"50 rounds over 4 trees of 10^5 nodes: levels total {total}, checksum {check}")


main()
