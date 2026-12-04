# LeetCode #3331 -- the ★ arm in Python: one walk from the root keeps, for
# each letter, the stack of ancestors that carry it; a node's new parent
# is the top of its letter's stack, or its old parent; a second walk over
# the new tree adds up the sizes.
import sys

sys.setrecursionlimit(300000)


def reparent(x, children, letters, parent, stacks, new_parent):
    letter = letters[x] - 97
    if x > 0:
        stack = stacks[letter]
        new_parent[x] = parent[x] if not stack else stack[-1]
    stacks[letter].append(x)
    for y in children[x]:
        reparent(y, children, letters, parent, stacks, new_parent)
    stacks[letter].pop()


def size_of(x, children, sizes):
    total = 1
    for y in children[x]:
        total += size_of(y, children, sizes)
    sizes[x] = total
    return total


def find_subtree_sizes(parent, s):
    n = len(parent)
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)
    stacks = [[] for _ in range(26)]
    new_parent = [-1] * n
    reparent(0, children, s.encode(), parent, stacks, new_parent)
    changed = [[] for _ in range(n)]
    for i in range(1, n):
        changed[new_parent[i]].append(i)
    sizes = [0] * n
    size_of(0, changed, sizes)
    return sizes


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_letters(seed, n, top):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return "".join(letters[next_random(seed) % top] for _ in range(n))


def fold(sizes):
    check = 0
    for z in sizes:
        check = (check * 31 + z) % 1000000007
    return f"sum {sum(sizes)}, checksum {check}"


def fmt(xs):
    return "[" + ", ".join(str(x) for x in xs) + "]"


def main():
    examples = [
        ([-1, 0, 0, 1, 1, 1], "abaabc"),
        ([-1, 0, 4, 0, 1], "abbba"),
        ([-1], "q"),
        ([-1, 0, 1, 2], "aaaa"),
    ]
    for parent, s in examples:
        print(fmt(find_subtree_sizes(parent, s)))
    seed = [3331]
    n = 100000
    path = [i - 1 for i in range(n)]
    turns = "abcdefghijklmnopqrstuvwxyz" * 3846 + "abcd"
    tree = [-1 if i == 0 else next_random(seed) % i for i in range(n)]
    cases = [(path, turns), (path, "b" + "a" * (n - 1)), (tree, random_letters(seed, n, 3))]
    for parent, s in cases:
        print(fold(find_subtree_sizes(parent, s)))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 60
        top = 1 + next_random(seed) % 4
        parent = [-1 if i == 0 else next_random(seed) % i for i in range(n)]
        s = random_letters(seed, n, top)
        for z in find_subtree_sizes(parent, s):
            total += z
            check = (check * 31 + z) % 1000000007
    print(f"2000 random trees: sum {total}, checksum {check}")


import threading
threading.stack_size(512 * 1024 * 1024)
th = threading.Thread(target=main)
th.start()
th.join()
