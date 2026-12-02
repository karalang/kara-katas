# LeetCode #2558: Take Gifts From the Richest Pile -- Python mirror of the
# ★ arm (gifts.kara): a heap of the piles, the richest cut to its square
# root each second (heapq is smallest-first, so the piles go in negated).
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


fixed = [
    ([25, 64, 9, 4, 100], 4),
    ([1, 1, 1, 1], 4),
    ([1000000000], 1),
    ([1000000000], 1000),
    ([16, 16, 16], 2),
    ([2, 3, 5, 8, 13], 10),
    ([99, 100, 81], 3),
]
for gifts, k in fixed:
    print(f"[{', '.join(map(str, gifts))}], k = {k} -> {pick_gifts(gifts, k)}")
for count, most, top, steps in [(2000, 10, 100, 12), (20, 1000, 1000000000, 1000)]:
    total = 0
    check = 0
    for _ in range(count):
        n = next_random() % most + 1
        k = next_random() % steps + 1
        gifts = [wide_random() % top + 1 for _ in range(n)]
        answer = pick_gifts(gifts, k)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"{count} cases of up to {most} piles: total {total}, checksum {check}")
