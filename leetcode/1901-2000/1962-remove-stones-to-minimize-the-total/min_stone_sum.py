# LeetCode #1962: Remove Stones to Minimize the Total -- the ★ arm in Python
import heapq


def min_stone_sum(piles, k):
    heap = [-p for p in piles]
    heapq.heapify(heap)
    for _ in range(k):
        top = -heapq.heappop(heap)
        heapq.heappush(heap, -(top - top // 2))
    return -sum(heap)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    m = min_stone_sum
    print(m([5, 4, 9], 2), m([4, 3, 6, 7], 3))
    print(m([1], 5), m([10000], 100000), m([8, 8, 8], 3), m([3, 5, 7], 4), m([100, 10], 2))
    seed = 1962
    full = [10000] * 100000
    rnd = [1 + next_random() % 10000 for _ in range(100000)]
    ones = [1] * 100000
    print(f"the most: {m(full, 100000)} {m(rnd, 100000)} {m(ones, 100000)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        piles = [1 + next_random() % 30 for _ in range(n)]
        k = 1 + next_random() % 10
        check = (check * 31 + m(piles, k)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
