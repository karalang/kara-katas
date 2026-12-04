# LeetCode #3356 -- the ★ arm in Python: a binary search on k, the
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


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_queries(seed, n, count):
    queries = []
    for _ in range(count):
        a = next_random(seed) % n
        b = next_random(seed) % n
        queries.append([min(a, b), max(a, b), 1 + next_random(seed) % 5])
    return queries


def reach_of(n, queries):
    delta = [0] * (n + 1)
    for l, r, v in queries:
        delta[l] += v
        delta[r + 1] -= v
    out = []
    reach = 0
    for i in range(n):
        reach += delta[i]
        out.append(reach)
    return out


def main():
    # LeetCode's two examples and three more: all 0 already, one query
    # that is just enough, and the last of three needed
    examples = [
        ([2, 0, 2], [[0, 2, 1], [0, 2, 1], [1, 1, 3]]),
        ([4, 3, 2, 1], [[1, 3, 2], [0, 2, 1]]),
        ([0], [[0, 0, 1]]),
        ([5], [[0, 0, 5]]),
        ([3, 3], [[0, 0, 3], [1, 1, 2], [1, 1, 1]]),
    ]
    print(f"[{', '.join(str(min_zero_array(nums, queries)) for nums, queries in examples)}]")
    # 10^5 values and 10^5 queries, the constraints' most: every value
    # 5 * 10^5 under queries over everything of 5 each; random ranges with
    # each value the reach of the first 70000; the reach of all of them
    # with one place raised by 1; and values to 3 under the same ranges,
    # none above its place's full reach
    seed = [3356]
    n = 100000
    most = [500000] * n
    wholes = [[0, n - 1, 5]] * n
    ranges = random_queries(seed, n, n)
    part = reach_of(n, ranges[:70000])
    full = reach_of(n, ranges)
    over = full[:]
    over[next_random(seed) % n] += 1
    small = [next_random(seed) % (min(3, full[i]) + 1) for i in range(n)]
    big = [min_zero_array(most, wholes), min_zero_array(part, ranges), min_zero_array(over, ranges), min_zero_array(small, ranges)]
    print(f"[{', '.join(str(b) for b in big)}]")
    # 2000 random arrays of 1 to 30 values from 0 to a top of 0 to 6,
    # each with 1 to 20 random ranges of values 1 to 5
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 30
        top = next_random(seed) % 7
        nums = [next_random(seed) % (top + 1) for _ in range(n)]
        queries = random_queries(seed, n, 1 + next_random(seed) % 20)
        got = min_zero_array(nums, queries)
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
