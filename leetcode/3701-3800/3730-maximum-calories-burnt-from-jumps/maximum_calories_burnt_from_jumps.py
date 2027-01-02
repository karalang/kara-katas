# LeetCode #3730: Maximum Calories
# Burnt from Jumps -- the star arm
# mirrored in Python. Sort a copy and
# alternate largest/smallest remaining,
# starting with the largest from the
# ground. The output is byte-identical
# to the Kara arms.


def max_calories_burnt(heights):
    a = sorted(heights)
    lo, hi = 0, len(a) - 1
    prev, total, take_max = 0, 0, True
    while lo <= hi:
        if take_max:
            cur = a[hi]
            hi -= 1
        else:
            cur = a[lo]
            lo += 1
        total += (prev - cur) ** 2
        prev, take_max = cur, not take_max
    return total


def fold(check, val):
    return ((check * 131 + val) % 1000000007
            + 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_heights(n, bound, rng):
    return [1 + rng.next() % bound
            for _ in range(n)]


def main():
    cases = [[1, 7, 9], [5, 2, 4], [3, 3], [1], [10], [1, 2], [2, 1], [1, 100], [5, 5, 5], [1, 2, 3], [1, 2, 3, 4], [4, 1, 4, 1], [100000, 1, 99999, 2], [7, 7, 7, 7], [1, 1, 1, 100], [3, 1, 4, 1, 5, 9, 2, 6], [], [42, 42], [1, 2, 3, 4, 5]]
    print(" ".join(
        str(max_calories_burnt(h))
        for h in cases))
    rng = Lcg(3730)
    big = 0
    for _ in range(200):
        big = fold(big, max_calories_burnt(
            gen_heights(60, 100000, rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3730)
    check = 0
    for _ in range(1000):
        n = 1 + rng.next() % 10
        check = fold(check, max_calories_burnt(
            gen_heights(n, 1000, rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
