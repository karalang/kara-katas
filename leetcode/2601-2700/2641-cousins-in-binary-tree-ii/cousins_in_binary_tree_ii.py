# LeetCode #2641: Cousins in Binary Tree II -- the mirror of
# cousins_in_binary_tree_ii.kara. Breadth-first by level: from the
# parents of one level, add up every child to get the next level's
# total, then each child becomes that total minus its family's sum
# (itself plus its sibling) -- its level minus its family is exactly
# its cousins. The root and its children become 0.
#
# Input adaptation: as in the Kara arm, the tree is a level-order
# list in heap indexing, -1 marks an absent node, and the output
# keeps every -1 in place.

from collections import deque


def replace_value_in_tree(level):
    out = list(level)
    if not level or level[0] == -1:
        return out
    out[0] = 0
    queue = deque([0])
    while queue:
        parents = [queue.popleft() for _ in range(len(queue))]
        next_total = 0
        for p in parents:
            for child in (2 * p + 1, 2 * p + 2):
                if child < len(level) and level[child] != -1:
                    next_total += level[child]
        for p in parents:
            family = 0
            for child in (2 * p + 1, 2 * p + 2):
                if child < len(level) and level[child] != -1:
                    family += level[child]
            for child in (2 * p + 1, 2 * p + 2):
                if child < len(level) and level[child] != -1:
                    out[child] = next_total - family
                    queue.append(child)
    return out


seed = 2641


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fold(check, got):
    return (check * 131 + got) % 1000000007


def random_case(max_slots):
    slots = 1 + next_random() % max_slots
    a = [-1] * slots
    for i in range(slots):
        if i > 0 and a[(i - 1) // 2] == -1:
            continue
        r = next_random()
        if i > 0 and r % 4 == 0:
            a[i] = -1
        else:
            a[i] = next_random() % 9 + 1
    return a


def big_case(n):
    return [next_random() % 9 + 1 for _ in range(n)]


def score(out, check):
    total = 0
    for v in out:
        check = fold(check, v + 1)
        if v > 0:
            total += v
    return total, check


def show(a):
    return "[" + ", ".join(str(x) for x in a) + "]"


def main():
    fixed = [
        [5, 4, 9, 1, 10, -1, 7],
        [3, 1, 2],
        [1],
        [-1],
        [1, 2, -1, 3],
        [1, 2, 3, 4, -1, -1, 5],
        [2, 3, 4, 5, 6, 7, 8],
        [1, -1, 2, -1, -1, 3, 4],
    ]
    for level in fixed:
        print(f"{show(level)} -> {show(replace_value_in_tree(level))}")
    check = fold(0, 4095)
    total, check = score(replace_value_in_tree(big_case(4095)), check)
    print(f"big tree: 4095 slots: total {total}, checksum {check}")
    check = 0
    rtotal = 0
    for _ in range(2000):
        level = random_case(31)
        check = fold(check, len(level))
        got, check = score(replace_value_in_tree(level), check)
        rtotal += got
    print(f"2000 random cases: total {rtotal}, checksum {check}")


main()
