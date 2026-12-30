# LeetCode #3691: Maximum Total Subarray
# Value II -- the star arm mirrored in
# Python: sparse tables for O(1) range
# maximum/minimum queries plus a heap merge
# of the per-left-end descending value lists.
# Choose k distinct subarrays maximizing the
# sum of their values (maximum minus minimum
# of each), and return that sum. The output
# is byte-identical to the Kara arms.
#

import heapq


def max_total_value_ii(nums, k):
    n = len(nums)
    if n == 0 or k <= 0:
        return 0
    take = min(k, n * (n + 1) // 2)
    logs = [0] * (n + 1)
    for i in range(2, n + 1):
        logs[i] = logs[i // 2] + 1
    st_max = [nums[:]]
    st_min = [nums[:]]
    level = 1
    while (1 << level) <= n:
        step = 1 << (level - 1)
        prev_max = st_max[-1]
        prev_min = st_min[-1]
        count = n - (1 << level) + 1
        st_max.append([
            max(prev_max[i], prev_max[i + step])
            for i in range(count)])
        st_min.append([
            min(prev_min[i], prev_min[i + step])
            for i in range(count)])
        level += 1

    def range_value(l, r):
        j = logs[r - l + 1]
        span = 1 << j
        hi = max(st_max[j][l],
                 st_max[j][r - span + 1])
        lo = min(st_min[j][l],
                 st_min[j][r - span + 1])
        return hi - lo

    heap = [(-range_value(l, n - 1), l, n - 1)
            for l in range(n)]
    heapq.heapify(heap)
    ans = 0
    for _ in range(take):
        neg_value, l, r = heapq.heappop(heap)
        ans -= neg_value
        if r > l:
            heapq.heappush(
                heap,
                (-range_value(l, r - 1), l, r - 1))
    return ans


def fold(check, x):
    return (check * 131 + x) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 1 + t % 50
    nums = [(37 * t + 53 * i) % 1000
            for i in range(n)]
    total = n * (n + 1) // 2
    k = 1 + (29 * t) % total
    return nums, k


def random_case(rng):
    n = 1 + rng.next() % 16
    nums = [1 + rng.next() % 20
            for _ in range(n)]
    total = n * (n + 1) // 2
    k = 1 + rng.next() % total
    return nums, k


def main():
    cases = [
        [1, 3, 2],
        [4, 2, 5, 1],
        [],
        [7],
        [5, 5, 5],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [1, 2, 3, 4],
        [0, 1000000000],
        [3, 1, 3, 1, 3],
        [9, 8, 7, 6],
        [2, 2, 1],
        [1, 100, 2, 99, 3, 98],
        [10, 0, 10, 0, 10],
        [1, 3, 2],
        [4, 2, 5, 1],
        [1000000000, 0, 1000000000],
        [6, 1, 6, 2, 6, 3],
    ]
    ks = [2, 3, 1, 1, 2, 1, 1, 10, 2,
          5, 0, 3, 4, 6, 6, 100, 3, 7]
    print(" | ".join(
        str(max_total_value_ii(nums, k))
        for nums, k in zip(cases, ks)))
    big = 0
    for t in range(200):
        nums, k = big_case(t)
        big = fold(big,
                   max_total_value_ii(nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3691)
    check = 0
    for _ in range(1000):
        nums, k = random_case(rng)
        check = fold(
            check, max_total_value_ii(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
