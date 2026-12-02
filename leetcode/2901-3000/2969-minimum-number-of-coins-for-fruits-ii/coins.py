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
    print(f"{minimum_coins([3, 1, 2])} {minimum_coins([1, 10, 1, 1])} {minimum_coins([26, 18, 6, 12, 49, 7, 45, 45])}")
    big = [1 + (next_random() * 32768 + next_random()) % 100000 for _ in range(100000)]
    falling = [100000 - i for i in range(100000)]
    print(f"{minimum_coins(big)} {minimum_coins(falling)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 60
        top = [10, 1000, 100000][next_random() % 3]
        prices = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        found = minimum_coins(prices)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"20000 random cases: {total} coins, checksum {check}")


main()
