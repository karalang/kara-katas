# LeetCode #2673: Make Costs of Paths Equal in a Binary Tree -- the ★ arm
# in Python, benched: from the last parent up to the root, the two
# children's heaviest paths are evened and the heavier added to the
# parent, the same workload as costs.kara.


def min_increments(n, cost):
    below = cost[:]
    raised = 0
    for i in range(n // 2 - 1, -1, -1):
        left = below[2 * i + 1]
        right = below[2 * i + 2]
        raised += abs(left - right)
        below[i] += max(left, right)
    return raised


seed = 2673


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def main():
    # a tree of 17 levels, 131071 nodes, with costs from 1 to 10000, built
    # once; then 600 passes, each changing 1000 costs and asking, every
    # answer and the pass folded into the checksum
    n = (1 << 17) - 1
    cost = [1 + place(10000) for _ in range(n)]
    check = 0
    for p in range(600):
        for _ in range(1000):
            k = place(n)
            cost[k] = 1 + place(10000)
        answer = min_increments(n, cost)
        check = (check * 1009 + answer + p) % 1000000007
    print(f"600 passes over {n} nodes: checksum {check}")


main()
