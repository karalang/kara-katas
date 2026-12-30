# LeetCode #3690: Split and Merge Array
# Transformation -- the star arm mirrored
# in Python. One operation cuts out a
# subarray and reinserts it anywhere in
# the remaining array, keeping its order;
# return the minimum number of operations
# turning nums1 into nums2. BFS over whole
# arrays, generating only leftward moves
# (cut cur[l:r + 1], reinsert at p < l),
# which reaches every neighbor. The output
# is byte-identical to the Kara arms.
#

from collections import deque


def split_merge(nums1, nums2):
    start = tuple(nums1)
    target = tuple(nums2)
    if start == target:
        return 0
    n = len(start)
    visited = {start}
    queue = deque([(start, 0)])
    while queue:
        cur, d = queue.popleft()
        for l in range(n):
            for r in range(l, n):
                for p in range(l):
                    nxt = (cur[:p] + cur[l:r + 1]
                           + cur[p:l]
                           + cur[r + 1:])
                    if nxt == target:
                        return d + 1
                    if nxt not in visited:
                        visited.add(nxt)
                        queue.append((nxt, d + 1))
    return -1


def fold(check, x):
    return (check * 131 + x) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def shuffled(nums, rng):
    out = list(nums)
    for i in range(len(out) - 1, 0, -1):
        j = rng.next() % (i + 1)
        out[i], out[j] = out[j], out[i]
    return out


def big_case(t):
    rng = Lcg(3690 + t * 7919)
    base = [i * 40000 - 100000
            for i in range(6)]
    return shuffled(base, rng), shuffled(base,
                                         rng)


def random_case(rng):
    n = 2 + rng.next() % 5
    mode = rng.next() % 3
    if mode != 2:
        base = [i * 40000 - 100000
                for i in range(n)]
    else:
        base = [rng.next() % 7 - 3
                for _ in range(n)]
    return shuffled(base, rng), shuffled(base,
                                         rng)


def main():
    cases = [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 1, 2, 3, 4, 5],
         [5, 4, 3, 2, 1, 1]),
        ([1, 2, 3], [1, 2, 3]),
        ([2, 1], [1, 2]),
        ([5, 5], [5, 5]),
        ([3, 2, 1], [1, 2, 3]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([6, 5, 4, 3, 2, 1],
         [1, 2, 3, 4, 5, 6]),
        ([2, 3, 4, 5, 6, 1],
         [1, 2, 3, 4, 5, 6]),
        ([1, 3, 2], [1, 2, 3]),
        ([1, 2, 1], [1, 1, 2]),
        ([-100000, 0, 100000],
         [100000, 0, -100000]),
        ([7, 7, 7, 7], [7, 7, 7, 7]),
        ([2, 1, 4, 3], [1, 2, 3, 4]),
        ([1, 4, 2, 5, 3, 6],
         [1, 2, 3, 4, 5, 6]),
        ([6, 1, 5, 2, 4, 3],
         [1, 2, 3, 4, 5, 6]),
        ([42], [42]),
        ([], []),
        ([1, 1, 1, 2], [2, 1, 1, 1]),
        ([2, 3, 1], [1, 2, 3]),
        ([1, 2, 4, 3, 6, 5],
         [1, 2, 3, 4, 5, 6]),
    ]
    print(" | ".join(str(split_merge(a, b))
                     for a, b in cases))
    big = 0
    for t in range(200):
        a, b = big_case(t)
        big = fold(big, split_merge(a, b))
    print(f"big case: checksum {big}")
    rng = Lcg(3690)
    check = 0
    for _ in range(1000):
        a, b = random_case(rng)
        check = fold(check, split_merge(a, b))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
