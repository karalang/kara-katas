# LeetCode #3049 -- the bench twin of mark.py.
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
    count, n, m, rounds = 200, 1000, 5000, 5
    cases = []
    for _ in range(count):
        nums = []
        for _ in range(n):
            high = nr()
            nums.append(high * 30000 + nr())
        change_indices = [1 + nr() % n for _ in range(m)]
        cases.append((nums, change_indices))
    check = 0
    for rnd in range(rounds):
        for nums, change_indices in cases:
            check = (check * 31 + earliest_second_to_mark_indices(nums, change_indices) + 1 + rnd) % 1000000007
    print(f"{count} cases of {n} indices and {m} seconds, {rounds} rounds: checksum {check}")


main()
