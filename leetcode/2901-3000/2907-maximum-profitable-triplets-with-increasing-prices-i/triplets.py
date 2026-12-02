# LeetCode #2907: Maximum Profitable Triplets With Increasing Prices I --
# the Python mirror of the ★ arm (triplets.kara): middle out, the best
# cheaper profit to the left and dearer profit to the right of each item.


def max_profit(prices, profits):
    n = len(prices)
    best = -1
    for j in range(1, n - 1):
        left = 0
        for i in range(j):
            if prices[i] < prices[j]:
                left = max(left, profits[i])
        right = 0
        for k in range(j + 1, n):
            if prices[k] > prices[j]:
                right = max(right, profits[k])
        if left > 0 and right > 0:
            best = max(best, left + profits[j] + right)
    return best


seed = 2907


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{max_profit([10, 2, 3, 4], [100, 2, 7, 10])} {max_profit([1, 2, 3, 4, 5], [1, 5, 3, 4, 6])} {max_profit([4, 3, 2, 1], [33, 20, 19, 87])}")
    none = total = check = 0
    for c in range(2005):
        n = 3 + next_random() % 198 if c < 2000 else 2000
        top = 1 + next_random() % 1000000
        prices = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        profits = [1 + (next_random() * 32768 + next_random()) % 1000000 for _ in range(n)]
        best = max_profit(prices, profits)
        if best < 0:
            none += 1
        else:
            total += best
        check = (check * 31 + best + 1) % 1000000007
    print(f"2005 random cases: {none} with no triplet, profits total {total}, checksum {check}")


main()
