# LeetCode #3672: Sum of Weighted Modes in
# Subarrays -- the star arm mirrored in Python.
# A sliding window maintains the frequency of
# every value in a list indexed by the value
# itself, and the mode is read off a heap of
# (-frequency, value) pairs with lazy deletion:
# every frequency change pushes a fresh pair,
# and stale tops are popped until the top's
# frequency matches the count list. The output
# is byte-identical to the Kara arms.
#

from heapq import heappop, heappush


MOD = 1000000007


def mode_weight(nums, k):
    if k <= 0 or k > len(nums):
        return 0
    cnt = [0] * (max(nums) + 1)
    heap = []
    ans = 0
    for i, x in enumerate(nums):
        cnt[x] += 1
        heappush(heap, (-cnt[x], x))
        if i >= k:
            y = nums[i - k]
            cnt[y] -= 1
            heappush(heap, (-cnt[y], y))
        if i >= k - 1:
            while -heap[0][0] != cnt[heap[0][1]]:
                heappop(heap)
            ans += -heap[0][0] * heap[0][1]
    return ans


def fold(check, ans):
    return (check * 131 + ans) % MOD


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 1 + t % 40
    nums = [1 + (37 * t + 53 * i + 17 * t * i) % 9
            for i in range(n)]
    return nums, 1 + (7 * t) % n


def random_case(rng):
    n = 1 + rng.next() % 12
    k = 1 + rng.next() % n
    return [1 + rng.next() % 6
            for _ in range(n)], k


def main():
    cases = [
        ([1, 2, 2, 3], 3),
        ([1, 2, 1, 2], 2),
        ([4, 3, 4, 3], 3),
        ([], 1),
        ([5], 1),
        ([100000], 1),
        ([1, 2, 3], 1),
        ([3, 1, 2], 3),
        ([2, 2, 2], 3),
        ([2, 2, 2, 2], 2),
        ([1, 1, 2, 2], 4),
        ([1, 1, 2, 2], 2),
        ([5, 5, 1, 1, 5], 3),
        ([100000, 100000, 1], 2),
        ([1, 100000, 100000], 2),
        ([7, 7, 7, 1, 1, 1], 6),
        ([9, 8, 7, 6, 5], 5),
        ([3, 3, 2, 2, 1, 1], 4),
        ([1, 2], 5),
        ([1, 2, 3], 0),
        ([4, 4, 4, 3, 3], 5),
        ([6, 5, 4, 3, 2, 1], 3),
    ]
    print(" ".join(str(mode_weight(nums, k))
                   for nums, k in cases))
    big = 0
    for t in range(200):
        nums, k = big_case(t)
        big = fold(big, mode_weight(nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3672)
    check = 0
    for _ in range(1000):
        nums, k = random_case(rng)
        check = fold(check, mode_weight(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
