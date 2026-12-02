# LeetCode #2916: Subarrays Distinct Element Sum of Squares II -- the
# Python mirror of the ★ arm (counts.kara): a lazy segment tree over the
# left ends, one walk reading the old sum and adding 1.
import sys

sys.setrecursionlimit(10000)
MOD = 1000000007


def bump(tsum, lazy, node, lo, hi, l, r):
    if r < lo or hi < l:
        return 0
    if l <= lo and hi <= r:
        old = tsum[node]
        tsum[node] += hi - lo + 1
        lazy[node] += 1
        return old
    mid = (lo + hi) // 2
    pending = lazy[node]
    if pending != 0:
        tsum[2 * node] += pending * (mid - lo + 1)
        lazy[2 * node] += pending
        tsum[2 * node + 1] += pending * (hi - mid)
        lazy[2 * node + 1] += pending
        lazy[node] = 0
    old = bump(tsum, lazy, 2 * node, lo, mid, l, r) + bump(tsum, lazy, 2 * node + 1, mid + 1, hi, l, r)
    tsum[node] = tsum[2 * node] + tsum[2 * node + 1]
    return old


def sum_counts(nums):
    n = len(nums)
    tsum = [0] * (4 * n)
    lazy = [0] * (4 * n)
    last = [-1] * 100001
    squares = 0
    total = 0
    for r in range(n):
        p = last[nums[r]]
        old = bump(tsum, lazy, 1, 0, n - 1, p + 1, r)
        squares = (squares + 2 * old + (r - p)) % MOD
        total = (total + squares) % MOD
        last[nums[r]] = r
    return total


def main():
    seed = 2916

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    print(f"{sum_counts([1, 2, 1])} {sum_counts([2, 2])}")
    print(sum_counts(list(range(1, 100001))))
    bounds = [3, 30, 1000, 100000]
    check = 0
    for c in range(302):
        n = 1 + next_random() % 300 if c < 300 else 100000
        top = bounds[next_random() % 4]
        nums = [1 + next_random() % top for _ in range(n)]
        check = (check * 31 + sum_counts(nums)) % 1000000007
    print(f"302 random cases: checksum {check}")


main()
