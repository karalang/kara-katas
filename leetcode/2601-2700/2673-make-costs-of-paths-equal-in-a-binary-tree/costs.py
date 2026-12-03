# LeetCode #2673: Make Costs of Paths Equal in a Binary Tree -- the mirror
# of costs.kara. From the last parent up to the root, the two children's
# heaviest paths below are made equal by raising the lighter one, and the
# heavier one is added to the parent.


def min_increments(n, cost):
    below = list(cost)
    raised = 0
    for i in range(n // 2 - 1, -1, -1):
        left, right = below[2 * i + 1], below[2 * i + 2]
        raised += abs(left - right)
        below[i] += max(left, right)
    return raised


seed = 2673


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        (7, [1, 5, 2, 2, 3, 3, 1]),
        (3, [5, 3, 3]),
        (3, [1, 2, 9]),
        (15, [1] * 15),
        (7, [4, 1, 1, 1, 1, 9, 1]),
        (15, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]),
    ]
    for n, cost in fixed:
        print(f"{n} {show(cost)} -> {min_increments(n, cost)}")
    for count, deepest, most in [(2000, 5, 10), (3, 14, 10000)]:
        total = check = 0
        for _ in range(count):
            depth = deepest if count == 3 else next_random() % (deepest - 1) + 2
            n = (1 << depth) - 1
            cost = [next_random() % most + 1 for _ in range(n)]
            a = min_increments(n, cost)
            total += a
            check = (check * 1009 + a + 1) % 1000000007
        print(f"{count} trees of up to {(1 << deepest) - 1} nodes: total {total}, checksum {check}")


main()
