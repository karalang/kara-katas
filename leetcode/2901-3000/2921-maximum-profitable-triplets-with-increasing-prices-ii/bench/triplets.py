# LeetCode #2921: Maximum Profitable Triplets With Increasing Prices II
# -- the bench's Python mirror (see triplets.kara).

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

    count, rounds, n = 10, 8, 50000
    cases = []
    for _ in range(count):
        prices = [1 + next_random() % 5000 for _ in range(n)]
        profits = []
        for _ in range(n):
            hi = next_random()
            profits.append(1 + (hi * 32768 + next_random()) % 1000000)
        cases.append((prices, profits))
    check = 0
    for rnd in range(rounds):
        for prices, profits in cases:
            check = (check * 31 + max_profit(prices, profits) + rnd) % 1000000007
    print(f"{count} cases of {n} items, {rounds} rounds: checksum {check}")


main()
