# LeetCode #3356 -- the bench in Python, the ★ arm: a binary search on k, the
# number of queries used, each guess checked with a difference array of
# the first k queries' values: every place needs as much reach as its
# value. -1 when even all of them fall short.


def covered(nums, queries, k):
    n = len(nums)
    delta = [0] * (n + 1)
    for l, r, v in queries[:k]:
        delta[l] += v
        delta[r + 1] -= v
    reach = 0
    for i in range(n):
        reach += delta[i]
        if reach < nums[i]:
            return False
    return True


def min_zero_array(nums, queries):
    if not covered(nums, queries, len(queries)):
        return -1
    lo = 0
    hi = len(queries)
    while lo < hi:
        mid = (lo + hi) // 2
        if covered(nums, queries, mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


# ---- the bench ----------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 10^5 random ranges of values 1 to 5 over 10^5 places, the
    # constraints' most, drawn once; then 24 rounds, the r-th with the
    # values the reach of the first 4000 * r ranges, less one at every
    # other place
    seed = [3356]
    n = 100000
    queries = []
    for _ in range(n):
        a = next_random(seed) % n
        b = next_random(seed) % n
        queries.append([min(a, b), max(a, b), 1 + next_random(seed) % 5])
    total = 0
    check = 0
    for r in range(1, 25):
        delta = [0] * (n + 1)
        for l, rr, v in queries[:4000 * r]:
            delta[l] += v
            delta[rr + 1] -= v
        nums = []
        reach = 0
        for i in range(n):
            reach += delta[i]
            nums.append(max(0, reach - (i + r) % 2))
        got = min_zero_array(nums, queries)
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"24 rounds over 100000 ranges: sum {total}, checksum {check}")


main()
