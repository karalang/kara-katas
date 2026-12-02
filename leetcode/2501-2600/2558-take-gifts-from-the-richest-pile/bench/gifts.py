# LeetCode #2558 bench, Python: the ★ arm (a heap of the piles, the
# richest cut to its square root each second; heapq is smallest-first,
# so the piles go in negated) over 200 cases of 1000 piles, 5 passes.
import heapq
from math import isqrt


def pick_gifts(gifts, k):
    piles = [-g for g in gifts]
    heapq.heapify(piles)
    for _ in range(k):
        richest = -heapq.heappop(piles)
        heapq.heappush(piles, -isqrt(richest))
    return -sum(piles)


seed = 2558


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    a = next_random()
    return a * 32768 + next_random()


cases = [[wide_random() % 1000000000 + 1 for _ in range(1000)] for _ in range(200)]
n = len(cases)
check = 0
for p in range(5):
    start = check % n
    k = 1000 + p * 500
    for i in range(n):
        a = pick_gifts(cases[(start + i) % n], k)
        check = (check * 31 + a + p) % 1000000007
print(f"5 passes over 200 cases of 1000 piles: checksum {check}")
