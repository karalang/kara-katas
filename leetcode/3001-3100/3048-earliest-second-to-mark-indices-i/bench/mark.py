# LeetCode #3048 -- the bench twin of mark.py.


def can_mark_by(nums, change_indices, s):
    n = len(nums)
    last = [-1] * n
    for t in range(s):
        last[change_indices[t] - 1] = t
    if any(t < 0 for t in last):
        return False
    free = 0
    for t in range(s):
        i = change_indices[t] - 1
        if last[i] == t:
            if free < nums[i]:
                return False
            free -= nums[i]
        else:
            free += 1
    return True


def earliest_second_to_mark_indices(nums, change_indices):
    lo, hi = 1, len(change_indices) + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if can_mark_by(nums, change_indices, mid):
            hi = mid
        else:
            lo = mid + 1
    return -1 if lo > len(change_indices) else lo


seed = 3048


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n, m, rounds = 1000, 200, 2000, 10
    cases = []
    for _ in range(count):
        nums = [nr() % 6 for _ in range(n)]
        change_indices = [1 + nr() % n for _ in range(m)]
        cases.append((nums, change_indices))
    check = 0
    for rnd in range(rounds):
        for nums, change_indices in cases:
            check = (check * 31 + earliest_second_to_mark_indices(nums, change_indices) + 1 + rnd) % 1000000007
    print(f"{count} cases of {n} indices and {m} seconds, {rounds} rounds: checksum {check}")


main()
