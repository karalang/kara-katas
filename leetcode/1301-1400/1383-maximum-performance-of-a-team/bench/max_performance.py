# LeetCode #1383 bench -- Python: the ★ arm: the engineers taken from the
# most efficient down; the fastest k so far kept in a min-heap that gives
# up its slowest when a k + 1-th joins.

import heapq


def max_performance(n, speed, efficiency, k):
    order = sorted(range(n), key=lambda i: -efficiency[i])
    fastest = []
    total = 0
    best = 0
    for i in order:
        heapq.heappush(fastest, speed[i])
        total += speed[i]
        if len(fastest) > k:
            total -= heapq.heappop(fastest)
        best = max(best, total * efficiency[i])
    return best % 1000000007


seed = 1383


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    a = next_random()
    return a * 32768 + next_random()


def main():
    global seed
    n = 100000
    speed = []
    efficiency = []
    for _ in range(n):
        speed.append(1 + next_random() % 100000)
        efficiency.append(1 + wide_random() % 100000000)
    check = 0
    for _ in range(40):
        seed = (seed + check) % 2147483648
        who = wide_random() % n
        speed[who] = 1 + next_random() % 100000
        efficiency[who] = 1 + wide_random() % 100000000
        k = 1 + wide_random() % n
        check = (check * 131 + max_performance(n, speed, efficiency, k)) % 1000000007
    print(f"40 rounds over 10^5 engineers: checksum {check}")


main()
