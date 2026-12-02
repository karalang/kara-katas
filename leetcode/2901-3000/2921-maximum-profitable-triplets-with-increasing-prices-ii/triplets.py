# LeetCode #2921: Maximum Profitable Triplets With Increasing Prices II
# -- the Python mirror of the ★ arm (triplets.kara): two prefix-maximum
# Fenwick trees indexed by price, one from each end.

TOP = 5000


def raise_(tree, at, value):
    i = at
    while i < len(tree):
        tree[i] = max(tree[i], value)
        i += i & -i


def best_upto(tree, at):
    i = at
    best = 0
    while i > 0:
        best = max(best, tree[i])
        i -= i & -i
    return best


def max_profit(prices, profits):
    n = len(prices)
    left = [0] * n
    below = [0] * (TOP + 1)
    for i in range(n):
        left[i] = best_upto(below, prices[i] - 1)
        raise_(below, prices[i], profits[i])
    above = [0] * (TOP + 1)
    best = -1
    for i in range(n - 1, -1, -1):
        right = best_upto(above, TOP - prices[i])
        if left[i] > 0 and right > 0:
            best = max(best, left[i] + profits[i] + right)
        raise_(above, TOP + 1 - prices[i], profits[i])
    return best


def main():
    seed = 2921

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    print(f"{max_profit([10, 2, 3, 4], [100, 2, 7, 10])} {max_profit([1, 2, 3, 4, 5], [1, 5, 3, 4, 6])} {max_profit([4, 3, 2, 1], [33, 20, 19, 87])}")
    bounds = [5, 100, 5000]
    none = 0
    total = 0
    check = 0
    for c in range(2003):
        n = 3 + next_random() % 298 if c < 2000 else 50000
        top = bounds[next_random() % 3]
        prices = [1 + next_random() % top for _ in range(n)]
        profits = []
        for _ in range(n):
            hi = next_random()
            profits.append(1 + (hi * 32768 + next_random()) % 1000000)
        best = max_profit(prices, profits)
        if best < 0:
            none += 1
        else:
            total += best
        check = (check * 31 + best + 1) % 1000000007
    print(f"2003 random cases: {none} with no triplet, profits total {total}, checksum {check}")


main()
