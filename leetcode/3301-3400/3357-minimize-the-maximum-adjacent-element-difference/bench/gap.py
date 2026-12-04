# LeetCode #3357 -- the bench in Python, the ★ arm: a binary search on the answer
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


# ---- the bench ----------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 4 arrays of 10^5 values, the constraints' most, all drawn before any
    # is answered: a walk that steps by up to 1000 either way from 5 * 10^8,
    # with about one in three missing
    seed = [3357]
    arrays = []
    for _ in range(4):
        nums = []
        level = 500000000
        for _ in range(100000):
            level += next_random(seed) % 2001 - 1000
            nums.append(-1 if next_random(seed) % 3 == 0 else level)
        arrays.append(nums)
    total = 0
    check = 0
    for nums in arrays:
        got = min_difference(nums)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"{len(arrays)} arrays of 100000 values: sum {total}, checksum {check}")


main()
