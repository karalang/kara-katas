# LeetCode #3048 -- the ★ arm's mirror: a binary search on the answer,
# each second s checked by marking every index at its last naming
# second and paying its value from the free seconds banked before it.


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
    ex1 = earliest_second_to_mark_indices([2, 2, 0], [2, 2, 2, 2, 3, 2, 2, 1])
    ex2 = earliest_second_to_mark_indices([1, 3], [1, 1, 1, 2, 1, 1, 1])
    ex3 = earliest_second_to_mark_indices([0, 1], [2, 2, 2])
    print(f"{ex1} {ex2} {ex3}")
    zeros = [0] * 2000
    in_turn = [1 + s % 2000 for s in range(2000)]
    ones = [1] * 500
    cycled = [1 + s % 500 for s in range(2000)]
    print(f"{earliest_second_to_mark_indices(zeros, in_turn)} {earliest_second_to_mark_indices(ones, cycled)}")
    total = 0
    check = 0
    for _ in range(5000):
        n = 1 + nr() % 8
        m = 1 + nr() % 40
        nums = [nr() % 4 for _ in range(n)]
        change_indices = [1 + nr() % n for _ in range(m)]
        second = earliest_second_to_mark_indices(nums, change_indices)
        total += second
        check = (check * 31 + second + 1) % 1000000007
    print(f"5000 random cases: second sum {total}, checksum {check}")


main()
