# LeetCode #1383: Maximum Performance of a Team -- Python mirror of the ★
# arm: the engineers taken from the most efficient down, the fastest k so
# far kept in a heap that gives up its slowest when a k + 1-th joins.

import heapq

seed = 1383


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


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


def team(n, top_speed, top_efficiency):
    speed = [1 + next_random() % top_speed for _ in range(n)]
    efficiency = []
    for _ in range(n):
        a = next_random()
        b = next_random()
        efficiency.append(1 + (a * 32768 + b) % top_efficiency)
    return speed, efficiency


def main():
    speed = [2, 10, 3, 1, 5, 8]
    efficiency = [5, 4, 3, 9, 7, 2]
    shown = [max_performance(6, speed, efficiency, k) for k in range(2, 5)]
    shown.append(max_performance(1, [7], [9], 1))
    shown.append(max_performance(3, [4, 5, 6], [3, 3, 3], 3))
    shown.append(max_performance(3, [100, 1, 1], [1, 50, 50], 3))
    print(" ".join(map(str, shown)))
    speed, efficiency = team(100000, 100000, 100000000)
    big = [max_performance(100000, speed, efficiency, k) for k in (1, 1000, 100000)]
    print("10^5 engineers: " + " ".join(map(str, big)))
    check = 0
    for c in range(2000):
        n = 1 + next_random() % 60
        k = 1 + next_random() % n
        if c % 2 == 0:
            speed, efficiency = team(n, 100000, 100000000)
        else:
            speed, efficiency = team(n, 10, 10)
        check = (check * 131 + max_performance(n, speed, efficiency, k)) % 1000000007
    print(f"2000 random teams: checksum {check}")


main()
