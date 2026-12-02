# LeetCode #3049 -- the ★ arm's mirror: a binary search on the answer,
# each check walking the seconds backwards with a min-heap of the values
# zeroed at their first naming second.
import heapq


def can_mark_by(nums, change_indices, first, s):
    zeroed = []
    free = 0
    for t in range(s - 1, -1, -1):
        i = change_indices[t] - 1
        if nums[i] > 1 and first[i] == t:
            heapq.heappush(zeroed, nums[i])
            if free > 0:
                free -= 1
            else:
                heapq.heappop(zeroed)
                free += 1
        else:
            free += 1
    cost = sum(nums) + len(nums) - sum(zeroed) + len(zeroed)
    return cost <= s


def earliest_second_to_mark_indices(nums, change_indices):
    first = [-1] * len(nums)
    for t in range(len(change_indices)):
        i = change_indices[t] - 1
        if first[i] < 0:
            first[i] = t
    lo, hi = 1, len(change_indices) + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if can_mark_by(nums, change_indices, first, mid):
            hi = mid
        else:
            lo = mid + 1
    return -1 if lo > len(change_indices) else lo


seed = 3049


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    ex1 = earliest_second_to_mark_indices([3, 2, 3], [1, 3, 2, 2, 2, 2, 3])
    ex2 = earliest_second_to_mark_indices([0, 0, 1, 2], [1, 2, 1, 2, 1, 2, 1, 2])
    ex3 = earliest_second_to_mark_indices([1, 2, 3], [1, 2, 3])
    print(f"{ex1} {ex2} {ex3}")
    big = [1000000000] * 2500
    twice = [1 + s % 2500 for s in range(5000)]
    mixed = [0 if i % 5 < 2 else 1000000000 for i in range(2500)]
    print(f"{earliest_second_to_mark_indices(big, twice)} {earliest_second_to_mark_indices(mixed, twice)}")
    total = 0
    check = 0
    for _ in range(5000):
        n = 1 + nr() % 8
        m = 1 + nr() % 40
        nums = [nr() % 6 for _ in range(n)]
        change_indices = [1 + nr() % n for _ in range(m)]
        second = earliest_second_to_mark_indices(nums, change_indices)
        total += second
        check = (check * 31 + second + 1) % 1000000007
    print(f"5000 random cases: second sum {total}, checksum {check}")


main()
