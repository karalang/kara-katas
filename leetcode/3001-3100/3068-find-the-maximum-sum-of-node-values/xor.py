# LeetCode #3068 -- the ★ arm's mirror: every positive gain (v ^ k) - v
# taken, and the gain smallest in size given up when that is an odd
# number of nodes.


def maximum_value_sum(nums, k, edges):
    total = 0
    taken = 0
    least = 2 ** 63 - 1
    for v in nums:
        gain = (v ^ k) - v
        total += v
        if gain > 0:
            total += gain
            taken += 1
        least = min(least, abs(gain))
    return total if taken % 2 == 0 else total - least


seed = 3068


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = nr()
    return hi * 32768 + nr()


def main():
    ex1 = maximum_value_sum([1, 2, 1], 3, [[0, 1], [0, 2]])
    ex2 = maximum_value_sum([2, 3], 7, [[0, 1]])
    ex3 = maximum_value_sum([7, 7, 7, 7, 7, 7], 3, [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5]])
    print(f"{ex1} {ex2} {ex3}")
    big = [wide() % 1000000001 for _ in range(20000)]
    path = [[v - 1, v] for v in range(1, 20000)]
    tree = [[nr() % v, v] for v in range(1, 20000)]
    print(f"{maximum_value_sum(big, 1000000000, path)} {maximum_value_sum(big, 1000000000, tree)}")
    total = 0
    check = 0
    for _ in range(5000):
        top = [8, 1001, 1000000001][nr() % 3]
        n = 1 + nr() % 60
        nums = [wide() % top for _ in range(n)]
        k = 1 + wide() % (top - 1)
        edges = [[nr() % v, v] for v in range(1, n)]
        best = maximum_value_sum(nums, k, edges)
        total += best
        check = (check * 31 + best % 1000000007) % 1000000007
    print(f"5000 random trees: sum {total}, checksum {check}")


main()
