# LeetCode #1993: Operations on Tree -- bench, the ★ arm in Python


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


seed = 1993


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    trees = []
    calls = []
    for _ in range(10):
        parent = [-1 if i == 0 else i - 1 - next_random() % min(i, 3) for i in range(2000)]
        ops = []
        for _ in range(2000):
            k = next_random() % 5
            kind = 0 if k < 2 else (1 if k < 3 else 2)
            num = next_random() % 2000
            user = 1 + next_random() % 10
            ops.append((kind, num, user))
        trees.append(parent)
        calls.append(ops)
    check = 0
    for _ in range(2000):
        pick = check % 10
        tree = LockingTree(trees[pick])
        for kind, num, user in calls[pick]:
            if kind == 0:
                ok = tree.lock(num, user)
            elif kind == 1:
                ok = tree.unlock(num, user)
            else:
                ok = tree.upgrade(num, user)
            check = (check * 31 + (2 if ok else 1)) % 1000000007
    print(f"2000 runs: checksum {check}")


main()
