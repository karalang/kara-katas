# LeetCode #2569: Handling Sum Queries After Update -- the ★ arm's lazy
# flip segment tree, benched; mirrors handle.kara.
import sys

sys.setrecursionlimit(10000)
MOD = 1000000007


def build(ones, bits, node, lo, hi):
    if lo == hi:
        ones[node] = bits[lo]
        return
    mid = (lo + hi) // 2
    build(ones, bits, 2 * node, lo, mid)
    build(ones, bits, 2 * node + 1, mid + 1, hi)
    ones[node] = ones[2 * node] + ones[2 * node + 1]


def apply(ones, flip, node, lo, hi):
    ones[node] = hi - lo + 1 - ones[node]
    flip[node] = not flip[node]


def toggle(ones, flip, node, lo, hi, l, r):
    if r < lo or hi < l:
        return
    if l <= lo and hi <= r:
        apply(ones, flip, node, lo, hi)
        return
    mid = (lo + hi) // 2
    if flip[node]:
        apply(ones, flip, 2 * node, lo, mid)
        apply(ones, flip, 2 * node + 1, mid + 1, hi)
        flip[node] = False
    toggle(ones, flip, 2 * node, lo, mid, l, r)
    toggle(ones, flip, 2 * node + 1, mid + 1, hi, l, r)
    ones[node] = ones[2 * node] + ones[2 * node + 1]


def handle_query(nums1, nums2, queries):
    n = len(nums1)
    ones = [0] * (4 * n)
    flip = [False] * (4 * n)
    build(ones, nums1, 1, 0, n - 1)
    total = sum(nums2)
    answer = []
    for q in queries:
        if q[0] == 1:
            toggle(ones, flip, 1, 0, n - 1, q[1], q[2])
        elif q[0] == 2:
            total += q[1] * ones[1]
        else:
            answer.append(total)
    return answer


seed = 2569


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    ones, nums = [], []
    for _ in range(200):
        ones.append([next_random() % 2 for _ in range(3000)])
        nums.append([next_random() * 31 % 1000000 for _ in range(3000)])
    count = len(ones)
    check = 0
    for p in range(10):
        for a in range(count):
            nums[a][next_random() % 3000] += p
        start = check % count
        for i in range(count):
            queries = []
            for _ in range(600):
                kind = next_random() % 3 + 1
                if kind == 1:
                    a = next_random() % 3000
                    b = next_random() % 3000
                    queries.append([1, min(a, b), max(a, b)])
                elif kind == 2:
                    queries.append([2, next_random() * 31 % 1000000 + 1, 0])
                else:
                    queries.append([3, 0, 0])
            at = (start + i) % count
            for v in handle_query(ones[at], nums[at], queries):
                check = (check * 31 + v % MOD + p) % MOD
    print(f"10 passes over 200 arrays of 3000 bits: checksum {check}")


main()
