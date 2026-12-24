# LeetCode #2641 bench -- Python: the star arm (breadth-first
# level sums with sibling/family sums) on 100 rounds of
# 32767-slot complete trees with values 1..9 from the LCG at
# seed 2641, each round's length and every output slot (shifted
# by one) folded into the checksum. Generation is inside the
# timed region.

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


def main():
    check = 0
    for _ in range(100):
        level = [next_random() % 9 + 1 for _ in range(32767)]
        out = replace_value_in_tree(level)
        check = (check * 131 + len(out)) % 1000000007
        for v in out:
            check = (check * 131 + v + 1) % 1000000007
    print(f"100 rounds of 32767 complete-tree: checksum {check}")


main()
