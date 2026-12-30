# LeetCode #3682: Minimum Index Sum of
# Common Elements -- the star arm mirrored
# in Python. A dict records each value's
# first index in nums2, then nums1 is
# scanned for the smallest i + j over
# common values, or -1 when there are none.
# The output is byte-identical to the Kara
# arms.


MOD = 1000000007


def minimum_sum(nums1, nums2):
    first = {}
    for j, x in enumerate(nums2):
        if x not in first:
            first[x] = j
    best = None
    for i, x in enumerate(nums1):
        if x in first:
            cand = i + first[x]
            best = cand if best is None \
                else min(best, cand)
    return -1 if best is None else best


def fold(check, ans):
    return (check * 131 + ans + 1) % MOD


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 6 + t % 7
    nums1 = [(37 * i + 11 * t) % 11 - 5
             for i in range(n)]
    nums2 = [(53 * i + 7 * t + 2) % 11 - 5
             for i in range(n)]
    return nums1, nums2


def random_case(rng):
    n = 1 + rng.next() % 12
    spread = 1 + rng.next() % 5
    nums1 = [rng.next() % (2 * spread + 1)
             - spread for _ in range(n)]
    nums2 = [rng.next() % (2 * spread + 1)
             - spread for _ in range(n)]
    return nums1, nums2


def main():
    firsts = [
        [3, 2, 1],
        [5, 1, 2],
        [6, 4],
        [],
        [7],
        [7],
        [1, 2, 3],
        [5, 5, 5],
        [9, 9, 5],
        [100000, -100000],
        [0, -1, 1],
        [4, 4, 4, 4],
        [-5, -4],
        [1, 2, 3, 4],
        [1, 2, 3, 9],
        [2, 1],
        [10, 20, 30],
        [1, 9, 3],
        [8, 1, 2],
    ]
    seconds = [
        [1, 3, 1],
        [2, 1, 3],
        [7, 8],
        [],
        [7],
        [8],
        [2, 4, 1],
        [9, 9, 5],
        [5, 5, 5],
        [-100000, 100000],
        [1, -1, 0],
        [4, 4, 4, 4],
        [-3, -2],
        [5, 6, 7, 4],
        [9, 8, 7, 6],
        [1, 2],
        [30, 20, 10],
        [4, 9, 6],
        [1, 8, 8],
    ]
    print(" ".join(
        str(minimum_sum(a, b))
        for a, b in zip(firsts, seconds)))
    big = 0
    for t in range(200):
        nums1, nums2 = big_case(t)
        big = fold(big, minimum_sum(nums1, nums2))
    print(f"big case: checksum {big}")
    rng = Lcg(3682)
    check = 0
    for _ in range(1000):
        nums1, nums2 = random_case(rng)
        check = fold(check,
                     minimum_sum(nums1, nums2))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
