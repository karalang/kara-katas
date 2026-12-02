# LeetCode #2944: Minimum Number of Coins for Fruits -- mirror of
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
    print(f"{minimum_coins([3, 1, 2])} {minimum_coins([1, 10, 1, 1])} {minimum_coins([26, 18, 6, 12, 49, 7, 45, 45])}")
    big = [1 + next_random() % 100000 for _ in range(1000)]
    flat = [1] * 1000
    print(f"{minimum_coins(big)} {minimum_coins(flat)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 200
        top = [10, 1000, 100000][next_random() % 3]
        prices = [1 + next_random() % top for _ in range(n)]
        coins = minimum_coins(prices)
        total += coins
        check = (check * 31 + coins) % 1000000007
    print(f"2000 random cases: coins total {total}, checksum {check}")


main()
