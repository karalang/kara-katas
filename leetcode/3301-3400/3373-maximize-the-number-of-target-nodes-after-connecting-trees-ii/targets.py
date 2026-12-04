# LeetCode #3373 -- the Python mirror of the ★ arm: each tree split in two
# by the parity of a node's depth, coloured by a breadth-first walk from
# node 0; a node of the first tree has its own colour's count there plus
# the larger of the second tree's two counts.
from collections import deque


def adjacency(edges):
    near = [[] for _ in range(len(edges) + 1)]
    for u, v in edges:
        near[u].append(v)
        near[v].append(u)
    return near


def colours(edges):
    near = adjacency(edges)
    colour = [-1] * len(near)
    counts = [0, 0]
    colour[0] = 0
    queue = deque([0])
    while queue:
        u = queue.popleft()
        counts[colour[u]] += 1
        for v in near[u]:
            if colour[v] < 0:
                colour[v] = 1 - colour[u]
                queue.append(v)
    return colour, counts


def max_target_nodes(edges1, edges2):
    colour, counts = colours(edges1)
    _, other = colours(edges2)
    best = max(other[0], other[1])
    return [counts[c] + best for c in colour]


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_tree(seed, n):
    # two draws a parent, since a draw is less than 32768
    out = []
    for i in range(1, n):
        a = next_random(seed)
        b = next_random(seed)
        out.append([(a * 32768 + b) % i, i])
    return out


def fold(answers):
    total = 0
    check = 0
    for a in answers:
        total += a
        check = (check * 31 + a) % 1000000007
    return (total, check)


def edges(pairs):
    return [[u, v] for u, v in pairs]


def show(v):
    if isinstance(v, tuple):
        return "(" + ", ".join(show(x) for x in v) + ")"
    if isinstance(v, list):
        return "[" + ", ".join(show(x) for x in v) + "]"
    return str(v)


def main():
    examples = [
        (edges([(0, 1), (0, 2), (2, 3), (2, 4)]), edges([(0, 1), (0, 2), (0, 3), (2, 7), (1, 4), (4, 5), (4, 6)])),
        (edges([(0, 1), (0, 2), (0, 3), (0, 4)]), edges([(0, 1), (1, 2), (2, 3)])),
        (edges([(0, 1)]), edges([(1, 0)])),
        (edges([(0, 1), (1, 2), (2, 3), (3, 4)]), edges([(0, 1), (0, 2), (0, 3)])),
        (edges([(3, 0), (0, 1), (2, 0)]), edges([(4, 3), (3, 2), (2, 1), (1, 0)])),
    ]
    print(show([max_target_nodes(a, b) for a, b in examples]))
    seed = [3373]
    n = 100000
    path = [[i - 1, i] for i in range(1, n)]
    star = [[0, i] for i in range(1, n)]
    back = [[i, i - 1] for i in range(n - 1, 0, -1)]
    first = random_tree(seed, n)
    second = random_tree(seed, n)
    big = [
        fold(max_target_nodes(first, second)),
        fold(max_target_nodes(path, star)),
        fold(max_target_nodes(back, first)),
    ]
    print(show(big))
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random(seed) % 29
        m = 2 + next_random(seed) % 29
        e1 = random_tree(seed, n)
        e2 = random_tree(seed, m)
        t, c = fold(max_target_nodes(e1, e2))
        total += t
        check = (check * 31 + c) % 1000000007
    print(f"2000 random pairs: sum {total}, checksum {check}")


main()
