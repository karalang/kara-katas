# LeetCode #2907: Maximum Profitable Triplets With Increasing Prices I --
# the bench's Python mirror (see triplets.kara).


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


def main():
    seed = 2907

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 16, 2, 2000
    cases = []
    for _ in range(count):
        top = 1 + next_random() % 1000000
        prices = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        profits = [1 + (next_random() * 32768 + next_random()) % 1000000 for _ in range(n)]
        cases.append((prices, profits))
    total = 0
    check = 0
    for rnd in range(rounds):
        for prices, profits in cases:
            best = max_profit(prices, profits)
            total += best
            check = (check * 31 + best + 1 + rnd) % 1000000007
    print(f"{count} cases of {n}, {rounds} rounds: profits total {total}, checksum {check}")


main()
