#!/usr/bin/env python3
# LeetCode #3583: Count Special Triplets --
# Python mirror of the star arm: left and
# right frequency arrays sized by the largest
# value present, one pass removing each
# element from right before scoring it as a
# middle and adding it to left afterwards, so
# zero (which doubles to itself) counts on
# neither side. Counts are modulo 10^9 + 7.
# The output is byte-identical to the Kara
# arms.


def special_triplets(nums):
    mx = max(nums) if nums else 0
    left = [0] * (mx + 1)
    right = [0] * (mx + 1)
    for x in nums:
        right[x] += 1
    ans = 0
    for x in nums:
        right[x] -= 1
        if 2 * x <= mx:
            ans = (ans + left[2 * x] * right[2 * x]) % 1000000007
        left[x] += 1
    return ans


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 3 + rng.next() % 8
    return [rng.next() % 9 for _ in range(n)]


def main():
    cases = [
        [6, 3, 6],
        [0, 1, 0, 0],
        [8, 4, 2, 8, 4],
        [0, 0, 0],
        [0, 0, 0, 0],
        [1, 2, 3],
        [2, 1, 2],
        [2, 1, 2, 1, 2],
        [4, 2, 1, 2, 4],
        [100000, 50000, 100000],
        [100000, 100000, 100000],
        [50000, 100000, 50000],
        [3, 3, 3],
        [6, 6, 3, 6],
        [1, 1, 1],
        [2, 2, 1],
        [1, 2, 2],
        [10, 5, 10, 5, 10, 5, 10],
        [0, 0, 1, 0],
    ]
    shown = [special_triplets(nums) for nums in cases]
    print(" ".join(str(x) for x in shown))
    vals = [0, 1, 2, 4, 8]
    big = 0
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    for e in range(5):
                        nums = [vals[a], vals[b], vals[c],
                                vals[d], vals[e]]
                        big = fold_check(
                            big, special_triplets(nums))
    print(f"big case: checksum {big}")
    rng = Lcg(3583)
    check = 0
    for _ in range(1000):
        check = fold_check(
            check, special_triplets(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
