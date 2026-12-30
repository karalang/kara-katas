# LeetCode #3721: Longest Balanced
# Subarray II -- the star arm mirrored
# in Python. Sweep the right end r,
# keeping for every left end l the
# balance D(l) = distinct odd minus
# distinct even in nums[l..r]; when
# nums[r] last occurred at prev, D
# gains +1 (odd) or -1 (even) exactly
# on prev < l <= r, applied as a range
# add on a lazy segment tree over the
# left ends that stores each node's
# minimum and maximum D. The earliest
# l with D(l) == 0 gives the longest
# balanced subarray ending at r. The
# output is byte-identical to the Kara
# arms.


def longest_balanced_subarray(nums):
    n = len(nums)
    if n == 0:
        return 0
    mn = [0] * (4 * n + 4)
    mx = [0] * (4 * n + 4)
    lz = [0] * (4 * n + 4)

    def apply(node, delta):
        mn[node] += delta
        mx[node] += delta
        lz[node] += delta

    def push(node):
        if lz[node] != 0:
            apply(node * 2, lz[node])
            apply(node * 2 + 1, lz[node])
            lz[node] = 0

    def seg_add(node, nl, nr, ql, qr,
                delta):
        if qr < nl or nr < ql:
            return
        if ql <= nl and nr <= qr:
            apply(node, delta)
            return
        push(node)
        mid = (nl + nr) // 2
        seg_add(node * 2, nl, mid, ql, qr,
                delta)
        seg_add(node * 2 + 1, mid + 1, nr,
                ql, qr, delta)
        mn[node] = min(mn[node * 2],
                       mn[node * 2 + 1])
        mx[node] = max(mx[node * 2],
                       mx[node * 2 + 1])

    def seg_find(node, nl, nr, ql, qr):
        if (qr < nl or nr < ql
                or mn[node] > 0
                or mx[node] < 0):
            return -1
        if nl == nr:
            return nl
        push(node)
        mid = (nl + nr) // 2
        left = seg_find(node * 2, nl, mid,
                        ql, qr)
        if left != -1:
            return left
        return seg_find(node * 2 + 1,
                        mid + 1, nr, ql, qr)

    last = {}
    ans = 0
    for r, x in enumerate(nums):
        prev = last.get(x, -1)
        seg_add(1, 0, n - 1, prev + 1, r,
                1 if x % 2 else -1)
        last[x] = r
        left = seg_find(1, 0, n - 1, 0, r)
        if left != -1 and r - left + 1 > ans:
            ans = r - left + 1
    return ans


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_nums(length, bound, rng):
    return [1 + rng.next() % bound
            for _ in range(length)]


def main():
    cases = [[2, 5, 4, 3], [3, 2, 2, 5, 4],
             [1, 2, 3, 2], [1], [2], [1, 3],
             [2, 4], [1, 2], [2, 1],
             [1, 1, 2], [1, 2, 2, 2],
             [1, 3, 2], [1, 3, 5, 2, 4],
             [2, 2, 2], [1, 2, 3, 4, 5, 6],
             [6, 5, 4, 3, 2, 1],
             [1, 3, 2, 4], [1, 3, 2, 2],
             [100000, 99999], [],
             [1, 2, 1, 2, 1], [3, 3, 3, 2],
             [2, 4, 6, 1]]
    print(" ".join(
        str(longest_balanced_subarray(n))
        for n in cases))
    rng = Lcg(3721)
    big = 0
    for _ in range(40):
        nums = gen_nums(48, 30, rng)
        big = fold(big,
                   longest_balanced_subarray(
                       nums))
    print(f"big case: checksum {big}")
    rng = Lcg(3721)
    check = 0
    for _ in range(1000):
        length = 1 + rng.next() % 24
        nums = gen_nums(length, 8, rng)
        check = fold(check,
                     longest_balanced_subarray(
                         nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
