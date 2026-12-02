# LeetCode #2969: Minimum Number of Coins for Fruits II -- Python mirror
# of coins.kara (★): best[i] from the right as fruit i's price plus the
# cheapest next purchase in i + 1 ..= 2i + 2, the window's minimum kept
# in a deque.
from collections import deque


def minimum_coins(prices):
    n = len(prices)
    best = [0] * (n + 1)
    window = deque([n])
    for i in range(n - 1, -1, -1):
        reach = min(2 * i + 2, n)
        while window and window[-1] > reach:
            window.pop()
        best[i] = prices[i] + best[window[-1] if window else n]
        while window and best[window[0]] >= best[i]:
            window.popleft()
        window.appendleft(i)
    return best[0]


seed = 2969


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 200, 5
    cases = [[1 + (next_random() * 32768 + next_random()) % 100000 for _ in range(10000)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for prices in cases:
            check = (check * 31 + minimum_coins(prices) + rnd) % 1000000007
    print(f"{count} lists of 10000 prices, {rounds} rounds: checksum {check}")


main()
