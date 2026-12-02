# LeetCode #2944: Minimum Number of Coins for Fruits -- bench mirror of
# coins.kara (★): from the back, each fruit's price plus the cheapest
# next purchase among `i + 1` to `2i + 1`.


def minimum_coins(prices):
    n = len(prices)
    cost = [0] * (n + 2)
    for i in range(n, 0, -1):
        nxt = cost[min(2 * i + 1, n + 1)]
        for j in range(i + 1, min(2 * i + 1, n + 1)):
            nxt = min(nxt, cost[j])
        cost[i] = prices[i - 1] + nxt
    return cost[1]


seed = 2944


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count = 1000
    rounds = 5
    cases = [[1 + next_random() % 100000 for _ in range(1000)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for prices in cases:
            check = (check * 31 + minimum_coins(prices) + rnd) % 1000000007
    print(f"{count} cases of 1000 fruits, {rounds} rounds: checksum {check}")


main()
