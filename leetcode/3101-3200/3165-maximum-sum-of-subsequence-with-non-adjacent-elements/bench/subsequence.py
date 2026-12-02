# Mirror of subsequence.kara's bench (the ★ arm): a segment tree whose
# nodes keep the best sum for the four ways their two ends may or may not
# be taken.

MOD = 1000000007


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def value(seed):
    v = (next_random(seed) * 32768 + next_random(seed)) % 100001
    return v if next_random(seed) % 2 == 0 else -v


def leaf(v):
    return [0, 0, 0, max(v, 0)]


def join(left, right):
    best = [0] * 4
    for first in range(2):
        for last in range(2):
            through_left = left[2 * first + 1] + right[last]
            through_right = left[2 * first] + right[2 + last]
            best[2 * first + last] = max(through_left, through_right)
    return best


def build(tree, nums, at, lo, hi):
    if lo == hi:
        tree[at] = leaf(nums[lo])
        return
    mid = (lo + hi) // 2
    build(tree, nums, 2 * at, lo, mid)
    build(tree, nums, 2 * at + 1, mid + 1, hi)
    tree[at] = join(tree[2 * at], tree[2 * at + 1])


def update(tree, at, lo, hi, pos, v):
    if lo == hi:
        tree[at] = leaf(v)
        return
    mid = (lo + hi) // 2
    if pos <= mid:
        update(tree, 2 * at, lo, mid, pos, v)
    else:
        update(tree, 2 * at + 1, mid + 1, hi, pos, v)
    tree[at] = join(tree[2 * at], tree[2 * at + 1])


def maximum_sum_subsequence(nums, queries):
    n = len(nums)
    tree = [leaf(0) for _ in range(4 * n)]
    build(tree, nums, 1, 0, n - 1)
    total = 0
    for pos, x in queries:
        update(tree, 1, 0, n - 1, pos, x)
        total = (total + tree[1][3]) % MOD
    return total


def main():
    seed = [3165]
    cases = []
    for _ in range(3):
        nums = [value(seed) for _ in range(50000)]
        queries = []
        for _ in range(50000):
            pos = (next_random(seed) * 32768 + next_random(seed)) % 50000
            queries.append((pos, value(seed)))
        cases.append((nums, queries))
    total = 0
    check = 0
    for nums, queries in cases:
        s = maximum_sum_subsequence(nums, queries)
        total += s
        check = (check * 31 + s) % 1000000007
    print(f"3 cases of 50000 values and 50000 queries: sum {total}, checksum {check}")


main()
