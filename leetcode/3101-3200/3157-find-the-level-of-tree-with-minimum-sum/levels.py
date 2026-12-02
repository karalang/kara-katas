# LeetCode #3157 -- mirror of the ★ arm (a_levels.kara): level by level,
# each level's values summed while the next is gathered, a level taking
# the lead only with a strictly smaller sum.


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
            child = TreeNode(items[i])
            node.left = child
            queue.append(child)
        i += 1
        if i < len(items):
            if items[i] is not None:
                child = TreeNode(items[i])
                node.right = child
                queue.append(child)
            i += 1
    return root


def value(seed, top):
    a = next_random(seed)
    b = next_random(seed)
    return 1 + (a * 32768 + b) % top


def random_tree(seed, count, deep, top):
    root = TreeNode(value(seed, top))
    nodes = [root]
    for _ in range(1, count):
        c = TreeNode(value(seed, top))
        while True:
            if deep and next_random(seed) % 2 == 0:
                at = nodes[-1]
            else:
                a = next_random(seed)
                b = next_random(seed)
                at = nodes[(a * 32768 + b) % len(nodes)]
            if next_random(seed) % 2 == 0:
                if at.left is None:
                    at.left = c
                    break
            elif at.right is None:
                at.right = c
                break
        nodes.append(c)
    return root


def main():
    cases = [
        "[50,6,2,30,80,7]",
        "[36,17,10,null,null,24]",
        "[5,null,5,null,5]",
        "[7]",
        "[9,4,4,1,1,1,1]",
        "[4,2,2,1,1,1,1]",
        "[1,2,null,3,null,4]",
        "[1000000000,1,1]",
    ]
    answers = [minimum_level(parse(c)) for c in cases]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3157]
    levels = 0
    check = 0
    for t in range(2000):
        count = 1 + next_random(seed) % 300
        top = 3 if t % 2 == 0 else 1000000000
        level = minimum_level(random_tree(seed, count, t % 4 == 1, top))
        levels += level
        check = (check * 31 + level) % 1000000007
    print(f"2000 random trees: levels {levels}, checksum {check}")
    line = []
    for deep, top in [(False, 1000000000), (False, 10), (True, 1000000000)]:
        line.append(minimum_level(random_tree(seed, 100000, deep, top)))
    print("100000 nodes: levels [" + ", ".join(str(a) for a in line) + "]")


main()
