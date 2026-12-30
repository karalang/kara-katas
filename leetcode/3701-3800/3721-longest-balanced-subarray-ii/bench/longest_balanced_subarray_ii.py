# Bench for LeetCode #3721: the star
# arm on 20 cases generated in the
# loop, each 10000 values in 1..100000
# from the LCG seeded 3721 (state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state // 65536),
# continuing across cases. Each case
# sweeps the right end over a lazy
# segment tree on the left ends,
# applying the last-occurrence range
# add (+1 odd, -1 even on prev < l <= r)
# and finding the earliest zero
# balance; generation is inside the
# timed region for every
# implementation. The sink folds each
# answer with fold(check, ans) =
# (check * 131 + ans) % 1000000007 and
# prints "20 cases: checksum N".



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


def main():
    seed = 3721
    check = 0
    for _ in range(20):
        nums = []
        for _ in range(10000):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            nums.append(1 + seed // 65536
                        % 100000)
        check = (check * 131
                 + longest_balanced_subarray(
                     nums)) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
