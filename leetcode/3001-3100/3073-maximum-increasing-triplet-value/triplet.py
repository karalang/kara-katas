# LeetCode #3073 -- the ★ arm's mirror: a suffix maximum for the last
# value and the predecessor among the values before for the first, kept
# here in a sorted list with bisect.
from bisect import bisect_left, insort


def maximum_triplet_value(nums):
    n = len(nums)
    largest_after = [None] * n
    for j in range(n - 2, -1, -1):
        nxt = largest_after[j + 1]
        largest_after[j] = nums[j + 1] if nxt is None else max(nxt, nums[j + 1])
    seen = [nums[0]]
    best = None
    for j in range(1, n - 1):
        v = nums[j]
        if largest_after[j] > v:
            k = bisect_left(seen, v)
            if k > 0:
                value = seen[k - 1] - v + largest_after[j]
                best = value if best is None else max(best, value)
        insort(seen, v)
    return best


def has_triplet(nums):
    n = len(nums)
    larger_after = [None] * n
    for j in range(n - 2, -1, -1):
        nxt = larger_after[j + 1]
        larger_after[j] = nums[j + 1] if nxt is None else max(nxt, nums[j + 1])
    least = nums[0]
    for j in range(1, n - 1):
        if least < nums[j] < larger_after[j]:
            return True
        least = min(least, nums[j])
    return False


seed = 3073


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = nr()
    return hi * 32768 + nr()


def main():
    print(f"{maximum_triplet_value([5, 6, 9])} {maximum_triplet_value([1, 5, 3, 6])}")
    drawn = [1 + wide() % 1000000000 for _ in range(20000)]
    rising = list(range(1, 20001))
    print(f"{maximum_triplet_value(drawn)} {maximum_triplet_value(rising)}")
    total = 0
    check = 0
    passed = 0
    for _ in range(3000):
        n = 3 + nr() % 38
        top = [5, 30, 1000000000][nr() % 3]
        nums = [1 + wide() % top for _ in range(n)]
        if not has_triplet(nums):
            passed += 1
            continue
        value = maximum_triplet_value(nums)
        total += value
        check = (check * 31 + value % 1000000007) % 1000000007
    print(f"3000 random arrays, {passed} with no triplet: value sum {total}, checksum {check}")


main()
