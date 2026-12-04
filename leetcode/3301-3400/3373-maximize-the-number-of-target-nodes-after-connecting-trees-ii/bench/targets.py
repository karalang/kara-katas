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


# ---- the bench ---------------------------------------------------------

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


def main():
    # two random trees of 10^5 nodes, the constraints' most, drawn once;
    # then 12 rounds, the r-th hanging one node of each tree from a new
    # parent and answering again
    seed = [3373]
    n = 100000
    edges1 = random_tree(seed, n)
    edges2 = random_tree(seed, n)
    total = 0
    check = 0
    for r in range(12):
        i = 1 + r * 7919 % (n - 1)
        edges1[i - 1][0] = next_random(seed) % i
        edges2[i - 1][0] = next_random(seed) % i
        for a in max_target_nodes(edges1, edges2):
            total += a
            check = (check * 31 + a) % 1000000007
    print(f"12 rounds over 100000 and 100000 nodes: sum {total}, checksum {check}")


main()
