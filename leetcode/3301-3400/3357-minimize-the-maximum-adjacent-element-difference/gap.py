# LeetCode #3357 -- the ★ arm in Python: a binary search on the answer
# d. For a guess d, the two fill-in values are taken as close to the
# ends as d allows, x = lo + d and y = hi - d (y no lower than x), lo and
# hi the least and greatest known values beside a missing one; each run
# of missing values then needs one of them within d of both its ends,
# or, when it is two or more long, x at one end and y at the other with
# x and y within d of each other.


def fits(nums, d):
    n = len(nums)
    beside = []
    for i in range(n):
        if nums[i] != -1:
            if i > 0 and nums[i - 1] != -1 and abs(nums[i] - nums[i - 1]) > d:
                return False
            if (i > 0 and nums[i - 1] == -1) or (i + 1 < n and nums[i + 1] == -1):
                beside.append(nums[i])
    if not beside:
        return True
    lo = min(beside)
    hi = max(beside)
    x = lo + d
    y = max(hi - d, x)
    i = 0
    while i < n:
        if nums[i] != -1:
            i += 1
            continue
        start = i
        while i < n and nums[i] == -1:
            i += 1
        ends = []
        if start > 0:
            ends.append(nums[start - 1])
        if i < n:
            ends.append(nums[i])
        one = any(all(abs(e - c) <= d for e in ends) for c in (x, y))
        if one:
            continue
        if len(ends) == 2 and i - start >= 2 and y - x <= d:
            a, b = ends
            if (abs(a - x) <= d and abs(b - y) <= d) or (abs(a - y) <= d and abs(b - x) <= d):
                continue
        return False
    return True


def min_difference(nums):
    lo = 0
    hi = 1000000000
    while lo < hi:
        mid = (lo + hi) // 2
        if fits(nums, mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # LeetCode's three examples and three more: one missing value between
    # 1 and 100, two missing between equal ends, and two missing between
    # 1 and 10
    examples = [[1, 2, -1, 10, 8], [-1, -1, -1], [-1, 10, -1, 8], [1, -1, 100], [5, -1, -1, 5], [1, -1, -1, 10]]
    print(f"[{', '.join(str(min_difference(nums)) for nums in examples)}]")
    # 10^5 values, the constraints' most: all missing; known values to
    # 10^9 at random with every other one missing; and values to 10^9
    # with about one in three missing
    seed = [3357]
    n = 100000
    missing = [-1] * n
    every_other = [-1 if i % 2 == 1 else 1 + (next_random(seed) * 32768 + next_random(seed)) % 1000000000 for i in range(n)]
    scattered = []
    for _ in range(n):
        if next_random(seed) % 3 == 0:
            scattered.append(-1)
        else:
            scattered.append(1 + (next_random(seed) * 32768 + next_random(seed)) % 1000000000)
    big = [min_difference(nums) for nums in (missing, every_other, scattered)]
    print(f"[{', '.join(str(b) for b in big)}]")
    # 2000 random arrays of 2 to 30 values from 1 to a top of 1 to 50,
    # about one in three missing
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random(seed) % 29
        top = 1 + next_random(seed) % 50
        nums = []
        for _ in range(n):
            if next_random(seed) % 3 == 0:
                nums.append(-1)
            else:
                nums.append(1 + next_random(seed) % top)
        got = min_difference(nums)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
