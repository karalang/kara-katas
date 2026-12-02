# LeetCode #1962 bench: ten lists of 10^5 random piles of 1 to 10^4
# stones built once, then 50 calls of the ★ arm, each on the list the
# checksum so far picks with 10^5 operations.

import heapq


def min_stone_sum(piles, k):
    # the largest pile halved each time, the piles negated in a heapq
    # min-heap so that the largest comes first
    heap = [-p for p in piles]
    heapq.heapify(heap)
    for _ in range(k):
        top = -heapq.heappop(heap)
        heapq.heappush(heap, -(top - top // 2))
    return -sum(heap)


seed = 1962


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


lists = []
for _ in range(10):
    lists.append([1 + next_random() % 10000 for _ in range(100000)])
check = 0
for _ in range(50):
    check = (check * 31 + min_stone_sum(lists[check % 10], 100000)) % 1000000007
print(f"50 calls: checksum {check}")
