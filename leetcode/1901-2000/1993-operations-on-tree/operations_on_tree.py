# LeetCode #1993: Operations on Tree -- the ★ arm in Python


class LockingTree:
    def __init__(self, parent):
        n = len(parent)
        self.parent = list(parent)
        self.children = [[] for _ in range(n)]
        for i in range(1, n):
            self.children[parent[i]].append(i)
        self.locked = [0] * n

    def lock(self, num, user):
        if self.locked[num] != 0:
            return False
        self.locked[num] = user
        return True

    def unlock(self, num, user):
        if self.locked[num] != user:
            return False
        self.locked[num] = 0
        return True

    def upgrade(self, num, user):
        if self.locked[num] != 0:
            return False
        p = self.parent[num]
        while p != -1:
            if self.locked[p] != 0:
                return False
            p = self.parent[p]
        found = False
        stack = [num]
        while stack:
            x = stack.pop()
            for c in self.children[x]:
                if self.locked[c] != 0:
                    self.locked[c] = 0
                    found = True
                stack.append(c)
        if not found:
            return False
        self.locked[num] = user
        return True


# ---- test harness ----------------------------------------------------------


def run(parent, ops):
    tree = LockingTree(parent)
    out = []
    for kind, num, user in ops:
        if kind == 0:
            ok = tree.lock(num, user)
        elif kind == 1:
            ok = tree.unlock(num, user)
        else:
            ok = tree.upgrade(num, user)
        out.append("t" if ok else "f")
    return "".join(out)


seed = 1993


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_tree(n):
    return [-1 if i == 0 else next_random() % i for i in range(n)]


def random_ops(n, count, users):
    ops = []
    for _ in range(count):
        k = next_random() % 5
        kind = 0 if k < 2 else (1 if k < 3 else 2)
        num = next_random() % n
        user = 1 + next_random() % users
        ops.append((kind, num, user))
    return ops


def fold(s):
    check = 0
    for ch in s:
        check = (check * 31 + (2 if ch == "t" else 1)) % 1000000007
    return check


def main():
    parent = [-1, 0, 0, 1, 1, 2, 2]
    print(run(parent, [(0, 2, 2), (1, 2, 3), (1, 2, 2), (0, 4, 5), (2, 0, 1), (0, 0, 1)]))
    edges = [
        run([-1], [(2, 0, 1), (0, 0, 1), (2, 0, 1), (1, 0, 1)]),
        run([-1, 0, 1], [(0, 0, 1), (0, 2, 2), (2, 1, 3)]),
        run([-1, 0, 1], [(2, 0, 1), (0, 0, 1), (1, 0, 1)]),
        run([-1, 0, 0], [(0, 1, 1), (0, 2, 2), (2, 0, 3), (1, 1, 1), (1, 2, 2), (1, 0, 3)]),
        run([-1, 0], [(0, 1, 1), (1, 1, 2), (1, 1, 1)]),
    ]
    print(" ".join(edges))
    path = [i - 1 for i in range(2000)]
    star = [-1 if i == 0 else 0 for i in range(2000)]
    rnd = random_tree(2000)
    most = []
    for tree in [path, star, rnd]:
        ops = random_ops(2000, 2000, 10)
        got = run(tree, ops)
        most.append(f"{got.count('t')}:{fold(got)}")
    print(f"the most: {' '.join(most)}")
    yes = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 10
        tree = random_tree(n)
        ops = random_ops(n, 1 + next_random() % 20, 3)
        got = run(tree, ops)
        yes += got.count("t")
        check = (check * 31 + fold(got)) % 1000000007
    print(f"3000 random cases: {yes} calls answered true, checksum {check}")


main()
