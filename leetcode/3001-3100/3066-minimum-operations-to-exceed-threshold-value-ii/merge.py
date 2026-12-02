# LeetCode #3066 -- the ★ arm's mirror: a min-heap; while the smallest is
# below k, the two smallest x <= y come out and 2x + y goes in.
import heapq


def min_operations(nums, k):
    heap = list(nums)
    heapq.heapify(heap)
    ops = 0
    while heap[0] < k:
        x = heapq.heappop(heap)
        y = heapq.heappop(heap)
        heapq.heappush(heap, 2 * x + y)
        ops += 1
    return ops


seed = 3066


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{min_operations([2, 11, 10, 1, 3], 10)} {min_operations([1, 1, 2, 4, 9], 20)}")
    ones = [1] * 200000
    high = [1000000000 - i for i in range(200000)]
    print(f"{min_operations(ones, 100000)} {min_operations(high, 1000000000)}")
    total = 0
    check = 0
    for _ in range(5000):
        top = [5, 100, 1000000000][nr() % 3]
        n = 2 + nr() % 99
        nums = []
        for _ in range(n):
            hi = nr()
            nums.append(1 + (hi * 32768 + nr()) % top)
        s = sum(nums)
        hi = nr()
        k = 1 + (hi * 32768 + nr()) % min(3 * top, s)
        ops = min_operations(nums, k)
        total += ops
        check = (check * 31 + ops) % 1000000007
    print(f"5000 random lists: {total} operations, checksum {check}")


main()
