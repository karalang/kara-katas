# LeetCode #2542: Maximum Subsequence Score -- Python twin of
# bench/score.kara: the ★ arm, the indices by nums2 from the largest down
# and a heapq of the k largest nums1.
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


cases = []
for _ in range(20):
    k = wide_random() % 100000 + 1
    nums1 = []
    nums2 = []
    for _ in range(100000):
        nums1.append(wide_random() % 100001)
        nums2.append(wide_random() % 100001)
    cases.append((nums1, nums2, k))
check = 0
for p in range(10):
    start = check % 20
    for i in range(20):
        nums1, nums2, k = cases[(start + i) % 20]
        check = (check * 131 + max_score(nums1, nums2, k) + p) % 1000000007
print(f"10 passes over 20 cases of 100000 pairs: checksum {check}")
