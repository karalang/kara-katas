# LeetCode #2542: Maximum Subsequence Score -- Python mirror of the ★ arm
# (score.kara): the indices by nums2 from the largest down, and a
# min-heap of the k largest nums1 so far.
import heapq


def max_score(nums1, nums2, k):
    order = sorted(range(len(nums1)), key=lambda i: -nums2[i])
    heap = []
    total = 0
    best = 0
    for i in order:
        heapq.heappush(heap, nums1[i])
        total += nums1[i]
        if len(heap) > k:
            total -= heapq.heappop(heap)
        if len(heap) == k:
            best = max(best, total * nums2[i])
    return best


seed = 2542


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    x = next_random()
    return x * 32768 + next_random()


def show(v):
    return "[" + ", ".join(map(str, v)) + "]"


fixed = [
    ([1, 3, 3, 2], [2, 1, 3, 4], 3),
    ([4, 2, 3, 1, 1], [7, 5, 10, 9, 6], 1),
    ([5], [0], 1),
    ([0, 0, 0], [4, 5, 6], 2),
    ([2, 2, 2], [3, 3, 3], 3),
    ([100000, 100000], [100000, 100000], 2),
    ([10, 1, 1, 1], [1, 9, 9, 9], 3),
]
for a, b, k in fixed:
    print(f"{show(a)} and {show(b)}, k = {k} -> {max_score(a, b, k)}")
for count, most, top in [(2000, 8, 10), (20, 1000, 100001)]:
    total = 0
    check = 0
    for _ in range(count):
        n = next_random() % most + 1
        k = next_random() % n + 1
        a = [wide_random() % top for _ in range(n)]
        b = [wide_random() % top for _ in range(n)]
        ans = max_score(a, b, k)
        total += ans
        check = (check * 31 + ans + 1) % 1000000007
    print(f"{count} cases of up to {most} values: total {total}, checksum {check}")
