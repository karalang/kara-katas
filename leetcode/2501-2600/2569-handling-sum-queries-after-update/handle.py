# LeetCode #2569: Handling Sum Queries After Update -- Python mirror of
# the ★ arm: a lazy segment tree of the ones in nums1, each flip turning
# a range's ones into its length less them, and the sum of nums2 grown by
# p times the ones on each type 2 query.
import sys

sys.setrecursionlimit(10000)


class FlipTree:
    def __init__(self, bits):
        n = len(bits)
        self.ones = [0] * (4 * n)
        self.flip = [False] * (4 * n)
        self.build(bits, 1, 0, n - 1)

    def build(self, bits, node, lo, hi):
        if lo == hi:
            self.ones[node] = bits[lo]
            return
        mid = (lo + hi) // 2
        self.build(bits, 2 * node, lo, mid)
        self.build(bits, 2 * node + 1, mid + 1, hi)
        self.ones[node] = self.ones[2 * node] + self.ones[2 * node + 1]

    def apply(self, node, lo, hi):
        self.ones[node] = hi - lo + 1 - self.ones[node]
        self.flip[node] = not self.flip[node]

    def toggle(self, node, lo, hi, l, r):
        if r < lo or hi < l:
            return
        if l <= lo and hi <= r:
            self.apply(node, lo, hi)
            return
        mid = (lo + hi) // 2
        if self.flip[node]:
            self.apply(2 * node, lo, mid)
            self.apply(2 * node + 1, mid + 1, hi)
            self.flip[node] = False
        self.toggle(2 * node, lo, mid, l, r)
        self.toggle(2 * node + 1, mid + 1, hi, l, r)
        self.ones[node] = self.ones[2 * node] + self.ones[2 * node + 1]


def handle_query(nums1, nums2, queries):
    n = len(nums1)
    tree = FlipTree(nums1)
    total = sum(nums2)
    answer = []
    for q in queries:
        if q[0] == 1:
            tree.toggle(1, 0, n - 1, q[1], q[2])
        elif q[0] == 2:
            total += q[1] * tree.ones[1]
        else:
            answer.append(total)
    return answer


seed = 2569


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(v):
    if isinstance(v, list):
        return '[' + ', '.join(show(x) for x in v) + ']'
    return str(v)


fixed = [
    ([1, 0, 1], [0, 0, 0], [[1, 1, 1], [2, 1, 0], [3, 0, 0]]),
    ([1], [5], [[2, 0, 0], [3, 0, 0]]),
    ([0, 0], [1, 2], [[3, 0, 0], [2, 7, 0], [3, 0, 0]]),
    ([1, 1, 1, 1], [0, 0, 0, 0], [[1, 0, 3], [1, 1, 2], [2, 10, 0], [3, 0, 0]]),
    ([0, 1, 0, 1, 0], [9, 9, 9, 9, 9], [[1, 0, 4], [1, 0, 4], [2, 1000000, 0], [3, 0, 0], [1, 2, 2], [2, 1, 0], [3, 0, 0]]),
    ([1, 0, 0, 1, 1, 0, 1], [3, 1, 4, 1, 5, 9, 2], [[1, 3, 6], [2, 2, 0], [1, 0, 0], [2, 3, 0], [3, 0, 0], [1, 6, 6], [3, 0, 0]]),
]
for a, b, qs in fixed:
    print(f"{show(a)}, {show(b)}, {show(qs)} -> {show(handle_query(a, b, qs))}")
for count, most, top in [(2000, 10, 100), (20, 500, 1000000)]:
    reports = 0
    total = 0
    check = 0
    for _ in range(count):
        n = next_random() % most + 1
        nums1 = [next_random() % 2 for _ in range(n)]
        nums2 = [next_random() * 31 % top for _ in range(n)]
        q = next_random() % most + 1
        queries = []
        for _ in range(q):
            kind = next_random() % 3 + 1
            if kind == 1:
                a = next_random() % n
                b = next_random() % n
                queries.append([1, min(a, b), max(a, b)])
            elif kind == 2:
                queries.append([2, next_random() * 31 % top + 1, 0])
            else:
                queries.append([3, 0, 0])
        for v in handle_query(nums1, nums2, queries):
            reports += 1
            total += v
            check = (check * 31 + v) % 1000000007
    print(f"{count} cases of up to {most}: {reports} reports, total {total}, checksum {check}")
