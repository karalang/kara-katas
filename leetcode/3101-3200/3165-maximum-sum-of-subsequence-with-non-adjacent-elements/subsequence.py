# Mirror of subsequence.kara (the ★ arm): a segment tree whose nodes keep
# the best sum for the four ways their two ends may or may not be taken.

MOD = 1000000007


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def value(sign, seed):
    v = (next_random(seed) * 32768 + next_random(seed)) % 100001
    if sign > 0:
        return v
    if sign < 0:
        return -v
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
    answers = [
        maximum_sum_subsequence([3, 5, 9], [(1, -2), (0, -3)]),
        maximum_sum_subsequence([0, -1], [(0, -5)]),
    ]
    print("[" + ", ".join(map(str, answers)) + "]")
    seed = [3165]
    line = []
    for sign in [0, 1, -1]:
        nums = [value(sign, seed) for _ in range(50000)]
        queries = []
        for _ in range(50000):
            pos = (next_random(seed) * 32768 + next_random(seed)) % 50000
            queries.append((pos, value(sign, seed)))
        line.append(maximum_sum_subsequence(nums, queries))
    print("[" + ", ".join(map(str, line)) + "]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 8
        q = 1 + next_random(seed) % 8
        nums = [next_random(seed) % 41 - 20 for _ in range(n)]
        queries = [(next_random(seed) % n, next_random(seed) % 41 - 20) for _ in range(q)]
        s = maximum_sum_subsequence(nums, queries)
        total += s
        check = (check * 31 + s) % 1000000007
    print(f"3000 random cases: sum {total}, checksum {check}")


main()
